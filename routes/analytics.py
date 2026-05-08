from flask import Blueprint, render_template, jsonify
from flask_login import login_required, current_user
from models.expense import Expense
from models.category import Category
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func, extract
import pandas as pd
import numpy as np

analytics_bp = Blueprint('analytics', __name__, url_prefix='/analytics')


@analytics_bp.route('/')
@login_required
def index():
    """Analytics page with charts"""
    return render_template('analytics/index.html')


@analytics_bp.route('/api/category-spending')
@login_required
def category_spending():
    """API endpoint for category spending pie chart data"""
    now = datetime.utcnow()
    current_month = now.month
    current_year = now.year
    
    # Get spending by category for current month
    data = db.session.query(
        Category.name,
        Category.color,
        func.sum(Expense.amount).label('total')
    ).join(Expense).filter(
        Expense.user_id == current_user.id,
        extract('month', Expense.date) == current_month,
        extract('year', Expense.date) == current_year
    ).group_by(Category.name, Category.color).all()
    
    labels = [item[0] for item in data]
    values = [float(item[2]) for item in data]
    colors = [item[1] for item in data]
    
    return jsonify({
        'labels': labels,
        'data': values,
        'colors': colors
    })


@analytics_bp.route('/api/monthly-expenses')
@login_required
def monthly_expenses():
    """API endpoint for monthly expenses bar chart data"""
    # Get last 6 months of data
    data = []
    now = datetime.utcnow()
    
    for i in range(6):
        month = (now.month - i - 1) % 12 + 1
        year = now.year if now.month - i > 0 else now.year - 1
        
        month_name = datetime(year, month, 1).strftime('%b')
        
        total = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            extract('month', Expense.date) == month,
            extract('year', Expense.date) == year
        ).scalar() or 0
        
        data.append({
            'month': month_name,
            'amount': float(total)
        })
    
    # Reverse to show oldest to newest
    data = data[::-1]
    
    return jsonify({
        'labels': [item['month'] for item in data],
        'data': [item['amount'] for item in data]
    })


@analytics_bp.route('/api/spending-trends')
@login_required
def spending_trends():
    """API endpoint for spending trends line chart data"""
    # Get daily spending for last 30 days
    data = []
    now = datetime.utcnow()
    
    for i in range(30):
        date = now - timedelta(days=29-i)
        
        total = db.session.query(func.sum(Expense.amount)).filter(
            Expense.user_id == current_user.id,
            func.date(Expense.date) == date.date()
        ).scalar() or 0
        
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'amount': float(total)
        })
    
    return jsonify({
        'labels': [item['date'] for item in data],
        'data': [item['amount'] for item in data]
    })


@analytics_bp.route('/prediction')
@login_required
def prediction():
    """Budget prediction page"""
    from utils.prediction import predict_next_month_expenses, get_spending_insights
    
    # Get prediction data
    prediction_data = predict_next_month_expenses(current_user.id)
    insights = get_spending_insights(current_user.id)
    
    return render_template('analytics/prediction.html',
                         prediction=prediction_data,
                         insights=insights)
