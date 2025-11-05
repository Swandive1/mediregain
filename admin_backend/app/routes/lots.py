from flask import Blueprint, jsonify

lots_bp = Blueprint('lots', __name__)

@lots_bp.route('/', methods=['GET'])
def get_lots():
    """Get all lots - placeholder for future implementation"""
    return jsonify({
        'lots': [],
        'message': 'Lots module - to be implemented with database'
    })

@lots_bp.route('/import', methods=['POST'])
def import_lots():
    """Import lots from file - placeholder for future implementation"""
    return jsonify({
        'message': 'Import lots - to be implemented with file processing'
    })
