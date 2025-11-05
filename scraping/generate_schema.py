#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Database Schema Generator for Mediplast Scraping Project

This script generates and applies a comprehensive database schema for the scraping project.
It includes tables for products, categories, specifications, images, and audit logs.

Usage:
    python generate_schema.py --db mediplast.db [--apply] [--backup]
    
Options:
    --db: Database file path (default: mediplast.db)
    --apply: Actually apply the schema to the database
    --backup: Create backup before applying changes
    --drop-existing: Drop existing tables before creating new ones
"""

import argparse
import sqlite3
import json
import sys
from datetime import datetime
import shutil
from pathlib import Path

# Schema definitions
SCHEMA_VERSION = "1.0.0"

TABLES_SCHEMA = {
    "schema_info": """
        CREATE TABLE IF NOT EXISTS schema_info (
            version TEXT PRIMARY KEY,
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            description TEXT
        )
    """,
    
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            article_no TEXT NOT NULL,
            lang TEXT NOT NULL,
            page_url TEXT,
            title TEXT,
            description TEXT,
            primary_image_url TEXT,
            all_image_urls_json TEXT,
            specs_json TEXT,
            documents_json TEXT,
            category_id INTEGER,
            status TEXT DEFAULT 'active',
            scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(article_no, lang),
            FOREIGN KEY (category_id) REFERENCES categories(id)
        )
    """,
    
    "categories": """
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            slug TEXT UNIQUE,
            parent_id INTEGER,
            lang TEXT NOT NULL,
            url TEXT,
            description TEXT,
            level INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (parent_id) REFERENCES categories(id)
        )
    """,
    
    "product_specifications": """
        CREATE TABLE IF NOT EXISTS product_specifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            spec_name TEXT NOT NULL,
            spec_value TEXT,
            spec_type TEXT DEFAULT 'text',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
            UNIQUE(product_id, spec_name)
        )
    """,
    
    "product_images": """
        CREATE TABLE IF NOT EXISTS product_images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            image_url TEXT NOT NULL,
            is_primary BOOLEAN DEFAULT FALSE,
            alt_text TEXT,
            width INTEGER,
            height INTEGER,
            file_size INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
        )
    """,
    
    "product_documents": """
        CREATE TABLE IF NOT EXISTS product_documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            document_url TEXT NOT NULL,
            document_type TEXT,
            title TEXT,
            file_size INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
        )
    """,
    
    "scraping_sessions": """
        CREATE TABLE IF NOT EXISTS scraping_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lang TEXT NOT NULL,
            start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            end_time TIMESTAMP,
            total_products INTEGER DEFAULT 0,
            new_products INTEGER DEFAULT 0,
            updated_products INTEGER DEFAULT 0,
            errors INTEGER DEFAULT 0,
            status TEXT DEFAULT 'running',
            config_json TEXT
        )
    """,
    
    "scraping_errors": """
        CREATE TABLE IF NOT EXISTS scraping_errors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            url TEXT,
            error_type TEXT,
            error_message TEXT,
            stack_trace TEXT,
            occurred_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES scraping_sessions(id)
        )
    """,
    
    "data_quality_checks": """
        CREATE TABLE IF NOT EXISTS data_quality_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            check_name TEXT NOT NULL,
            check_type TEXT NOT NULL,
            passed BOOLEAN,
            details_json TEXT,
            checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """
}

INDEXES = [
    "CREATE INDEX IF NOT EXISTS idx_products_article_no ON products(article_no)",
    "CREATE INDEX IF NOT EXISTS idx_products_lang ON products(lang)",
    "CREATE INDEX IF NOT EXISTS idx_products_status ON products(status)",
    "CREATE INDEX IF NOT EXISTS idx_products_category ON products(category_id)",
    "CREATE INDEX IF NOT EXISTS idx_products_scraped_at ON products(scraped_at)",
    "CREATE INDEX IF NOT EXISTS idx_categories_parent ON categories(parent_id)",
    "CREATE INDEX IF NOT EXISTS idx_categories_lang ON categories(lang)",
    "CREATE INDEX IF NOT EXISTS idx_specs_product ON product_specifications(product_id)",
    "CREATE INDEX IF NOT EXISTS idx_specs_name ON product_specifications(spec_name)",
    "CREATE INDEX IF NOT EXISTS idx_images_product ON product_images(product_id)",
    "CREATE INDEX IF NOT EXISTS idx_images_primary ON product_images(is_primary)",
    "CREATE INDEX IF NOT EXISTS idx_documents_product ON product_documents(product_id)",
    "CREATE INDEX IF NOT EXISTS idx_sessions_lang ON scraping_sessions(lang)",
    "CREATE INDEX IF NOT EXISTS idx_sessions_status ON scraping_sessions(status)",
    "CREATE INDEX IF NOT EXISTS idx_errors_session ON scraping_errors(session_id)",
    "CREATE INDEX IF NOT EXISTS idx_quality_checks_type ON data_quality_checks(check_type)"
]

