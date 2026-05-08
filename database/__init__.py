from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):
    """Initialize the database with the Flask app"""
    db.init_app(app)
    
    with app.app_context():
        # Import models here to ensure they're registered
        from models.user import User
        from models.expense import Expense
        from models.budget import Budget
        from models.category import Category
        
        db.create_all()
        
        # Create default categories if they don't exist
        if not Category.query.first():
            default_categories = [
                {'name': 'Food', 'description': 'Food and dining expenses', 'icon': '🍔', 'color': '#FF6384'},
                {'name': 'Travel', 'description': 'Transportation and travel expenses', 'icon': '✈️', 'color': '#36A2EB'},
                {'name': 'Shopping', 'description': 'Shopping and retail expenses', 'icon': '🛍️', 'color': '#FFCE56'},
                {'name': 'Bills', 'description': 'Utility bills and payments', 'icon': '💡', 'color': '#4BC0C0'},
                {'name': 'Entertainment', 'description': 'Entertainment and leisure', 'icon': '🎬', 'color': '#9966FF'},
                {'name': 'Health', 'description': 'Health and medical expenses', 'icon': '🏥', 'color': '#FF9F40'},
                {'name': 'Others', 'description': 'Other miscellaneous expenses', 'icon': '📦', 'color': '#C9CBCF'}
            ]
            
            for cat_data in default_categories:
                category = Category(**cat_data)
                db.session.add(category)
            
            db.session.commit()
            print("Default categories created successfully!")
