from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.user import User
from database import db
from datetime import datetime

profile_bp = Blueprint('profile', __name__, url_prefix='/profile')


@profile_bp.route('/')
@login_required
def index():
    """User profile page"""
    # Get user statistics
    from models.expense import Expense
    from sqlalchemy import func
    
    total_expenses = db.session.query(func.sum(Expense.amount)).filter_by(user_id=current_user.id).scalar() or 0
    expense_count = Expense.query.filter_by(user_id=current_user.id).count()
    
    return render_template('profile/index.html',
                         total_expenses=total_expenses,
                         expense_count=expense_count)


@profile_bp.route('/edit', methods=['GET', 'POST'])
@login_required
def edit():
    """Edit user profile"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        full_name = request.form.get('full_name', '').strip()
        
        if not username:
            flash('Username is required', 'error')
            return redirect(url_for('profile.edit'))
        
        # Check if username is taken by another user
        existing_user = User.query.filter(
            User.username == username,
            User.id != current_user.id
        ).first()
        
        if existing_user:
            flash('Username already taken', 'error')
            return redirect(url_for('profile.edit'))
        
        try:
            current_user.username = username
            current_user.full_name = full_name
            current_user.updated_at = datetime.utcnow()
            db.session.commit()
            
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('profile.index'))
        except Exception as e:
            db.session.rollback()
            flash('Failed to update profile. Please try again.', 'error')
    
    return render_template('profile/edit.html')
