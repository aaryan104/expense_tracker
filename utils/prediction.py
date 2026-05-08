import pandas as pd
import numpy as np
from models.expense import Expense
from models.category import Category
from database import db
from datetime import datetime, timedelta
from sqlalchemy import func, extract
from collections import defaultdict


def get_expense_data(user_id):
    """Get expense data as pandas DataFrame for analysis"""
    expenses = Expense.query.filter_by(user_id=user_id).all()
    
    if not expenses:
        return pd.DataFrame()
    
    data = []
    for expense in expenses:
        data.append({
            'date': expense.date,
            'amount': expense.amount,
            'category_id': expense.category_id,
            'category_name': expense.category.name if expense.category else 'Unknown',
            'month': expense.date.month,
            'year': expense.date.year,
            'day_of_week': expense.date.weekday()
        })
    
    return pd.DataFrame(data)


def predict_next_month_expenses(user_id):
    """Predict next month's expenses using historical data and statistical analysis"""
    df = get_expense_data(user_id)
    
    if df.empty:
        return {
            'predicted_amount': 0,
            'confidence': 0,
            'method': 'insufficient_data',
            'message': 'Add more expenses to enable predictions'
        }
    
    # Calculate monthly averages
    monthly_totals = df.groupby(['year', 'month'])['amount'].sum().reset_index()
    
    if len(monthly_totals) < 2:
        # Use last month's data if only one month available
        last_month_total = monthly_totals['amount'].iloc[-1] if len(monthly_totals) > 0 else 0
        return {
            'predicted_amount': last_month_total,
            'confidence': 50,
            'method': 'simple_average',
            'message': 'Based on last month\'s spending'
        }
    
    # Calculate moving average (last 3 months)
    recent_totals = monthly_totals.tail(3)['amount'].values
    moving_avg = np.mean(recent_totals)
    
    # Calculate trend (linear regression on last 6 months)
    if len(monthly_totals) >= 3:
        recent_data = monthly_totals.tail(6)
        x = np.arange(len(recent_data))
        y = recent_data['amount'].values
        
        # Simple linear regression
        slope = np.polyfit(x, y, 1)[0]
        
        # Apply trend
        trend_factor = 1 + (slope / np.mean(y)) if np.mean(y) > 0 else 1
        predicted = moving_avg * trend_factor
    else:
        predicted = moving_avg
        trend_factor = 1
    
    # Calculate confidence based on data variance
    if len(monthly_totals) >= 3:
        variance = np.std(recent_totals) / np.mean(recent_totals) if np.mean(recent_totals) > 0 else 0
        confidence = max(0, min(100, 100 - (variance * 100)))
    else:
        confidence = 60
    
    # Get category-wise predictions
    category_predictions = {}
    for category in Category.query.all():
        cat_expenses = df[df['category_name'] == category.name]
        if not cat_expenses.empty:
            cat_monthly = cat_expenses.groupby(['year', 'month'])['amount'].sum()
            cat_avg = cat_monthly.tail(3).mean() if len(cat_monthly) >= 3 else cat_monthly.mean()
            category_predictions[category.name] = {
                'predicted': float(cat_avg),
                'icon': category.icon,
                'color': category.color
            }
    
    return {
        'predicted_amount': float(predicted),
        'confidence': int(confidence),
        'method': 'statistical_analysis',
        'message': f'Based on {len(monthly_totals)} months of data',
        'category_breakdown': category_predictions,
        'trend': 'increasing' if trend_factor > 1.05 else 'decreasing' if trend_factor < 0.95 else 'stable'
    }


def get_spending_insights(user_id):
    """Generate spending insights and recommendations"""
    df = get_expense_data(user_id)
    
    if df.empty:
        return {
            'insights': [],
            'warnings': [],
            'recommendations': ['Start tracking your expenses to get personalized insights']
        }
    
    insights = []
    warnings = []
    recommendations = []
    
    now = datetime.utcnow()
    current_month = now.month
    current_year = now.year
    
    # Current month spending
    month_expenses = df[(df['month'] == current_month) & (df['year'] == current_year)]
    month_total = month_expenses['amount'].sum() if not month_expenses.empty else 0
    
    # Previous month spending
    prev_month = current_month - 1 if current_month > 1 else 12
    prev_year = current_year if current_month > 1 else current_year - 1
    prev_expenses = df[(df['month'] == prev_month) & (df['year'] == prev_year)]
    prev_total = prev_expenses['amount'].sum() if not prev_expenses.empty else 0
    
    # Month-over-month comparison
    if prev_total > 0:
        change = ((month_total - prev_total) / prev_total) * 100
        if change > 20:
            warnings.append(f'Your spending increased by {change:.1f}% compared to last month')
            recommendations.append('Review your recent expenses to identify areas for savings')
        elif change < -10:
            insights.append(f'Great job! Your spending decreased by {abs(change):.1f}% compared to last month')
    
    # Category analysis
    category_totals = df.groupby('category_name')['amount'].sum().sort_values(ascending=False)
    
    if not category_totals.empty:
        top_category = category_totals.index[0]
        top_amount = category_totals.iloc[0]
        top_percentage = (top_amount / df['amount'].sum()) * 100
        
        insights.append(f'Your highest spending category is {top_category} (${top_amount:.2f}, {top_percentage:.1f}% of total)')
        
        if top_percentage > 40:
            warnings.append(f'{top_category} accounts for {top_percentage:.1f}% of your spending')
            recommendations.append(f'Consider setting a budget for {top_category}')
    
    # Spending frequency
    avg_daily = df.groupby('date')['amount'].sum().mean()
    if avg_daily > 50:
        recommendations.append('Your daily spending average is high. Consider tracking daily expenses more carefully')
    
    # Weekend vs weekday spending
    df['is_weekend'] = df['day_of_week'] >= 5
    weekend_avg = df[df['is_weekend']]['amount'].mean() if not df[df['is_weekend']].empty else 0
    weekday_avg = df[~df['is_weekend']]['amount'].mean() if not df[~df['is_weekend']].empty else 0
    
    if weekend_avg > weekday_avg * 1.5:
        insights.append(f'You spend {((weekend_avg / weekday_avg - 1) * 100):.1f}% more on weekends')
        recommendations.append('Plan your weekend activities in advance to control weekend spending')
    
    return {
        'insights': insights,
        'warnings': warnings,
        'recommendations': recommendations
    }


def analyze_spending_patterns(user_id):
    """Analyze spending patterns over time"""
    df = get_expense_data(user_id)
    
    if df.empty:
        return {}
    
    patterns = {
        'monthly_trend': [],
        'category_distribution': {},
        'spending_frequency': {}
    }
    
    # Monthly trend
    monthly_data = df.groupby(['year', 'month'])['amount'].sum().reset_index()
    for _, row in monthly_data.iterrows():
        patterns['monthly_trend'].append({
            'year': int(row['year']),
            'month': int(row['month']),
            'amount': float(row['amount'])
        })
    
    # Category distribution
    category_totals = df.groupby('category_name')['amount'].sum()
    for category, total in category_totals.items():
        patterns['category_distribution'][category] = float(total)
    
    # Spending frequency by day of week
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_totals = df.groupby('day_of_week')['amount'].sum()
    for day, total in day_totals.items():
        patterns['spending_frequency'][day_names[day]] = float(total)
    
    return patterns