VIEWS = {
    "products_with_categories": """
        CREATE VIEW IF NOT EXISTS products_with_categories AS
        SELECT 
            p.*,
            c.name as category_name,
            c.slug as category_slug,
            c.level as category_level
        FROM products p
        LEFT JOIN categories c ON p.category_id = c.id
    """,
    
    "product_summary": """
        CREATE VIEW IF NOT EXISTS product_summary AS
        SELECT 
            lang,
            COUNT(*) as total_products,
            COUNT(CASE WHEN primary_image_url IS NOT NULL AND primary_image_url != '' THEN 1 END) as products_with_images,
            COUNT(CASE WHEN description IS NOT NULL AND description != '' THEN 1 END) as products_with_description,
            COUNT(CASE WHEN specs_json IS NOT NULL AND specs_json != '{}' THEN 1 END) as products_with_specs,
            MIN(scraped_at) as first_scraped,
            MAX(scraped_at) as last_scraped
        FROM products
        WHERE status = 'active'
        GROUP BY lang
    """,
    
    "latest_scraping_sessions": """
        CREATE VIEW IF NOT EXISTS latest_scraping_sessions AS
        SELECT 
            lang,
            MAX(start_time) as last_session_start,
            total_products,
            new_products,
            updated_products,
            errors,
            status
        FROM scraping_sessions
        GROUP BY lang
    """
}

TRIGGERS = [
    """
    CREATE TRIGGER IF NOT EXISTS update_products_timestamp 
    AFTER UPDATE ON products
    BEGIN
        UPDATE products SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END
    """,
    
    """
    CREATE TRIGGER IF NOT EXISTS validate_primary_image
    BEFORE INSERT ON product_images
    WHEN NEW.is_primary = TRUE
    BEGIN
        UPDATE product_images SET is_primary = FALSE 
        WHERE product_id = NEW.product_id AND is_primary = TRUE;
    END
    """,
    
    """
    CREATE TRIGGER IF NOT EXISTS validate_primary_image_update
    BEFORE UPDATE ON product_images
    WHEN NEW.is_primary = TRUE AND OLD.is_primary = FALSE
    BEGIN
        UPDATE product_images SET is_primary = FALSE 
        WHERE product_id = NEW.product_id AND is_primary = TRUE AND id != NEW.id;
    END
    """
]

def print_schema():
    """Print the complete schema to stdout"""
    print("-- Mediplast Scraping Database Schema")
    print(f"-- Generated on: {datetime.now().isoformat()}")
    print(f"-- Schema Version: {SCHEMA_VERSION}")
    print()
    
    print("-- Tables")
    for table_name, schema in TABLES_SCHEMA.items():
        print(f"-- {table_name.upper()}")
        print(schema.strip())
        print()
    
    print("-- Indexes")
    for index in INDEXES:
        print(index + ";")
    print()
    
    print("-- Views")
    for view_name, schema in VIEWS.items():
        print(f"-- {view_name.upper()}")
        print(schema.strip())
        print()
    
    print("-- Triggers")
    for trigger in TRIGGERS:
        print(trigger.strip())
        print()

def backup_database(db_path):
    """Create a backup of the existing database"""
    if not Path(db_path).exists():
        return None
        
    backup_path = f"{db_path}.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    shutil.copy2(db_path, backup_path)
    print(f"Backup created: {backup_path}")
    return backup_path

