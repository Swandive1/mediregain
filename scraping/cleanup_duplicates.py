#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Database Duplicate Cleanup Tool for Mediplast Scraper

This script intelligently removes duplicate products from the database based on
a defined priority system.

Rule: For any given `article_no` that has multiple language entries:
  1. The 'sv' (Swedish) version is considered the master record. If it exists,
     all other language versions for that article_no are deleted.
  2. If no 'sv' version exists, the most recently scraped record (based on the
     'scraped_at' timestamp) is kept, and all others are deleted.

Usage:
  # 1. See what would be deleted without actually changing anything (RECOMMENDED FIRST STEP)
  python cleanup_duplicates.py --db mediplast.db --dry-run

  # 2. Run the cleanup for real
  python cleanup_duplicates.py --db mediplast.db
"""
import sqlite3
import argparse
from collections import defaultdict

# --- Configuration ---
PRIORITY_LANG = 'sv'

def find_duplicates(cursor):
    """Finds all article numbers that have more than one language entry."""
    cursor.execute("""
        SELECT article_no, COUNT(article_no)
        FROM products
        GROUP BY article_no
        HAVING COUNT(article_no) > 1
    """)
    return [row[0] for row in cursor.fetchall()]

def get_product_versions(cursor, article_no):
    """Gets all versions of a product for a given article number."""
    # NOTE: The schema in crawl_mediplast.py doesn't have an `id`.
    # We rely on the composite key (article_no, lang) to identify rows.
    cursor.execute("""
        SELECT lang, scraped_at
        FROM products
        WHERE article_no = ?
    """, (article_no,))
    return cursor.fetchall()

def cleanup_duplicates(db_path, dry_run=True):
    """
    Connects to the database and runs the cleanup process.
    """
    if dry_run:
        print("--- RUNNING IN DRY-RUN MODE ---")
        print("No changes will be made to the database.\n")
    else:
        print("--- RUNNING IN LIVE MODE ---")
        print("Database will be modified.\n")

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        articles_with_dupes = find_duplicates(cursor)

        if not articles_with_dupes:
            print("✅ No duplicate article numbers found. Database is clean.")
            return

        print(f"Found {len(articles_with_dupes)} article numbers with duplicate entries. Processing...")
        total_deleted = 0

        for article_no in articles_with_dupes:
            versions = get_product_versions(cursor, article_no)
            
            # Create a dictionary of lang -> scraped_at
            version_map = {lang: ts for lang, ts in versions}

            lang_to_keep = None
            langs_to_delete = []

            # Rule 1: Check for the priority language
            if PRIORITY_LANG in version_map:
                lang_to_keep = PRIORITY_LANG
                print(f"  - Processing '{article_no}': Found priority version '{PRIORITY_LANG}'.")
            else:
                # Rule 2: No priority lang, find the most recent
                # Sort by timestamp (desc) and pick the first one
                most_recent = sorted(versions, key=lambda x: x[1], reverse=True)[0]
                lang_to_keep = most_recent[0]
                print(f"  - Processing '{article_no}': No priority version. Keeping most recent ('{lang_to_keep}').")

            # Determine which languages to delete
            langs_to_delete = [lang for lang in version_map if lang != lang_to_keep]

            if not langs_to_delete:
                print(f"  - WARNING: Logic error for '{article_no}'. No versions to delete.")
                continue

            print(f"    - Keeping: '{lang_to_keep}'")
            print(f"    - Deleting: {langs_to_delete}")

            if not dry_run:
                try:
                    # Create a placeholder string for the IN clause
                    placeholders = ', '.join('?' for _ in langs_to_delete)
                    query = f"DELETE FROM products WHERE article_no = ? AND lang IN ({placeholders})"
                    
                    params = [article_no] + langs_to_delete
                    cursor.execute(query, params)
                    total_deleted += len(langs_to_delete)
                except sqlite3.Error as e:
                    print(f"    - ❗️ DATABASE ERROR for '{article_no}': {e}")
                    conn.rollback() # Rollback on error
                    return

        if not dry_run:
            print("\nCommitting changes to the database...")
            conn.commit()

        print("\n--- Cleanup Summary ---")
        print(f"Processed: {len(articles_with_dupes)} articles with duplicates.")
        if dry_run:
            print("Mode: Dry-run. No rows were deleted.")
        else:
            print(f"Total rows deleted: {total_deleted}")
        print("✅ Cleanup complete.")

    except sqlite3.Error as e:
        print(f"\n❌ An error occurred: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Clean up duplicate product entries from the Mediplast database.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("--db", required=True, help="Path to the SQLite database file (e.g., mediplast.db).")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be deleted without making any changes."
    )
    args = parser.parse_args()

    cleanup_duplicates(args.db, args.dry_run)