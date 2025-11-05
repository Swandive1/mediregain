import argparse
import json
import csv
import sqlite3
import sys

def main():
    parser = argparse.ArgumentParser(description="Merge crawled product data from an SQLite DB with an original input CSV.")
    parser.add_argument("--db", required=True, help="The master SQLite database file from the crawler (e.g., mediplast.db).")
    parser.add_argument("--input-csv", required=True, help="Your original input CSV with Item No. (e.g., items_vendor_split.csv).")
    parser.add_argument("--output-csv", required=True, help="The final, merged output CSV file.")
    args = parser.parse_args()

    print("Connecting to database and loading crawled products...")
    product_database = {}
    try:
        con = sqlite3.connect(args.db)
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        for row in cur.execute("SELECT * FROM products ORDER BY lang='sv' DESC"):
            article_no = row['article_no']
            if article_no not in product_database:
                 product_database[article_no] = dict(row)
        con.close()
    except Exception as e:
        sys.exit(f"ERROR: Could not read database '{args.db}': {e}")

    print(f"Loaded {len(product_database)} unique products from the database.")
    print(f"Matching against '{args.input_csv}'...")

    final_results = []
    input_headers = []
    all_spec_keys = set()
    rows_to_process = []

    # First pass to collect all spec keys
    with open(args.input_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        input_headers = reader.fieldnames
        rows_to_process = list(reader)
        for row in rows_to_process:
            item_no = row.get("Item No.")
            matched_product = product_database.get(item_no)
            if matched_product:
                try:
                    specs = json.loads(matched_product.get('specs_json', '{}'))
                    all_spec_keys.update(specs.keys())
                except (json.JSONDecodeError, TypeError):
                    continue
    
    # Second pass to build the final results
    for row in rows_to_process:
        item_no = row.get("Item No.")
        matched_product = product_database.get(item_no)
        if matched_product:
            try:
                specs = json.loads(matched_product.get('specs_json', '{}'))
            except (json.JSONDecodeError, TypeError):
                specs = {}
            merged_row = {**row, **matched_product, **specs, 'status': 'found_in_crawl'}
            final_results.append(merged_row)
        else:
            row['status'] = 'not_found_in_crawl'
            final_results.append(row)

    print("Writing final merged data...")
    scraped_headers = ['status', 'page_url', 'lang', 'title', 'description', 'primary_image_url', 'all_image_urls_json', 'documents_json']
    output_headers = input_headers + scraped_headers + sorted(list(all_spec_keys))
    
    with open(args.output_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=output_headers, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(final_results)

    print(f"\n[DONE] Merged data saved to '{args.output_csv}'.")

if __name__ == "__main__":
    main()