from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_migrate import Migrate
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = 'your-secret-key-here'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///E:/Webroot2/mediregain/admin_backend/data/mediplast_final.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
        'pool_pre_ping': True,
        'pool_recycle': 300,
    }
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app)
    
    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.products import products_bp
    from app.routes.categories import categories_bp
    from app.routes.orders import orders_bp
    from app.routes.customers import customers_bp
    from app.routes.admin_users import admin_users_bp
    from app.routes.lots import lots_bp
    from app.routes.dashboard import dashboard_bp
    
    # Main routes (HTML pages)
    app.register_blueprint(main_bp)
    
    # API routes
    app.register_blueprint(products_bp, url_prefix='/api/products')
    app.register_blueprint(categories_bp, url_prefix='/api/categories')
    app.register_blueprint(orders_bp, url_prefix='/api/orders')
    app.register_blueprint(customers_bp, url_prefix='/api/customers')
    app.register_blueprint(admin_users_bp, url_prefix='/api/admin-users')
    app.register_blueprint(lots_bp, url_prefix='/api/lots')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
    
    return app
