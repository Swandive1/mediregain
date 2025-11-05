from flask import Blueprint, jsonify, request
from app.models.category import Category
from app import db

categories_bp = Blueprint('categories', __name__)

@categories_bp.route('/', methods=['GET'])
def get_categories():
    """Get all categories with full details for admin interface"""
    try:
        # Get all categories in one query
        categories = Category.query.order_by(Category.full_path).all()
        
        # Create a lookup for parent names
        parent_ids = set(cat.parent_id for cat in categories if cat.parent_id)
        parent_lookup = {}
        if parent_ids:
            parents = Category.query.filter(Category.id.in_(parent_ids)).all()
            parent_lookup = {p.id: p.name for p in parents}
        
        # Get product counts for all categories in one query
        from app.models.product import Product
        category_ids = [cat.id for cat in categories]
        product_counts = db.session.query(
            Product.category_id,
            db.func.count(Product.article_no)
        ).filter(
            Product.category_id.in_(category_ids)
        ).group_by(Product.category_id).all()
        
        # Create a lookup for product counts
        count_lookup = {cat_id: count for cat_id, count in product_counts}
        
        categories_data = []
        for cat in categories:
            categories_data.append({
                'id': cat.id,
                'name': cat.name,
                'full_path': cat.full_path,
                'level': cat.level,
                'parent_id': cat.parent_id,
                'parent': parent_lookup.get(cat.parent_id),
                'products_count': count_lookup.get(cat.id, 0)
            })
        
        return jsonify(categories_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@categories_bp.route('/hierarchy', methods=['GET'])
def get_categories_hierarchy():
    """Get categories in hierarchical structure"""
    try:
        categories = Category.get_all_ordered()
        categories_data = [cat.to_dict() for cat in categories]
        return jsonify({
            'categories': categories_data,
            'total': len(categories_data)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@categories_bp.route('/stats', methods=['GET'])
def get_category_stats():
    """Get category statistics"""
    try:
        total_categories = Category.query.count()
        root_categories = Category.query.filter_by(parent_id=None).count()
        
        # Get category usage stats
        from app.models.product import Product
        category_usage = db.session.query(
            Category.name,
            Category.full_path,
            db.func.count(Product.article_no)
        ).outerjoin(Product).group_by(Category.id).all()
        
        return jsonify({
            'total_categories': total_categories,
            'root_categories': root_categories,
            'category_usage': [
                {
                    'name': name,
                    'full_path': full_path,
                    'product_count': count
                }
                for name, full_path, count in category_usage
            ]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@categories_bp.route('/', methods=['POST'])
def create_category():
    """Create a new category"""
    try:
        data = request.get_json()
        name = data.get('name', '').strip()
        parent_id = data.get('parent_id')
        
        if not name:
            return jsonify({'error': 'Category name is required'}), 400
        
        # Check if category with same name already exists under the same parent
        existing = Category.query.filter_by(name=name, parent_id=parent_id).first()
        if existing:
            return jsonify({'error': 'Category with this name already exists under the same parent'}), 400
        
        # Create new category
        category = Category(
            name=name,
            parent_id=parent_id
        )
        
        db.session.add(category)
        db.session.commit()
        
        # Update full_path and level
        category.update_full_path()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'category': {
                'id': category.id,
                'name': category.name,
                'full_path': category.full_path,
                'level': category.level,
                'parent_id': category.parent_id
            }
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@categories_bp.route('/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    """Update an existing category"""
    try:
        category = Category.query.get(category_id)
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        data = request.get_json()
        name = data.get('name', '').strip()
        parent_id = data.get('parent_id')
        
        if not name:
            return jsonify({'error': 'Category name is required'}), 400
        
        # Check if category with same name already exists under the same parent
        existing = Category.query.filter(
            Category.name == name,
            Category.parent_id == parent_id,
            Category.id != category_id
        ).first()
        if existing:
            return jsonify({'error': 'Category with this name already exists under the same parent'}), 400
        
        # Update category
        category.name = name
        category.parent_id = parent_id
        category.update_full_path()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'category': {
                'id': category.id,
                'name': category.name,
                'full_path': category.full_path,
                'level': category.level,
                'parent_id': category.parent_id
            }
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@categories_bp.route('/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    """Delete a category"""
    try:
        category = Category.query.get(category_id)
        if not category:
            return jsonify({'error': 'Category not found'}), 404
        
        # Check if category has children
        children = Category.query.filter_by(parent_id=category_id).count()
        if children > 0:
            return jsonify({'error': 'Cannot delete category with subcategories'}), 400
        
        # Check if category has products
        from app.models.product import Product
        product_count = Product.query.filter_by(category_id=category_id).count()
        if product_count > 0:
            return jsonify({'error': f'Cannot delete category with {product_count} products'}), 400
        
        db.session.delete(category)
        db.session.commit()
        
        return jsonify({'success': True})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500