def apply_schema(db_path, drop_existing=False):
    """Apply the schema to the database"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Enable foreign keys
        cursor.execute("PRAGMA foreign_keys = ON")
        
        if drop_existing:
            print("Dropping existing tables...")
            # Get all tables except sqlite_master
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name != 'sqlite_master'")
            tables = cursor.fetchall()
            for (table_name,) in tables:
                cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
            
            # Drop views
            cursor.execute("SELECT name FROM sqlite_master WHERE type='view'")
            views = cursor.fetchall()
            for (view_name,) in views:
                cursor.execute(f"DROP VIEW IF EXISTS {view_name}")
        
        print("Creating tables...")
        for table_name, schema in TABLES_SCHEMA.items():
            print(f"  - {table_name}")
            cursor.execute(schema)
        
        print("Creating indexes...")
        for index in INDEXES:
            cursor.execute(index)
        
        print("Creating views...")
        for view_name, schema in VIEWS.items():
            print(f"  - {view_name}")
            cursor.execute(schema)
        
        print("Creating triggers...")
        for trigger in TRIGGERS:
            cursor.execute(trigger)
        
        # Record schema version
        cursor.execute("""
            INSERT OR REPLACE INTO schema_info (version, description)
            VALUES (?, ?)
        """, (SCHEMA_VERSION, "Generated schema with comprehensive product management structure"))
        
        conn.commit()
        print(f"Schema successfully applied to {db_path}")
        
        # Show summary
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'")
        table_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='index'")
        index_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='view'")
        view_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='trigger'")
        trigger_count = cursor.fetchone()[0]
        
        print(f"\nDatabase summary:")
        print(f"  Tables: {table_count}")
        print(f"  Indexes: {index_count}")
        print(f"  Views: {view_count}")
        print(f"  Triggers: {trigger_count}")
        
    except Exception as e:
        print(f"Error applying schema: {e}", file=sys.stderr)
        return False
    finally:
        conn.close()
    
    return True

def migrate_existing_data(db_path):
    """Migrate data from old schema to new schema"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if old products table exists with old structure
        cursor.execute("""
            SELECT sql FROM sqlite_master 
            WHERE type='table' AND name='products'
        """)
        result = cursor.fetchone()
        
        if result and 'id INTEGER PRIMARY KEY AUTOINCREMENT' not in result[0]:
            print("Migrating existing product data...")
            
            # Create temporary table with new structure
            cursor.execute("""
                CREATE TABLE products_new (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    article_no TEXT NOT NULL,
                    lang TEXT NOT NULL,
                    page_url TEXT,
                    title TEXT,
                    description TEXT,
                    primary_image_url TEXT,
                    all_image_urls_json TEXT,
                    specs_json TEXT,
                    documents_json TEXT,
                    category_id INTEGER,
                    status TEXT DEFAULT 'active',
                    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(article_no, lang)
                )
            """)
            
            # Copy data from old table
            cursor.execute("""
                INSERT INTO products_new 
                (article_no, lang, page_url, title, description, primary_image_url, 
                 all_image_urls_json, specs_json, documents_json, scraped_at)
                SELECT article_no, lang, page_url, title, description, primary_image_url,
                       all_image_urls_json, specs_json, documents_json, scraped_at
                FROM products
            """)
            
            # Drop old table and rename new one
            cursor.execute("DROP TABLE products")
            cursor.execute("ALTER TABLE products_new RENAME TO products")
            
            print("Data migration completed.")
        
        conn.commit()
        
    except Exception as e:
        print(f"Error during migration: {e}", file=sys.stderr)
        return False
    finally:
        conn.close()
    
    return True

def main():
    parser = argparse.ArgumentParser(
        description="Generate and apply database schema for Mediplast scraping project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Print schema to stdout
  python generate_schema.py
  
  # Apply schema to database
  python generate_schema.py --db mediplast.db --apply
  
  # Apply schema with backup
  python generate_schema.py --db mediplast.db --apply --backup
  
  # Drop existing tables and recreate
  python generate_schema.py --db mediplast.db --apply --drop-existing
        """
    )
    
    parser.add_argument("--db", default="mediplast.db", 
                       help="Database file path (default: mediplast.db)")
    parser.add_argument("--apply", action="store_true",
                       help="Apply the schema to the database")
    parser.add_argument("--backup", action="store_true",
                       help="Create backup before applying changes")
    parser.add_argument("--drop-existing", action="store_true",
                       help="Drop existing tables before creating new ones")
    parser.add_argument("--migrate", action="store_true",
                       help="Migrate existing data to new schema")
    
    args = parser.parse_args()
    
    if not args.apply:
        print_schema()
        return
    
    db_path = args.db
    
    # Create backup if requested
    if args.backup and Path(db_path).exists():
        backup_database(db_path)
    
    # Migrate existing data if requested
    if args.migrate and Path(db_path).exists():
        if not migrate_existing_data(db_path):
            sys.exit(1)
    
    # Apply schema
    if not apply_schema(db_path, args.drop_existing):
        sys.exit(1)
    
    print("\nSchema generation completed successfully!")

if __name__ == "__main__":
    main()

