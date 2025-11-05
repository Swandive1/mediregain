#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PHASE 1: Full Site Crawler for Mediplast (SQLite Version)

FINAL, EFFICIENT VERSION. This script intelligently avoids re-scraping
products that have already been found in the priority language ('sv').

Example Usage:
  # 1. Crawl Sweden FIRST to build the baseline.
  python .\crawl_mediplast.py --lang sv --db mediplast.db

  # 2. Crawl other countries. This will be faster as it skips duplicates.
  python .\crawl_mediplast.py --lang no --db mediplast.db
"""
import argparse
import asyncio
import json
import sys
import time
from html import unescape
from urllib.parse import urljoin
import aiosqlite

from bs4 import BeautifulSoup
from playwright.async_api import async_playwright, TimeoutError

# --- Configuration ---
WORKERS = 4
PRIORITY_LANG = 'sv' # Always prefer data from this language

SITE_CONFIG = {
    'sv': {'country_code': 'se', 'products_slug': 'produkter', 'article_labels': ['Artikelnummer', 'Art.nr.'], 'fakta_label': 'Fakta'},
    'no': {'country_code': 'no', 'products_slug': 'produkter', 'article_labels': ['Artikkelnr', 'Art.nr.'], 'fakta_label': 'Fakta'},
    'fi': {'country_code': 'fi', 'products_slug': 'tuotteet', 'article_labels': ['Tuotenumero', 'Art.nr.'], 'fakta_label': 'Faktat'},
    'dk': {'country_code': 'dk', 'products_slug': 'produkter', 'article_labels': ['Varenummer', 'Art.nr.'], 'fakta_label': 'Fakta'}
}

IMG_EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp")
BAD_IMG_SUBSTR = ("/about_gray.svg", "/insights_gray.svg", "/search_gray.svg", "/arrow_gray.svg", "/arrow_black.svg")

# --- Parsing Functions ---
def clean_text(x):
    if x is None: return ""
    return " ".join(unescape(x).replace("\xa0", " ").split())

def page_title(soup):
    h1 = soup.find("h1")
    if h1: return clean_text(h1.get_text())
    return ""

def page_description(soup, config):
    fakta_header = soup.find(['h4', 'h3'], string=lambda t: t and config['fakta_label'] in t)
    if fakta_header:
        desc_content = [clean_text(p.get_text()) for p in fakta_header.find_next_siblings('p')]
        return " ".join(desc_content)
    return ""

def collect_images(soup):
    imgs = [urljoin("https://www.mediplast.com/", img["src"]) for img in soup.find_all("img", src=True) if img["src"].strip() and ("/media/" in img["src"] or img["src"].lower().endswith(IMG_EXTS)) and not any(bad in img["src"] for bad in BAD_IMG_SUBSTR)]
    return sorted(list(set(imgs)))

def choose_primary_image(images, article_no):
    if not images: return ""
    return next((u for u in images if str(article_no) in u), images[0])

def parse_specs_from_table(table, config):
    out = {clean_text(tds[0].get_text()): clean_text(tds[1].get_text()) for tr in table.find_all("tr") if len(tds := tr.find_all("td")) == 2 and clean_text(tds[0].get_text())}
    article_no = next((out.get(key) for key in config['article_labels'] if key in out), None)
    return article_no, out

def parse_products_from_list(table, config):
    products = []
    headers = [clean_text(th.get_text()) for th in table.select('thead th')]
    try:
        article_no_idx = next(i for i, h in enumerate(headers) if h in config['article_labels'])
    except StopIteration: return []

    for row in table.select('tbody tr'):
        cols = row.find_all('td')
        if len(cols) < len(headers): continue
        article_no = clean_text(cols[article_no_idx].get_text())
        if not article_no: continue
        title = clean_text(cols[article_no_idx + 1].get_text()) if len(cols) > article_no_idx + 1 else ''
        link = cols[article_no_idx].find('a')
        page_url = urljoin("https://www.mediplast.com/", link['href']) if link else ''
        specs = {headers[i]: clean_text(td.get_text()) for i, td in enumerate(cols)}
        images = collect_images(cols[0])
        products.append({
            "article_no": article_no, "page_url": page_url, "title": title, "specs": specs,
            "primary_image_url": choose_primary_image(images, article_no),
            "all_image_urls": images, "description": ""
        })
    return products

# --- Database & Crawler Logic ---

async def setup_database(db_path):
    async with aiosqlite.connect(db_path) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS products (
                article_no TEXT NOT NULL, lang TEXT NOT NULL, page_url TEXT,
                title TEXT, description TEXT, primary_image_url TEXT,
                all_image_urls_json TEXT, specs_json TEXT, documents_json TEXT,
                scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (article_no, lang)
            )
        ''')
        await db.commit()
    print(f"Database ready at '{db_path}'")

async def check_if_priority_exists(db_path, article_no):
    async with aiosqlite.connect(db_path) as db:
        async with db.execute("SELECT 1 FROM products WHERE article_no = ? AND lang = ?", (article_no, PRIORITY_LANG)) as cursor:
            return await cursor.fetchone() is not None

async def save_to_db(lock, db_path, product_data, lang):
    async with lock:
        try:
            async with aiosqlite.connect(db_path) as db:
                await db.execute(
                    """INSERT INTO products (article_no, lang, page_url, title, description, primary_image_url, all_image_urls_json, specs_json, documents_json)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                       ON CONFLICT(article_no, lang) DO UPDATE SET
                         page_url=excluded.page_url, title=excluded.title, description=excluded.description,
                         primary_image_url=excluded.primary_image_url, all_image_urls_json=excluded.all_image_urls_json,
                         specs_json=excluded.specs_json, documents_json=excluded.documents_json, scraped_at=CURRENT_TIMESTAMP""",
                    (
                        product_data["article_no"], lang, product_data["page_url"],
                        product_data["title"], product_data.get("description", ""),
                        product_data.get("primary_image_url", ""),
                        json.dumps(product_data.get("all_image_urls", []), ensure_ascii=False),
                        json.dumps(product_data.get("specs", {}), ensure_ascii=False),
                        json.dumps(product_data.get("documents", []), ensure_ascii=False)
                    )
                )
                await db.commit()
        except Exception as e:
            print(f"    - DB Error for {product_data.get('article_no')}: {e}", file=sys.stderr)

async def worker(queue, context, db_path, db_lock, lang, config, visited_urls):
    page = await context.new_page()
    country_code = config['country_code']

    while True:
        url, article_no_from_list = await queue.get()
        if url in visited_urls:
            queue.task_done()
            continue

        if lang != PRIORITY_LANG and article_no_from_list:
            if await check_if_priority_exists(db_path, article_no_from_list):
                print(f"  [i] Skipping {article_no_from_list} (already have '{PRIORITY_LANG}' version)")
                queue.task_done()
                continue
        
        print(f"-> Processing: {url}")
        visited_urls.add(url)

        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            
            cookie_button = page.locator('button:has-text("Godkänn"), button:has-text("Accept"), button:has-text("Hyväksy"), button:has-text("Accepter")')
            try:
                await cookie_button.click(timeout=5000)
                print("  [i] Handled cookie banner.")
                await page.wait_for_timeout(2000)
            except TimeoutError:
                pass

            html = await page.content()
            soup = BeautifulSoup(html, "html.parser")
            
            spec_table = soup.find("table", id="specification_table")
            if spec_table:
                article_no, specs = parse_specs_from_table(spec_table, config)
                if article_no:
                    if lang != PRIORITY_LANG and await check_if_priority_exists(db_path, article_no):
                        print(f"  [i] Skipping {article_no} (already have '{PRIORITY_LANG}' version)")
                    else:
                        print(f"  [+] Found SINGLE product: {article_no} ({lang.upper()})")
                        images = collect_images(soup)
                        product_data = {"article_no": article_no, "page_url": url, "title": page_title(soup), "description": page_description(soup, config),
                                        "primary_image_url": choose_primary_image(images, article_no), "all_image_urls": images, 
                                        "specs": specs, "documents": []}
                        await save_to_db(db_lock, db_path, product_data, lang)

            articles_table = soup.find("div", id="articles")
            if articles_table and articles_table.find("table"):
                products_found = parse_products_from_list(articles_table.find("table"), config)
                if products_found:
                    print(f"  [+] Found MULTIPLE ({len(products_found)}) products on category page.")
                    for product_data in products_found:
                        if lang != PRIORITY_LANG and await check_if_priority_exists(db_path, product_data['article_no']):
                            print(f"  [i] Skipping {product_data['article_no']} (already have '{PRIORITY_LANG}' version)")
                            continue
                        await save_to_db(db_lock, db_path, product_data, lang)
            
            content_selector = f'a[href*="/{country_code}/{config["products_slug"]}/"]'
            for a in soup.select(content_selector):
                next_url = urljoin("https://www.mediplast.com/", a["href"])
                article_no_hint = next((td.get_text(strip=True) for td in a.find_parent('tr').find_all('td')), None) if a.find_parent('tr') else None
                if next_url not in visited_urls:
                    await queue.put((next_url, article_no_hint))

        except Exception as e:
            print(f"    - Error on page {url}: {type(e).__name__} - {e}", file=sys.stderr)
        
        queue.task_done()
    await page.close()

async def main():
    parser = argparse.ArgumentParser(description="Crawl all Mediplast products and save to an SQLite database.")
    parser.add_argument("--lang", required=True, choices=SITE_CONFIG.keys(), help="Language to crawl.")
    parser.add_argument("--db", default="mediplast.db", help="Output SQLite database file name.")
    parser.add_argument("--workers", type=int, default=WORKERS, help="Number of concurrent browser tabs.")
    args = parser.parse_args()

    config = SITE_CONFIG[args.lang]
    await setup_database(args.db)
    
    start_url = f"https://www.mediplast.com/{config['country_code']}/{config['products_slug']}"
    t0 = time.time()
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        
        queue = asyncio.Queue()
        visited_urls = set()
        db_lock = asyncio.Lock()
        
        await queue.put((start_url, None))
        
        tasks = [asyncio.create_task(worker(queue, context, args.db, db_lock, args.lang, config, visited_urls)) for _ in range(args.workers)]
        
        await queue.join()
        
        for task in tasks: task.cancel()
        
        await browser.close()

    print(f"\n[DONE] Crawl for language '{args.lang}' complete.")
    print(f"Total time: {time.time() - t0:.2f} seconds.")

if __name__ == "__main__":
    asyncio.run(main())