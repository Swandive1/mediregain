from flask import Blueprint, request, jsonify
from app.models.product import Product
from app import db
import json
from datetime import datetime

products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
def get_products():
    """Get all products with optional filtering and pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    search = request.args.get('search', '')
    category = request.args.get('category', '')
    lang = request.args.get('lang', '')
    
    # Use join to get category data in one query
    from app.models.category import Category
    query = db.session.query(Product, Category).outerjoin(Category, Product.category_id == Category.id)
    
    # Apply filters
    if search:
        query = query.filter(
            (Product.product_name.contains(search)) |
            (Product.article_no.contains(search))
        )
    
    if category:
        # Filter by category_id if it's a number, otherwise by category_1 for backward compatibility
        try:
            category_id = int(category)
            query = query.filter(Product.category_id == category_id)
        except ValueError:
            query = query.filter(Product.category_1 == category)
    
    if lang:
        query = query.filter(Product.lang == lang)
    
    # Get total count for pagination
    total_count = query.count()
    
    # Apply pagination
    offset = (page - 1) * per_page
    results = query.offset(offset).limit(per_page).all()
    
    # Convert to dict format - optimized without to_dict()
    products = []
    for product, category in results:
        # Build category path efficiently
        if category:
            category_path = category.full_path
        else:
            # Fallback to old system
            categories = [cat for cat in [product.category_1, product.category_2, product.category_3] if cat]
            category_path = ' / '.join(categories) if categories else 'Uncategorized'
        
        # Handle scraped_at efficiently
        scraped_at_value = None
        if product.scraped_at:
            if hasattr(product.scraped_at, 'isoformat'):
                scraped_at_value = product.scraped_at.isoformat()
            else:
                scraped_at_value = str(product.scraped_at)
        
        # Handle created_at and updated_at efficiently
        created_at_value = None
        if product.created_at:
            if hasattr(product.created_at, 'isoformat'):
                created_at_value = product.created_at.isoformat()
            else:
                created_at_value = str(product.created_at)
        
        updated_at_value = None
        if product.updated_at:
            if hasattr(product.updated_at, 'isoformat'):
                updated_at_value = product.updated_at.isoformat()
            else:
                updated_at_value = str(product.updated_at)
        
        product_dict = {
            'article_no': product.article_no,
            'lang': product.lang,
            'product_name': product.product_name,
            'category_id': product.category_id,
            'category_1': product.category_1,
            'category_2': product.category_2,
            'category_3': product.category_3,
            'description': product.description,
            'additional_text': product.additional_text,
            'unit': product.unit,
            'package_size': product.package_size,
            'image_url': product.image_url,
            'documents_json': product.documents_json,
            'page_url': product.page_url,
            'tags': product.tags,
            'scraped_at': scraped_at_value,
            'created_at': created_at_value,
            'updated_at': updated_at_value,
            'category_path': category_path
        }
        products.append(product_dict)
    
    # Calculate pagination info
    pages = (total_count + per_page - 1) // per_page
    has_next = page < pages
    has_prev = page > 1
    
    return jsonify({
        'products': products,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': total_count,
            'pages': pages,
            'has_next': has_next,
            'has_prev': has_prev
        }
    })

@products_bp.route('/<article_no>', methods=['GET'])
def get_product(article_no):
    """Get a specific product by article number"""
    product = Product.query.get(article_no)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    
    return jsonify(product.to_dict())

@products_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all unique categories"""
    categories = Product.get_unique_categories()
    return jsonify({'categories': categories})

@products_bp.route('/categories/<category>/subcategories', methods=['GET'])
def get_subcategories(category):
    """Get subcategories for a given category"""
    subcategories = Product.get_subcategories(category)
    return jsonify({'subcategories': subcategories})

@products_bp.route('/stats', methods=['GET'])
def get_product_stats():
    """Get product statistics"""
    total_products = Product.query.count()
    products_by_lang = db.session.query(
        Product.lang, 
        db.func.count(Product.article_no)
    ).group_by(Product.lang).all()
    
    products_by_category = db.session.query(
        Product.category_1, 
        db.func.count(Product.article_no)
    ).filter(Product.category_1.isnot(None)).group_by(Product.category_1).all()
    
    return jsonify({
        'total_products': total_products,
        'by_language': dict(products_by_lang),
        'by_category': dict(products_by_category)
    })

@products_bp.route('/export', methods=['GET'])
def export_products():
    """Export all products as JSON"""
    products = Product.query.all()
    products_data = [product.to_dict() for product in products]
    
    return jsonify({
        'products': products_data,
        'exported_at': datetime.now().isoformat(),
        'total_count': len(products_data)
    })

@products_bp.route('/', methods=['POST'])
def create_product():
    """Create a new product"""
    data = request.get_json()
    
    # Create new product
    product = Product(
        article_no=data.get('article_no'),
        product_name=data.get('product_name'),
        description=data.get('description'),
        category_id=data.get('category_id'),
        category_1=data.get('category_1'),
        tags=data.get('tags'),
        lang=data.get('lang', 'sv'),  # Default to Swedish
        barcode=data.get('barcode'),
        status=data.get('status', 'published'),
        featured=data.get('featured', False)
    )
    
    try:
        db.session.add(product)
        db.session.commit()
        return jsonify({'success': True, 'product': product.to_dict()})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@products_bp.route('/<article_no>', methods=['PUT'])
def update_product(article_no):
    """Update an existing product"""
    product = Product.query.get(article_no)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    
    data = request.get_json()
    
    # Update product fields
    if 'product_name' in data:
        product.product_name = data['product_name']
    if 'description' in data:
        product.description = data['description']
    if 'category_id' in data:
        product.category_id = data['category_id']
    if 'category_1' in data:
        product.category_1 = data['category_1']
    if 'tags' in data:
        product.tags = data['tags']
    if 'lang' in data:
        product.lang = data['lang']
    if 'barcode' in data:
        product.barcode = data['barcode']
    if 'status' in data:
        product.status = data['status']
    if 'featured' in data:
        product.featured = data['featured']
    
    try:
        db.session.commit()
        return jsonify({'success': True, 'product': product.to_dict()})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
