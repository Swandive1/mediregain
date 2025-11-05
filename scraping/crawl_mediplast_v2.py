#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PHASE 2: Fully Automated, Multi-Language Mediplast Crawler (Optimized)

This script automates the entire scraping process for all specified languages.
It uses an intelligent, two-phase approach:
1. DISCOVERY: Scans category pages to find all products and their correct names.
2. ENRICHMENT: Visits each product's detail page to gather rich data like
   category paths, full specs, and a single high-resolution image.

The database schema is normalized for better querying and data integrity.
Swedish ('sv') is scraped first as the priority language. Subsequent languages
only scrape products not already found in Swedish.

Example Usage (no arguments needed):
  python .\crawl_mediplast_final.py
"""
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
PRIORITY_LANG = 'sv'
LANG_ORDER = ['sv', 'dk', 'fi', 'no']
DB_PATH = "mediplast_final.db"
# --- SET MAX_ITEMS_TO_SCRAPE to None for a full run ---
MAX_ITEMS_TO_SCRAPE = None # Testing limit: script will stop after scraping this many items.

SITE_CONFIG = {
    'sv': {'country_code': 'se', 'products_slug': 'produkter', 'article_labels': ['Artikelnummer', 'Art.nr.'], 'name_label': 'Artikelnamn', 'fakta_label': 'Fakta', 'home_breadcrumb': 'Produkter'},
    'no': {'country_code': 'no', 'products_slug': 'produkter', 'article_labels': ['Artikkelnr', 'Art.nr.'], 'name_label': 'Artikkelnavn', 'fakta_label': 'Fakta', 'home_breadcrumb': 'Produkter'},
    'fi': {'country_code': 'fi', 'products_slug': 'tuotteet', 'article_labels': ['Tuotenumero', 'Art.nr.'], 'name_label': 'Tuotteen nimi', 'fakta_label': 'Faktat', 'home_breadcrumb': 'Tuotteet'},
    'dk': {'country_code': 'dk', 'products_slug': 'produkter', 'article_labels': ['Varenummer', 'Art.nr.'], 'name_label': 'Artikelnavn', 'fakta_label': 'Fakta', 'home_breadcrumb': 'Produkter'}
}

# Substrings and extensions for filtering out UI/junk images
BAD_IMG_SUBSTRINGS = ("_gray.svg", "_black.svg", "flag_")
GOOD_IMG_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")

# --- Utility & Parsing Functions ---
def clean_text(text):
    if text is None: return ""
    return " ".join(unescape(str(text)).replace("\xa0", " ").split())

def parse_breadcrumbs(soup, config):
    categories = { "category_1": None, "category_2": None, "category_3": None }
    breadcrumb_items = soup.select('ol.breadcrumb li')
    if not breadcrumb_items: return categories

    path = [clean_text(item.get_text()) for item in breadcrumb_items if item.find('a')]

    try:
        start_index = path.index(config['home_breadcrumb']) + 1
        clean_path = path[start_index:]
    except ValueError:
        clean_path = path

    if len(clean_path) > 0: categories['category_1'] = clean_path[0]
    if len(clean_path) > 1: categories['category_2'] = clean_path[1]
    if len(clean_path) == 3: categories['category_3'] = clean_path[2]
    if len(clean_path) > 3: categories['category_3'] = " / ".join(clean_path[2:])

    return categories

def parse_fakta_description(soup, config):
    fakta_header = soup.find(['h4', 'h3'], string=lambda t: t and config['fakta_label'] in t)
    if fakta_header:
        desc_elements = fakta_header.find_next_siblings(['p', 'ul'])
        return " ".join(clean_text(elem.get_text()) for elem in desc_elements)
    return ""

def collect_images(soup):
    base_url = "https://www.mediplast.com/"
    imgs = [
        urljoin(base_url, img["src"])
        for img in soup.find_all("img", src=True)
        if (
            img["src"] and "/media/" in img["src"] and
            img["src"].lower().endswith(GOOD_IMG_EXTENSIONS) and
            not any(bad in img["src"] for bad in BAD_IMG_SUBSTRINGS)
        )
    ]
    return sorted(list(set(imgs)))

def choose_primary_image(images, article_no):
    if not images: return None
    return next((url for url in images if article_no in url), images[0])

def parse_specs_from_table(table, config):
    out = {}
    if not table: return out
    
    raw_specs = {clean_text(tds[0].get_text()): clean_text(tds[1].get_text())
                 for tr in table.find_all("tr") if len(tds := tr.find_all("td")) == 2 and clean_text(tds[0].get_text())}

    out['article_no'] = next((raw_specs.get(key) for key in config['article_labels'] if key in raw_specs), None)
    out['unit'] = raw_specs.get('Enhet') or raw_specs.get('Unit')
    out['package_size'] = raw_specs.get('Förp.strl.')
    out['additional_text'] = raw_specs.get('Kompletterande text')
    
    if out['package_size']:
        try:
            out['package_size'] = int(out['package_size'])
        except (ValueError, TypeError):
            out['package_size'] = None

    return out

def discover_products_from_list_page(soup, config):
    products_to_enrich = []
    table = soup.select_one("div#articles table")
    if not table: return []

    headers = [clean_text(th.get_text()) for th in table.select('thead th')]
    
    try:
        article_no_idx = next(i for i, h in enumerate(headers) if h in config['article_labels'])
        name_idx = next(i for i, h in enumerate(headers) if h == config['name_label'])
    except StopIteration:
        return []

    for row in table.select('tbody tr'):
        cols = row.find_all('td')
        if len(cols) <= max(article_no_idx, name_idx): continue

        article_no = clean_text(cols[article_no_idx].get_text())
        product_name = clean_text(cols[name_idx].get_text())
        link_tag = cols[article_no_idx].find('a')
        page_url = urljoin("https://www.mediplast.com/", link_tag['href']) if link_tag else None

        if article_no and product_name and page_url:
            products_to_enrich.append({
                "article_no": article_no,
                "product_name": product_name,
                "page_url": page_url
            })
    return products_to_enrich

# --- Database & Crawler Logic ---

async def setup_database(db_path):
    async with aiosqlite.connect(db_path) as db:
        await db.execute("DROP TABLE IF EXISTS products")
        await db.execute('''
            CREATE TABLE IF NOT EXISTS products (
                article_no TEXT NOT NULL, lang TEXT NOT NULL, product_name TEXT,
                category_1 TEXT, category_2 TEXT, category_3 TEXT, description TEXT,
                additional_text TEXT, unit TEXT, package_size INTEGER, image_url TEXT,
                documents_json TEXT, page_url TEXT,
                scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (article_no, lang)
            )
        ''')
        await db.commit()
    print(f"Database '{db_path}' created with the new schema.")

async def check_if_priority_exists(db_path, article_no):
    async with aiosqlite.connect(db_path) as db:
        async with db.execute("SELECT 1 FROM products WHERE article_no = ? AND lang = ?", (article_no, PRIORITY_LANG)) as cursor:
            return await cursor.fetchone() is not None

async def save_to_db(lock, db_path, data, processed_count, shutdown_event):
    if MAX_ITEMS_TO_SCRAPE and processed_count.value >= MAX_ITEMS_TO_SCRAPE:
        if not shutdown_event.is_set():
            shutdown_event.set()
        return

    async with lock:
        if MAX_ITEMS_TO_SCRAPE and processed_count.value >= MAX_ITEMS_TO_SCRAPE: return
        
        try:
            async with aiosqlite.connect(db_path) as db:
                await db.execute(
                    """INSERT INTO products (article_no, lang, product_name, category_1, category_2, category_3, description,
                                             additional_text, unit, package_size, image_url, documents_json, page_url)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                       ON CONFLICT(article_no, lang) DO UPDATE SET
                         product_name=excluded.product_name, category_1=excluded.category_1, category_2=excluded.category_2,
                         category_3=excluded.category_3, description=excluded.description, additional_text=excluded.additional_text,
                         unit=excluded.unit, package_size=excluded.package_size, image_url=excluded.image_url,
                         documents_json=excluded.documents_json, page_url=excluded.page_url, scraped_at=CURRENT_TIMESTAMP""",
                    (
                        data['article_no'], data['lang'], data['product_name'], data['categories']['category_1'],
                        data['categories']['category_2'], data['categories']['category_3'], data['description'],
                        data['specs']['additional_text'], data['specs']['unit'], data['specs']['package_size'],
                        data['image_url'], json.dumps(data.get("documents", []), ensure_ascii=False), data['page_url']
                    )
                )
                await db.commit()
                processed_count.value += 1
                limit_str = f"/{MAX_ITEMS_TO_SCRAPE}" if MAX_ITEMS_TO_SCRAPE else ""
                print(f"  [SAVED] {data['article_no']} ({data['lang'].upper()}) | Total: {processed_count.value}{limit_str}")
        except Exception as e:
            print(f"    - DB Error for {data.get('article_no')}: {e}", file=sys.stderr)
        
        if MAX_ITEMS_TO_SCRAPE and processed_count.value >= MAX_ITEMS_TO_SCRAPE and not shutdown_event.is_set():
             print(f"\n[!] Reached scrape limit of {MAX_ITEMS_TO_SCRAPE}. Signaling shutdown.")
             shutdown_event.set()

async def worker(queue, context, db_path, db_lock, lang, config, visited_urls, processed_count, shutdown_event):
    page = await context.new_page()

    while not shutdown_event.is_set():
        try:
            url_to_process, context_data = await asyncio.wait_for(queue.get(), timeout=1.0)
        except asyncio.TimeoutError:
            continue
        
        if url_to_process in visited_urls:
            queue.task_done()
            continue

        print(f"-> Processing [{lang.upper()}]: {url_to_process}")
        visited_urls.add(url_to_process)

        try:
            await page.goto(url_to_process, wait_until="networkidle", timeout=30000)
            html = await page.content()
            soup = BeautifulSoup(html, "html.parser")
            
            if soup.select_one("div#articles table"):
                discovered_products = discover_products_from_list_page(soup, config)
                print(f"  [i] Discovery page: Found {len(discovered_products)} potential products.")
                for product in discovered_products:
                    if lang != PRIORITY_LANG and await check_if_priority_exists(db_path, product['article_no']):
                        continue
                    await queue.put((product['page_url'], {"product_name": product['product_name']}))

            elif soup.select_one("table#specification_table"):
                spec_table = soup.select_one("table#specification_table")
                parsed_specs = parse_specs_from_table(spec_table, config)
                article_no = parsed_specs.get('article_no')

                if not article_no:
                    queue.task_done()
                    continue

                if lang != PRIORITY_LANG and await check_if_priority_exists(db_path, article_no):
                    queue.task_done()
                    continue

                all_images = collect_images(soup)
                
                product_data = {
                    "article_no": article_no, "lang": lang,
                    "product_name": context_data.get('product_name') or clean_text(soup.select_one('h1.contact-label').get_text()),
                    "page_url": url_to_process, "categories": parse_breadcrumbs(soup, config),
                    "description": parse_fakta_description(soup, config), "specs": parsed_specs,
                    "image_url": choose_primary_image(all_images, article_no),
                    "documents": []
                }
                await save_to_db(db_lock, db_path, product_data, processed_count, shutdown_event)
            
            content_selector = f'a[href*="/{config["country_code"]}/{config["products_slug"]}/"]'
            for a in soup.select(content_selector):
                next_url = urljoin("https://www.mediplast.com/", a["href"])
                if next_url not in visited_urls:
                    await queue.put((next_url, {}))

        except Exception as e:
            print(f"    - Error on page {url_to_process}: {type(e).__name__} - {e}", file=sys.stderr)
        
        queue.task_done()
    
    await page.close()

async def main():
    await setup_database(DB_PATH)
    t0 = time.time()
    
    class Counter:
        def __init__(self): self.value = 0
    processed_count = Counter()
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        shutdown_event = asyncio.Event()

        for lang in LANG_ORDER:
            if shutdown_event.is_set():
                break

            config = SITE_CONFIG[lang]
            start_url = f"https://www.mediplast.com/{config['country_code']}/{config['products_slug']}"
            
            print(f"\n{'='*20} STARTING CRAWL FOR: {lang.upper()} {'='*20}")
            
            queue = asyncio.Queue()
            visited_urls = set()
            db_lock = asyncio.Lock()
            await queue.put((start_url, {}))
            
            worker_tasks = [asyncio.create_task(
                worker(queue, context, DB_PATH, db_lock, lang, config, visited_urls, processed_count, shutdown_event)
            ) for _ in range(WORKERS)]
            
            join_task = asyncio.create_task(queue.join())
            shutdown_waiter = asyncio.create_task(shutdown_event.wait())
            
            await asyncio.wait([join_task, shutdown_waiter], return_when=asyncio.FIRST_COMPLETED)

            join_task.cancel()
            shutdown_waiter.cancel()
            for task in worker_tasks: task.cancel()
            await asyncio.gather(*worker_tasks, return_exceptions=True)

            print(f"--- Crawl for '{lang.upper()}' complete. ---")

        await browser.close()

    print(f"\n[DONE] Full multi-language crawl finished.")
    print(f"Total products saved: {processed_count.value}")
    print(f"Total time: {time.time() - t0:.2f} seconds.")
    print(f"Database saved to '{DB_PATH}'.")

if __name__ == "__main__":
    asyncio.run(main())