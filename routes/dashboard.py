from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.expense import Expense
from models.budget import Budget
from models.category import Category
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func, extract

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')


@dashboard_bp.route('/')
@login_required
def index():
    """Main dashboard page"""
    # Get current month and year
    now = datetime.utcnow()
    current_month = now.month
    current_year = now.year
    
    # Total expenses
    total_expenses = db.session.query(func.sum(Expense.amount)).filter_by(user_id=current_user.id).scalar() or 0
    
    # Current month expenses
    month_expenses = db.session.query(func.sum(Expense.amount)).filter(
        Expense.user_id == current_user.id,
        extract('month', Expense.date) == current_month,
        extract('year', Expense.date) == current_year
    ).scalar() or 0
    
    # Get current month budget
    total_budget = db.session.query(func.sum(Budget.amount)).filter(
        Budget.user_id == current_user.id,
        Budget.month == current_month,
        Budget.year == current_year
    ).scalar() or 0
    
    remaining_budget = total_budget - month_expenses
    
    # Highest spending category this month
    highest_category = db.session.query(
        Category.name,
        func.sum(Expense.amount).label('total')
    ).join(Expense).filter(
        Expense.user_id == current_user.id,
        extract('month', Expense.date) == current_month,
        extract('year', Expense.date) == current_year
    ).group_by(Category.name).order_by(func.sum(Expense.amount).desc()).first()
    
    # Recent transactions (last 10)
    recent_expenses = Expense.query.filter_by(user_id=current_user.id).order_by(
        Expense.date.desc()
    ).limit(10).all()
    
    # Budget progress by category
    budget_progress = []
    categories = Category.query.all()
    
    for category in categories:
        category_expense = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            Expense.category_id == category.id,
            extract('month', Expense.date) == current_month,
            extract('year', Expense.date) == current_year
        ).scalar() or 0
        
        category_budget = Budget.query.filter_by(
            user_id=current_user.id,
            category_id=category.id,
            month=current_month,
            year=current_year
        ).first()
        
        budget_amount = category_budget.amount if category_budget else 0
        
        if budget_amount > 0:
            progress = (category_expense / budget_amount) * 100
        else:
            progress = 0
        
        budget_progress.append({
            'category': category.name,
            'icon': category.icon,
            'color': category.color,
            'spent': category_expense,
            'budget': budget_amount,
            'progress': min(progress, 100)
        })
    
    # Statistics cards
    stats = {
        'total_expenses': total_expenses,
        'month_expenses': month_expenses,
        'total_budget': total_budget,
        'remaining_budget': remaining_budget,
        'highest_category': highest_category[0] if highest_category else 'N/A',
        'highest_amount': highest_category[1] if highest_category else 0,
        'transaction_count': len(recent_expenses)
    }
    
    return render_template('dashboard/index.html',
                         stats=stats,
                         recent_expenses=recent_expenses,
                         budget_progress=budget_progress)
