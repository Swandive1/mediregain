from flask import Blueprint, render_template, send_from_directory
import os

main_bp = Blueprint('main', __name__)

@main_bp.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(main_bp.root_path, '..', 'static'), 'favicon.ico', mimetype='image/vnd.microsoft.icon')

@main_bp.route('/images/<filename>')
def serve_image(filename):
    """Serve images from the static/images directory"""
    images_dir = os.path.join(main_bp.root_path, '..', 'static', 'images')
    return send_from_directory(images_dir, filename)

@main_bp.route('/sidebar')
def sidebar():
    return render_template('_sidebar.html')

@main_bp.route('/')
def dashboard():
    return render_template('dashboard.html')

@main_bp.route('/products')
def products():
    return render_template('products.html')

@main_bp.route('/categories')
def categories():
    return render_template('categories.html')

@main_bp.route('/orders')
def orders():
    return render_template('orders.html')

@main_bp.route('/fulfillment-queue')
def fulfillment_queue():
    return render_template('fulfillment-queue.html')

@main_bp.route('/order-details/<order_id>')
def order_details(order_id):
    return render_template('order-details.html', order_id=order_id)

@main_bp.route('/fulfillment-details/<fulfillment_id>')
def fulfillment_details(fulfillment_id):
    return render_template('fulfillment-details.html', fulfillment_id=fulfillment_id)

@main_bp.route('/customers')
def customers():
    return render_template('customers.html')

@main_bp.route('/admin-users')
def admin_users():
    return render_template('admin-users.html')

@main_bp.route('/manage-lots')
def manage_lots():
    return render_template('manage-lots.html')

@main_bp.route('/import-lots')
def import_lots():
    return render_template('import-lots.html')

@main_bp.route('/add-product')
def add_product_page():
    return render_template('add_edit_product.html', product=None)

@main_bp.route('/edit-product/<product_id>')
def edit_product_page(product_id):
    from app.models.product import Product
    product = Product.query.get(product_id)
    return render_template('add_edit_product.html', product=product)

@main_bp.route('/add-lot')
def add_lot():
    return render_template('add-lot.html')