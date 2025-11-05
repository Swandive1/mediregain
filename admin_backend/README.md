# Mediplast Admin Backend

A dynamic Python Flask backend for the Mediplast admin system that replaces hardcoded data with database-driven content.

## Features

- **Dynamic Product Management**: Real-time product data from SQLite database
- **Category Management**: Hierarchical category structure with filtering
- **RESTful API**: Clean API endpoints for all admin functions
- **Responsive Design**: Maintains the original admin UI design
- **Database Integration**: Direct connection to `mediplast_final.db`

## Project Structure

```
admin_backend/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models/
│   │   ├── __init__.py
│   │   └── product.py           # Product database model
│   ├── routes/
│   │   ├── main.py              # Main page routes
│   │   ├── products.py          # Product API endpoints
│   │   ├── categories.py        # Category API endpoints
│   │   ├── orders.py            # Order API endpoints (placeholder)
│   │   ├── customers.py         # Customer API endpoints (placeholder)
│   │   ├── admin_users.py       # Admin user endpoints (placeholder)
│   │   ├── lots.py              # Lot management endpoints (placeholder)
│   │   └── dashboard.py         # Dashboard API endpoints
│   ├── templates/
│   │   ├── base.html            # Base template
│   │   ├── dashboard.html       # Dashboard page
│   │   └── products.html        # Products page
│   └── static/
│       ├── css/
│       │   └── style.css        # Original admin styles
│       └── js/
│           ├── main.js          # Original sidebar functionality
│           └── admin.js         # Enhanced admin functionality
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Database Schema

The system connects to `scraping/mediplast_final.db` with the following product table structure:

- `article_no` (TEXT, PRIMARY KEY)
- `lang` (TEXT) - Language code (sv, no, fi)
- `product_name` (TEXT) - Product name
- `category_1` (TEXT) - Main category
- `category_2` (TEXT) - Subcategory
- `category_3` (TEXT) - Sub-subcategory
- `description` (TEXT) - Product description
- `additional_text` (TEXT) - Additional product info
- `unit` (TEXT) - Unit of measurement
- `package_size` (INTEGER) - Package size
- `image_url` (TEXT) - Product image URL
- `documents_json` (TEXT) - JSON documents
- `page_url` (TEXT) - Original product page URL
- `scraped_at` (TIMESTAMP) - Scraping timestamp

## Installation & Setup

1. **Install Python Dependencies**:
   ```bash
   cd admin_backend
   pip install -r requirements.txt
   ```

2. **Verify Database Path**:
   Ensure the database path in `app/__init__.py` is correct:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../scraping/mediplast_final.db'
   ```

3. **Run the Application**:
   ```bash
   python run.py
   ```

4. **Access the Admin Panel**:
   Open your browser and navigate to `http://localhost:5000`

## API Endpoints

### Products
- `GET /api/products` - Get all products with pagination and filtering
- `GET /api/products/<article_no>` - Get specific product
- `GET /api/products/categories` - Get all categories
- `GET /api/products/stats` - Get product statistics
- `GET /api/products/export` - Export all products as JSON

### Categories
- `GET /api/categories` - Get hierarchical category structure
- `GET /api/categories/<category_name>` - Get specific category details

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics and KPIs

## Key Features Implemented

### Products Page (`/products`)
- ✅ Real-time data loading from database
- ✅ Search functionality (by name or article number)
- ✅ Category filtering
- ✅ Language filtering
- ✅ Pagination
- ✅ Product image display
- ✅ Export functionality
- ✅ Responsive design

### Dashboard (`/`)
- ✅ Dynamic KPI cards
- ✅ Recent products display
- ✅ Real-time data updates

## Development Notes

### Adding New Features
1. Create new model in `app/models/`
2. Add API routes in `app/routes/`
3. Create template in `app/templates/`
4. Update navigation in `_sidebar.html`

### Database Modifications
- Models are defined in `app/models/`
- Database connection is configured in `app/__init__.py`
- Use Flask-SQLAlchemy for database operations

### Frontend Integration
- Original CSS and JavaScript are preserved
- New functionality is added in `admin.js`
- Templates extend the base template for consistency

## Next Steps

1. **Implement Remaining Modules**:
   - Orders management
   - Customer management
   - Admin user management
   - Lot management

2. **Add Authentication**:
   - User login/logout
   - Role-based access control
   - Session management

3. **Enhance Features**:
   - Real-time updates
   - Advanced filtering
   - Bulk operations
   - Data validation

4. **Production Deployment**:
   - Environment configuration
   - Database optimization
   - Security hardening
   - Performance monitoring

## Backup

Original admin files are backed up in `admin_backup/` directory for reference.
