from flask import Blueprint, jsonify

admin_users_bp = Blueprint('admin_users', __name__)

@admin_users_bp.route('/', methods=['GET'])
def get_admin_users():
    """Get all admin users - placeholder for future implementation"""
    return jsonify({
        'users': [],
        'message': 'Admin users module - to be implemented with database'
    })
