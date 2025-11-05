from app import db

class Product(db.Model):
    __tablename__ = 'products'
    
    article_no = db.Column(db.String(50), primary_key=True)
    lang = db.Column(db.String(10), nullable=False)
    product_name = db.Column(db.String(255), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    category_1 = db.Column(db.String(255))
    category_2 = db.Column(db.String(255))
    category_3 = db.Column(db.String(255))
    description = db.Column(db.Text)
    additional_text = db.Column(db.Text)
    unit = db.Column(db.String(50))
    package_size = db.Column(db.Integer)
    image_url = db.Column(db.String(500))
    documents_json = db.Column(db.Text)
    page_url = db.Column(db.String(500))
    tags = db.Column(db.Text)  # Comma-separated tags
    scraped_at = db.Column(db.String(50))  # Changed from DateTime to String to handle invalid dates
    barcode = db.Column(db.String(100))  # Product barcode
    status = db.Column(db.String(20), default='published')  # Product status: published/unpublished
    featured = db.Column(db.Boolean, default=False)  # Featured product flag
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())  # When product was created
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())  # When product was last updated
    
    # Note: Category relationship is defined in Category model
    
    def to_dict(self):
        return {
            'article_no': self.article_no,
            'lang': self.lang,
            'product_name': self.product_name,
            'category_id': self.category_id,
            'category_1': self.category_1,
            'category_2': self.category_2,
            'category_3': self.category_3,
            'description': self.description,
            'additional_text': self.additional_text,
            'unit': self.unit,
            'package_size': self.package_size,
            'image_url': self.image_url,
            'documents_json': self.documents_json,
            'page_url': self.page_url,
            'tags': self.tags,
            'scraped_at': self.scraped_at.isoformat() if self.scraped_at and hasattr(self.scraped_at, 'isoformat') else str(self.scraped_at) if self.scraped_at else None,
            'barcode': self.barcode,
            'status': self.status,
            'featured': self.featured,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'category_path': self.get_category_path()
        }
    
    def get_category_path(self):
        """Get category path from the new hierarchical system or fallback to old system"""
        if self.category and hasattr(self.category, 'full_path'):
            return self.category.full_path
        
        # Fallback to old system
        categories = [cat for cat in [self.category_1, self.category_2, self.category_3] if cat]
        return ' / '.join(categories) if categories else 'Uncategorized'
    
    @staticmethod
    def get_unique_categories():
        """Get all unique category combinations"""
        products = Product.query.filter(Product.category_1.isnot(None)).all()
        categories = set()
        for product in products:
            if product.category_1:
                categories.add(product.category_1)
        return sorted(list(categories))
    
    @staticmethod
    def get_subcategories(parent_category):
        """Get subcategories for a given parent category"""
        products = Product.query.filter(
            Product.category_1 == parent_category,
            Product.category_2.isnot(None)
        ).all()
        subcategories = set()
        for product in products:
            if product.category_2:
                subcategories.add(product.category_2)
        return sorted(list(subcategories))
