from app import db
from sqlalchemy import event
from sqlalchemy.orm import validates

class Category(db.Model):
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    full_path = db.Column(db.String(1024), unique=True, nullable=False, index=True)
    level = db.Column(db.Integer, nullable=False, default=0)
    
    # Self-referencing relationship
    parent = db.relationship('Category', remote_side=[id], backref='children')
    
    # Products relationship
    products = db.relationship('Product', backref='category', lazy='dynamic')
    
    def __init__(self, name, parent=None, full_path=None, level=0):
        self.name = name
        self.parent = parent
        self.level = level
        if full_path:
            self.full_path = full_path
        elif parent:
            self.full_path = f"{parent.full_path} / {name}"
            self.level = parent.level + 1
        else:
            self.full_path = name
            self.level = 0
    
    def __repr__(self):
        return f'<Category {self.full_path}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'parent_id': self.parent_id,
            'full_path': self.full_path,
            'level': self.level
        }
    
    @validates('name')
    def validate_name(self, key, name):
        if not name or not name.strip():
            raise ValueError("Category name cannot be empty")
        return name.strip()
    
    @classmethod
    def get_or_create_path(cls, path_list):
        """
        Get or create a category path from a list of category names.
        Returns the final (most specific) category in the path.
        """
        if not path_list or not any(path_list):
            return None
            
        # Filter out empty/None values
        clean_path = [name.strip() for name in path_list if name and name.strip()]
        if not clean_path:
            return None
            
        current_category = None
        
        for i, category_name in enumerate(clean_path):
            if current_category is None:
                # Root level category
                current_category = cls.query.filter_by(
                    name=category_name, 
                    parent_id=None
                ).first()
                
                if not current_category:
                    current_category = cls(
                        name=category_name,
                        parent=None,
                        level=0
                    )
                    db.session.add(current_category)
                    db.session.flush()  # Get the ID
            else:
                # Child category
                child_category = cls.query.filter_by(
                    name=category_name,
                    parent_id=current_category.id
                ).first()
                
                if not child_category:
                    child_category = cls(
                        name=category_name,
                        parent=current_category,
                        level=i
                    )
                    db.session.add(child_category)
                    db.session.flush()  # Get the ID
                
                current_category = child_category
        
        return current_category
    
    @classmethod
    def get_all_ordered(cls):
        """Get all categories ordered by full_path for API consumption"""
        return cls.query.order_by(cls.full_path).all()
    
    @classmethod
    def get_flat_list(cls):
        """Get categories as a flat list with id and full_path for dropdowns"""
        categories = cls.get_all_ordered()
        return [{'id': cat.id, 'full_path': cat.full_path} for cat in categories]

# Event listener to update full_path when parent changes
@event.listens_for(Category, 'before_insert')
@event.listens_for(Category, 'before_update')
def update_full_path(mapper, connection, target):
    if target.parent:
        target.full_path = f"{target.parent.full_path} / {target.name}"
        target.level = target.parent.level + 1
    else:
        target.full_path = target.name
        target.level = 0
