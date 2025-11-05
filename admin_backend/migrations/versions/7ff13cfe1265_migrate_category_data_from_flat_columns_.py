"""Migrate category data from flat columns to hierarchical structure

Revision ID: 7ff13cfe1265
Revises: d3389fbe1a7e
Create Date: 2025-09-21 19:59:20.245506

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
from app.models.category import Category
from app.models.product import Product


# revision identifiers, used by Alembic.
revision = '7ff13cfe1265'
down_revision = 'd3389fbe1a7e'
branch_labels = None
depends_on = None


def upgrade():
    # Get database connection
    bind = op.get_bind()
    Session = sessionmaker(bind=bind)
    session = Session()
    
    try:
        # Get all products with category data
        products = session.query(Product).filter(
            sa.or_(
                Product.category_1.isnot(None),
                Product.category_2.isnot(None),
                Product.category_3.isnot(None)
            )
        ).all()
        
        print(f"Found {len(products)} products with category data")
        
        # Cache for categories to avoid duplicate lookups
        category_cache = {}
        
        def get_or_create_category_path(path_list):
            """Get or create a category path from a list of category names."""
            if not path_list or not any(path_list):
                return None
                
            # Filter out empty/None values
            clean_path = [name.strip() for name in path_list if name and name.strip()]
            if not clean_path:
                return None
            
            # Create cache key
            cache_key = ' / '.join(clean_path)
            if cache_key in category_cache:
                return category_cache[cache_key]
            
            current_category = None
            
            for i, category_name in enumerate(clean_path):
                if current_category is None:
                    # Root level category
                    current_category = session.query(Category).filter_by(
                        name=category_name, 
                        parent_id=None
                    ).first()
                    
                    if not current_category:
                        current_category = Category(
                            name=category_name,
                            parent=None,
                            level=0
                        )
                        session.add(current_category)
                        session.flush()  # Get the ID
                else:
                    # Child category
                    child_category = session.query(Category).filter_by(
                        name=category_name,
                        parent_id=current_category.id
                    ).first()
                    
                    if not child_category:
                        child_category = Category(
                            name=category_name,
                            parent=current_category,
                            level=i
                        )
                        session.add(child_category)
                        session.flush()  # Get the ID
                    
                    current_category = child_category
            
            # Cache the result
            category_cache[cache_key] = current_category
            return current_category
        
        # Process each product
        for i, product in enumerate(products):
            if i % 100 == 0:
                print(f"Processing product {i+1}/{len(products)}")
            
            # Build category path from the three columns
            category_path = [product.category_1, product.category_2, product.category_3]
            
            # Get or create the category
            category = get_or_create_category_path(category_path)
            
            if category:
                # Link product to category
                product.category_id = category.id
                session.add(product)
        
        # Commit all changes
        session.commit()
        print(f"Successfully migrated {len(products)} products")
        
    except Exception as e:
        session.rollback()
        print(f"Error during migration: {e}")
        raise
    finally:
        session.close()


def downgrade():
    # Get database connection
    bind = op.get_bind()
    Session = sessionmaker(bind=bind)
    session = Session()
    
    try:
        # Clear category_id from all products
        session.query(Product).update({Product.category_id: None})
        session.commit()
        print("Cleared category_id from all products")
        
    except Exception as e:
        session.rollback()
        print(f"Error during downgrade: {e}")
        raise
    finally:
        session.close()
