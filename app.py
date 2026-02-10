"""
Finance Management System - Main Application
Complete implementation of all 8 phases - FIXED VERSION
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import hashlib
from datetime import datetime, timedelta
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['DATABASE'] = 'database/finance.db'

# ============================================================================
# PHASE 2: DATABASE SETUP & DESIGN
# ============================================================================

def get_db_connection():
    """Create database connection"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables and default categories"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Categories table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('Income', 'Expense'))
        )
    ''')
    
    # Create Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            transaction_type TEXT NOT NULL CHECK(transaction_type IN ('Income', 'Expense')),
            description TEXT,
            transaction_date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        )
    ''')
    
    # Insert default categories if not exists
    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
        default_categories = [
            ('Salary', 'Income'),
            ('Freelance', 'Income'),
            ('Business', 'Income'),
            ('Investment', 'Income'),
            ('Other Income', 'Income'),
            ('Food', 'Expense'),
            ('Transport', 'Expense'),
            ('Bills', 'Expense'),
            ('Shopping', 'Expense'),
            ('Entertainment', 'Expense'),
            ('Healthcare', 'Expense'),
            ('Education', 'Expense'),
            ('Rent', 'Expense'),
            ('Other Expense', 'Expense')
        ]
        cursor.executemany(
            'INSERT INTO categories (category_name, type) VALUES (?, ?)',
            default_categories
        )
    
    # Create indexes for better performance
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_user_transactions 
        ON transactions(user_id, transaction_date DESC)
    ''')
    
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_transaction_type 
        ON transactions(user_id, transaction_type)
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# ============================================================================
# PHASE 3: USER AUTHENTICATION SYSTEM
# ============================================================================

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page - redirect to dashboard or login"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required!', 'error')
            return redirect(url_for('register'))
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('register'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'error')
            return redirect(url_for('register'))
        
        # Hash password
        hashed_password = hash_password(password)
        
        # Insert user
        conn = get_db_connection()
        try:
            conn.execute(
                'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                (username, email, hashed_password)
            )
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists!', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Please enter both username and password!', 'error')
            return redirect(url_for('login'))
        
        hashed_password = hash_password(password)
        
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE username = ? AND password = ?',
            (username, hashed_password)
        ).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            flash(f'Welcome back, {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('login'))

# ============================================================================
# PHASE 4: ADD INCOME/EXPENSE FUNCTIONALITY
# ============================================================================

@app.route('/add_transaction', methods=['GET', 'POST'])
@login_required
def add_transaction():
    """Add new transaction"""
    if request.method == 'POST':
        transaction_type = request.form.get('transaction_type')
        category_id = request.form.get('category_id')
        amount = request.form.get('amount')
        transaction_date = request.form.get('transaction_date')
        description = request.form.get('description', '').strip()
        
        # Validation
        if not all([transaction_type, category_id, amount, transaction_date]):
            flash('Please fill all required fields!', 'error')
            return redirect(url_for('add_transaction'))
        
        try:
            amount = float(amount)
            if amount <= 0:
                flash('Amount must be greater than 0!', 'error')
                return redirect(url_for('add_transaction'))
        except ValueError:
            flash('Invalid amount!', 'error')
            return redirect(url_for('add_transaction'))
        
        # Check if date is not in future
        if datetime.strptime(transaction_date, '%Y-%m-%d').date() > datetime.now().date():
            flash('Transaction date cannot be in the future!', 'error')
            return redirect(url_for('add_transaction'))
        
        # Insert transaction
        conn = get_db_connection()
        conn.execute(
            '''INSERT INTO transactions 
            (user_id, category_id, amount, transaction_type, description, transaction_date)
            VALUES (?, ?, ?, ?, ?, ?)''',
            (session['user_id'], category_id, amount, transaction_type, description, transaction_date)
        )
        conn.commit()
        conn.close()
        
        flash('Transaction added successfully!', 'success')
        return redirect(url_for('transactions'))
    
    # Get categories for the form
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories ORDER BY type, category_name').fetchall()
    conn.close()
    
    # Convert to list of dicts for template
    categories_list = [dict(cat) for cat in categories]
    
    return render_template('add_transaction.html', categories=categories_list)

@app.route('/get_categories/<transaction_type>')
@login_required
def get_categories(transaction_type):
    """Get categories by type (AJAX endpoint) - FIXED"""
    conn = get_db_connection()
    categories = conn.execute(
        'SELECT * FROM categories WHERE type = ? ORDER BY category_name',
        (transaction_type,)
    ).fetchall()
    conn.close()
    
    # Convert Row objects to dictionaries for JSON serialization
    categories_list = []
    for cat in categories:
        categories_list.append({
            'category_id': cat['category_id'],
            'category_name': cat['category_name'],
            'type': cat['type']
        })
    
    return jsonify(categories_list)

# ============================================================================
# PHASE 5: VIEW AND MANAGE TRANSACTIONS
# ============================================================================

@app.route('/transactions')
@login_required
def transactions():
    """View all transactions with filters"""
    # Get filter parameters
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    transaction_type = request.args.get('transaction_type', '')
    category_id = request.args.get('category_id', '')
    
    # Build query
    query = '''
        SELECT t.*, c.category_name, c.type
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id = ?
    '''
    params = [session['user_id']]
    
    if start_date:
        query += ' AND t.transaction_date >= ?'
        params.append(start_date)
    
    if end_date:
        query += ' AND t.transaction_date <= ?'
        params.append(end_date)
    
    if transaction_type:
        query += ' AND t.transaction_type = ?'
        params.append(transaction_type)
    
    if category_id:
        query += ' AND t.category_id = ?'
        params.append(category_id)
    
    query += ' ORDER BY t.transaction_date DESC, t.created_at DESC'
    
    conn = get_db_connection()
    transaction_list = conn.execute(query, params).fetchall()
    categories = conn.execute('SELECT * FROM categories ORDER BY type, category_name').fetchall()
    conn.close()
    
    return render_template('transactions.html', 
                         transactions=transaction_list,
                         categories=categories,
                         filters={
                             'start_date': start_date,
                             'end_date': end_date,
                             'transaction_type': transaction_type,
                             'category_id': category_id
                         })

@app.route('/edit_transaction/<int:transaction_id>', methods=['GET', 'POST'])
@login_required
def edit_transaction(transaction_id):
    """Edit existing transaction"""
    conn = get_db_connection()
    
    # Verify transaction belongs to user
    transaction = conn.execute(
        'SELECT * FROM transactions WHERE transaction_id = ? AND user_id = ?',
        (transaction_id, session['user_id'])
    ).fetchone()
    
    if not transaction:
        flash('Transaction not found!', 'error')
        conn.close()
        return redirect(url_for('transactions'))
    
    if request.method == 'POST':
        category_id = request.form.get('category_id')
        amount = request.form.get('amount')
        transaction_date = request.form.get('transaction_date')
        description = request.form.get('description', '').strip()
        
        # Validation
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            flash('Invalid amount!', 'error')
            conn.close()
            return redirect(url_for('edit_transaction', transaction_id=transaction_id))
        
        # Update transaction
        conn.execute(
            '''UPDATE transactions 
            SET category_id = ?, amount = ?, description = ?, transaction_date = ?
            WHERE transaction_id = ? AND user_id = ?''',
            (category_id, amount, description, transaction_date, transaction_id, session['user_id'])
        )
        conn.commit()
        conn.close()
        
        flash('Transaction updated successfully!', 'success')
        return redirect(url_for('transactions'))
    
    categories = conn.execute(
        'SELECT * FROM categories WHERE type = ? ORDER BY category_name',
        (transaction['transaction_type'],)
    ).fetchall()
    conn.close()
    
    return render_template('edit_transaction.html', transaction=transaction, categories=categories)

@app.route('/delete_transaction/<int:transaction_id>', methods=['POST'])
@login_required
def delete_transaction(transaction_id):
    """Delete transaction"""
    conn = get_db_connection()
    
    # Verify and delete
    result = conn.execute(
        'DELETE FROM transactions WHERE transaction_id = ? AND user_id = ?',
        (transaction_id, session['user_id'])
    )
    
    if result.rowcount > 0:
        conn.commit()
        flash('Transaction deleted successfully!', 'success')
    else:
        flash('Transaction not found!', 'error')
    
    conn.close()
    return redirect(url_for('transactions'))

# ============================================================================
# PHASE 6: REPORTS AND ANALYTICS
# ============================================================================

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard with summary and recent transactions"""
    conn = get_db_connection()
    user_id = session['user_id']
    
    # Get financial summary
    summary = conn.execute(
        '''SELECT 
            COALESCE(SUM(CASE WHEN transaction_type = 'Income' THEN amount ELSE 0 END), 0) as total_income,
            COALESCE(SUM(CASE WHEN transaction_type = 'Expense' THEN amount ELSE 0 END), 0) as total_expense
        FROM transactions WHERE user_id = ?''',
        (user_id,)
    ).fetchone()
    
    total_income = summary['total_income']
    total_expense = summary['total_expense']
    balance = total_income - total_expense
    
    # Get recent transactions (last 10)
    recent_transactions = conn.execute(
        '''SELECT t.*, c.category_name
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id = ?
        ORDER BY t.transaction_date DESC, t.created_at DESC
        LIMIT 10''',
        (user_id,)
    ).fetchall()
    
    # Get monthly summary (last 6 months)
    monthly_data = conn.execute(
        '''SELECT 
            strftime('%Y-%m', transaction_date) as month,
            transaction_type,
            SUM(amount) as total
        FROM transactions
        WHERE user_id = ?
        AND transaction_date >= date('now', '-6 months')
        GROUP BY month, transaction_type
        ORDER BY month DESC''',
        (user_id,)
    ).fetchall()
    
    conn.close()
    
    return render_template('dashboard.html',
                         total_income=total_income,
                         total_expense=total_expense,
                         balance=balance,
                         recent_transactions=recent_transactions,
                         monthly_data=monthly_data)

@app.route('/reports')
@login_required
def reports():
    """Reports page - with days calculation"""
    end_date = request.args.get('end_date', datetime.now().strftime('%Y-%m-%d'))
    start_date = request.args.get('start_date', (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    
    # Calculate days between dates
    from datetime import datetime as dt
    start_dt = dt.strptime(start_date, '%Y-%m-%d')
    end_dt = dt.strptime(end_date, '%Y-%m-%d')
    days_count = (end_dt - start_dt).days
    
    conn = get_db_connection()
    user_id = session['user_id']
    
    # Summary for date range
    summary = conn.execute(
        '''SELECT 
            COALESCE(SUM(CASE WHEN transaction_type = 'Income' THEN amount ELSE 0 END), 0) as total_income,
            COALESCE(SUM(CASE WHEN transaction_type = 'Expense' THEN amount ELSE 0 END), 0) as total_expense,
            COUNT(CASE WHEN transaction_type = 'Income' THEN 1 END) as income_count,
            COUNT(CASE WHEN transaction_type = 'Expense' THEN 1 END) as expense_count
        FROM transactions 
        WHERE user_id = ? AND transaction_date BETWEEN ? AND ?''',
        (user_id, start_date, end_date)
    ).fetchone()
    
    # Category breakdown
    category_breakdown = conn.execute(
        '''SELECT 
            c.category_name,
            t.transaction_type,
            SUM(t.amount) as total,
            COUNT(*) as count
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id = ? AND t.transaction_date BETWEEN ? AND ?
        GROUP BY c.category_name, t.transaction_type
        ORDER BY total DESC''',
        (user_id, start_date, end_date)
    ).fetchall()
    
    # Top expenses
    top_expenses = conn.execute(
        '''SELECT 
            c.category_name,
            SUM(t.amount) as total
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id = ? AND t.transaction_type = 'Expense'
        AND t.transaction_date BETWEEN ? AND ?
        GROUP BY c.category_name
        ORDER BY total DESC
        LIMIT 5''',
        (user_id, start_date, end_date)
    ).fetchall()
    
    # Daily spending trend
    daily_trend = conn.execute(
        '''SELECT 
            transaction_date,
            SUM(CASE WHEN transaction_type = 'Income' THEN amount ELSE 0 END) as income,
            SUM(CASE WHEN transaction_type = 'Expense' THEN amount ELSE 0 END) as expense
        FROM transactions
        WHERE user_id = ? AND transaction_date BETWEEN ? AND ?
        GROUP BY transaction_date
        ORDER BY transaction_date''',
        (user_id, start_date, end_date)
    ).fetchall()
    
    conn.close()
    
   # ... rest of your code ...
    
    return render_template('reports.html',
                         summary=summary,
                         category_breakdown=category_breakdown,
                         top_expenses=top_expenses,
                         daily_trend=daily_trend,
                         start_date=start_date,
                         end_date=end_date,
                         days_count=days_count)  # Add this

# ============================================================================
# MAIN APPLICATION ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    # Create database directory if not exists
    os.makedirs('database', exist_ok=True)
    
    # Initialize database
    init_db()
    
    # Run application
    print("=" * 60)
    print("Finance Management System")
    print("=" * 60)
    print("Starting application on http://127.0.0.1:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)