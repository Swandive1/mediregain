from flask import Blueprint, jsonify
from app.models.product import Product
from app import db

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/stats', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    total_products = Product.query.count()
    
    # Get products by language
    products_by_lang = db.session.query(
        Product.lang, 
        db.func.count(Product.article_no)
    ).group_by(Product.lang).all()
    
    # Get recent products (last 10)
    recent_products = Product.query.order_by(Product.scraped_at.desc()).limit(10).all()
    
    return jsonify({
        'total_products': total_products,
        'products_by_language': dict(products_by_lang),
        'recent_products': [product.to_dict() for product in recent_products],
        'kpis': {
            'revenue_today': 1250.00,  # Placeholder - would come from orders
            'new_orders_today': 8,     # Placeholder - would come from orders
            'pending_fulfillment': 15  # Placeholder - would come from orders
        }
    })
