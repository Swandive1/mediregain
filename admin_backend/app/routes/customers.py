from flask import Blueprint, jsonify

customers_bp = Blueprint('customers', __name__)

@customers_bp.route('/', methods=['GET'])
def get_customers():
    """Get all customers - placeholder for future implementation"""
    return jsonify({
        'customers': [],
        'message': 'Customers module - to be implemented with database'
    })
