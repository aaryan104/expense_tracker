from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models.expense import Expense
from models.category import Category
from database import db
from datetime import datetime
import csv
from io import StringIO
from flask import make_response

expenses_bp = Blueprint('expenses', __name__, url_prefix='/expenses')


@expenses_bp.route('/')
@login_required
def list_expenses():
    """List all expenses for the current user"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    # Get filter parameters
    category_id = request.args.get('category', type=int)
    search = request.args.get('search', '')
    date_from = request.args.get('date_from')
    date_to = request.args.get('date_to')
    
    # Build query
    query = Expense.query.filter_by(user_id=current_user.id)
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    if search:
        query = query.filter(Expense.description.ilike(f'%{search}%'))
    
    if date_from:
        try:
            date_from = datetime.strptime(date_from, '%Y-%m-%d')
            query = query.filter(Expense.date >= date_from)
        except ValueError:
            pass
    
    if date_to:
        try:
            date_to = datetime.strptime(date_to, '%Y-%m-%d')
            query = query.filter(Expense.date <= date_to)
        except ValueError:
            pass
    
    # Order by date descending
    query = query.order_by(Expense.date.desc())
    
    # Paginate
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    expenses = pagination.items
    
    categories = Category.query.all()
    
    return render_template('expenses/list.html', 
                         expenses=expenses, 
                         pagination=pagination,
                         categories=categories,
                         current_category=category_id,
                         search=search,
                         date_from=date_from,
                         date_to=date_to)


@expenses_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_expense():
    """Add a new expense"""
    if request.method == 'POST':
        category_id = request.form.get('category', type=int)
        amount = request.form.get('amount', type=float)
        description = request.form.get('description', '').strip()
        notes = request.form.get('notes', '').strip()
        date_str = request.form.get('date')
        
        # Validation
        if not category_id or not amount:
            flash('Category and amount are required', 'error')
            return redirect(url_for('expenses.add_expense'))
        
        if amount <= 0:
            flash('Amount must be greater than 0', 'error')
            return redirect(url_for('expenses.add_expense'))
        
        # Parse date
        try:
            if date_str:
                date = datetime.strptime(date_str, '%Y-%m-%d')
            else:
                date = datetime.utcnow()
        except ValueError:
            date = datetime.utcnow()
        
        # Create expense
        try:
            expense = Expense(
                user_id=current_user.id,
                category_id=category_id,
                amount=amount,
                description=description,
                notes=notes,
                date=date
            )
            db.session.add(expense)
            db.session.commit()
            
            flash('Expense added successfully!', 'success')
            return redirect(url_for('expenses.list_expenses'))
        except Exception as e:
            db.session.rollback()
            flash('Failed to add expense. Please try again.', 'error')
            return redirect(url_for('expenses.add_expense'))
    
    categories = Category.query.all()
    return render_template('expenses/add.html', categories=categories)


@expenses_bp.route('/edit/<int:expense_id>', methods=['GET', 'POST'])
@login_required
def edit_expense(expense_id):
    """Edit an existing expense"""
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        category_id = request.form.get('category', type=int)
        amount = request.form.get('amount', type=float)
        description = request.form.get('description', '').strip()
        notes = request.form.get('notes', '').strip()
        date_str = request.form.get('date')
        
        # Validation
        if not category_id or not amount:
            flash('Category and amount are required', 'error')
            return redirect(url_for('expenses.edit_expense', expense_id=expense_id))
        
        if amount <= 0:
            flash('Amount must be greater than 0', 'error')
            return redirect(url_for('expenses.edit_expense', expense_id=expense_id))
        
        # Parse date
        try:
            if date_str:
                date = datetime.strptime(date_str, '%Y-%m-%d')
            else:
                date = expense.date
        except ValueError:
            date = expense.date
        
        # Update expense
        try:
            expense.category_id = category_id
            expense.amount = amount
            expense.description = description
            expense.notes = notes
            expense.date = date
            expense.updated_at = datetime.utcnow()
            
            db.session.commit()
            
            flash('Expense updated successfully!', 'success')
            return redirect(url_for('expenses.list_expenses'))
        except Exception as e:
            db.session.rollback()
            flash('Failed to update expense. Please try again.', 'error')
            return redirect(url_for('expenses.edit_expense', expense_id=expense_id))
    
    categories = Category.query.all()
    return render_template('expenses/edit.html', expense=expense, categories=categories)


@expenses_bp.route('/delete/<int:expense_id>', methods=['POST'])
@login_required
def delete_expense(expense_id):
    """Delete an expense"""
    expense = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first_or_404()
    
    try:
        db.session.delete(expense)
        db.session.commit()
        flash('Expense deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Failed to delete expense. Please try again.', 'error')
    
    return redirect(url_for('expenses.list_expenses'))


@expenses_bp.route('/export/csv')
@login_required
def export_csv():
    """Export expenses to CSV"""
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).all()
    
    # Create CSV data
    output = StringIO()
    writer = csv.writer(output)
    
    # Write header
    writer.writerow(['Date', 'Category', 'Amount', 'Description', 'Notes'])
    
    # Write data
    for expense in expenses:
        writer.writerow([
            expense.date.strftime('%Y-%m-%d') if expense.date else '',
            expense.category.name if expense.category else '',
            expense.amount,
            expense.description,
            expense.notes
        ])
    
    # Create response
    output.seek(0)
    response = make_response(output.getvalue())
    response.headers['Content-Disposition'] = 'attachment; filename=expenses.csv'
    response.headers['Content-type'] = 'text/csv'
    
    return response
