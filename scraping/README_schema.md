# Database Schema for Mediplast Scraping

This directory contains the database schema and management tools for the Mediplast product scraping project.

## Files

- `generate_schema.py` - Main schema generator and database management tool
- `mediplast.db` - SQLite database file
- `crawl_mediplast.py` - Web scraper for Mediplast products
- `match_data.py` - Data matching and CSV export tool

## Schema Overview

The database schema includes the following tables:

### Core Tables

1. **products** - Main product information
   - `id` - Auto-incrementing primary key
   - `article_no` - Product article number
   - `lang` - Language code (sv, no, fi, dk)
   - `page_url` - Product page URL
   - `title` - Product title
   - `description` - Product description
   - `primary_image_url` - Main product image
   - `all_image_urls_json` - JSON array of all images
   - `specs_json` - JSON object of specifications
   - `documents_json` - JSON array of documents
   - `category_id` - Foreign key to categories table
   - `status` - Product status (active, inactive)
   - `scraped_at` - When the product was scraped
   - `updated_at` - Last update timestamp

2. **categories** - Product categories
   - Hierarchical structure with parent/child relationships
   - Multi-language support

3. **product_specifications** - Normalized product specifications
   - Extracted from the specs_json for better querying

4. **product_images** - Product images with metadata
   - Image URLs, dimensions, file sizes
   - Primary image designation

5. **product_documents** - Product documents and files
   - PDFs, manuals, certificates

### Audit Tables

6. **scraping_sessions** - Track scraping runs
   - Session metadata, statistics, configuration

7. **scraping_errors** - Error logging
   - Detailed error information for debugging

8. **data_quality_checks** - Quality assurance
   - Automated data quality validation results

9. **schema_info** - Schema versioning
   - Track schema versions and changes

## Usage

### Generate Schema

```bash
# Print schema to stdout
python generate_schema.py

# Apply schema to database
python generate_schema.py --db mediplast.db --apply

# Apply with backup
python generate_schema.py --db mediplast.db --apply --backup

# Drop existing tables and recreate
python generate_schema.py --db mediplast.db --apply --drop-existing

# Migrate existing data
python generate_schema.py --db mediplast.db --apply --migrate
```

### Query Examples

```sql
-- Get product summary by language
SELECT * FROM product_summary;

-- Find products without images
SELECT article_no, title, lang 
FROM products 
WHERE primary_image_url IS NULL OR primary_image_url = '';

-- Get products with their categories
SELECT * FROM products_with_categories 
WHERE lang = 'sv' 
ORDER BY category_name, title;

-- Check latest scraping sessions
SELECT * FROM latest_scraping_sessions;

-- Find products with specific specifications
SELECT p.article_no, p.title, ps.spec_name, ps.spec_value
FROM products p
JOIN product_specifications ps ON p.id = ps.product_id
WHERE ps.spec_name LIKE '%dimension%';
```

### Views Available

- `products_with_categories` - Products joined with category information
- `product_summary` - Summary statistics by language
- `latest_scraping_sessions` - Most recent scraping session per language

### Indexes

The schema includes optimized indexes for:
- Article number lookups
- Language filtering
- Category relationships
- Timestamp-based queries
- Specification searches

## Data Quality

The schema includes several data quality features:

1. **Foreign Key Constraints** - Ensure referential integrity
2. **Unique Constraints** - Prevent duplicate products per language
3. **Triggers** - Automatic timestamp updates, primary image validation
4. **Quality Check Tables** - Track data validation results

## Migration

The schema generator can migrate existing data from the old simple structure to the new normalized structure. Use the `--migrate` flag when applying the schema to existing databases.

## Backup

Always create backups before schema changes:

```bash
python generate_schema.py --db mediplast.db --apply --backup
```

This creates a timestamped backup file before applying changes.
