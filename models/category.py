from database import db


class Category(db.Model):
    """Category model for expense categorization"""
    __tablename__ = 'categories'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(200))
    icon = db.Column(db.String(50))  # Icon name for UI
    color = db.Column(db.String(20))  # Color code for UI
    
    def to_dict(self):
        """Convert category object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'icon': self.icon,
            'color': self.color
        }
    
    def __repr__(self):
        return f'<Category {self.name}>'
