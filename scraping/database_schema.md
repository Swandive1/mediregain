# MediPlast Database Schema

## Overview
The `mediplast.db` database contains product information scraped from the MediPlast website. The database uses SQLite and contains **5,828 product records** across multiple languages.

## Database Structure

### Tables
- **products** - Main table containing product information

### Products Table Schema

| Field Name | Data Type | Constraints | Description |
|------------|-----------|-------------|-------------|
| `article_no` | TEXT | NOT NULL, PRIMARY KEY | Unique product article number |
| `lang` | TEXT | NOT NULL, PRIMARY KEY | Language code (sv, dk, fi) |
| `page_url` | TEXT | NULL | URL of the product page |
| `title` | TEXT | NULL | Product title/name |
| `description` | TEXT | NULL | Product description |
| `primary_image_url` | TEXT | NULL | URL of the main product image |
| `all_image_urls_json` | TEXT | NULL | JSON array of all product image URLs |
| `specs_json` | TEXT | NULL | JSON object containing product specifications |
| `documents_json` | TEXT | NULL | JSON array of document URLs (currently empty) |
| `scraped_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp when record was scraped |

### Primary Key
- Composite primary key: `(article_no, lang)`
- This allows the same product to exist in multiple languages

## Data Content Analysis

### Languages Supported
- **sv** - Swedish
- **dk** - Danish  
- **fi** - Finnish

### JSON Field Structures

#### `all_image_urls_json`
Contains an array of image URLs:
```json
[
  "https://www.mediplast.com/media/r3xe2itm/flag_se.jpg",
  "https://www.mediplast.com/media/szipk4ab/products_gray.svg", 
  "https://www.mediplast.com/media/iqrnicyk/produkter_allman_ytdesinfektion-333403469.jpg",
  "https://www.mediplast.com/media/l1rlkwws/70573.jpg"
]
```

#### `specs_json`
Contains product specifications as key-value pairs:
```json
{
  "Artikelnummer": "70573",
  "Kompletterande text": "20x60cm för rengöring",
  "Enhet": "ST",
  "Förp.strl.": "50"
}
```

Common specification fields include:
- **Artikelnummer** - Article number
- **Kompletterande text** - Additional description text
- **Enhet** - Unit of measurement
- **Förp.strl.** - Package size

#### `documents_json`
Currently appears to be empty or contain minimal data across all records.

## Sample Data

### Product Examples
1. **Article 70573** (Swedish)
   - Title: "Ytdesinfektion"
   - Description: Empty
   - Specs: 20x60cm för rengöring, Unit: ST, Package: 50

2. **Article 601700050** (Swedish)
   - Title: "Elektroder"
   - Description: 869 characters
   - Specs: Långtidselektrod vuxen/50, 1000 st/fp, Unit: ST, Package: 1000

3. **Article 50125** (Swedish)
   - Title: "Ytdesinfektion"
   - Description: Empty
   - Specs: 20x20cm blå desinfektion vid livsmedel Mini, Unit: ST, Package: 1000

## Database Statistics
- **Total Records**: 5,828
- **Languages**: 3 (sv, dk, fi)
- **Unique Products**: Estimated ~1,943 (5,828 ÷ 3 languages)
- **Data Completeness**: 
  - All records have article_no and lang
  - Most have titles and specs
  - Descriptions vary in length
  - Image URLs are commonly populated
  - Documents are mostly empty

## Usage Notes
- The database is designed for multi-language product catalogs
- JSON fields allow flexible storage of structured data
- The composite primary key enables language-specific product variations
- All timestamps are automatically set to current time on insert
