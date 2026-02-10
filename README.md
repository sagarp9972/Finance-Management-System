# Finance Management System

A comprehensive web-based personal finance management application built with Python Flask.

## 📋 Project Overview

The Finance Management System helps users track their income and expenses, categorize transactions, and analyze spending patterns through detailed reports and visualizations.

## ✨ Features

### Phase 1-3: Core Functionality
- ✅ **User Authentication**
  - Secure registration and login
  - Password hashing (SHA-256)
  - Session management
  - User-specific data isolation

### Phase 4-5: Transaction Management
- ✅ **Add Transactions**
  - Income and expense tracking
  - Category-based organization
  - Date and amount validation
  - Optional descriptions

- ✅ **Manage Transactions**
  - View all transactions
  - Edit existing transactions
  - Delete transactions
  - Advanced filtering (date range, type, category)

### Phase 6: Analytics & Reports
- ✅ **Financial Dashboard**
  - Total income, expenses, and balance
  - Recent transactions overview
  - Monthly summaries

- ✅ **Detailed Reports**
  - Category-wise breakdown
  - Top expense categories
  - Daily spending trends
  - Date range analysis
  - Financial insights and metrics

### Phase 7: User Interface
- ✅ **Modern Design**
  - Responsive layout (mobile-friendly)
  - Clean and intuitive interface
  - Color-coded transactions (income/expense)
  - Interactive charts and visualizations

### Phase 8: Production Ready
- ✅ **Security Features**
  - Password hashing
  - SQL injection prevention
  - Session-based authentication
  - Input validation

- ✅ **Performance Optimization**
  - Database indexing
  - Efficient queries
  - Caching strategies

## 🛠️ Technology Stack

**Backend:**
- Python 3.7+
- Flask 3.0.0
- SQLite3 (database)

**Frontend:**
- HTML5
- CSS3 (with animations)
- JavaScript (ES6+)

**Architecture:**
- MVC Pattern
- RESTful routing
- Session-based authentication

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   cd finance_management_system
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Access the Application**
   Open your browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## 🚀 Quick Start Guide

### First Time Setup

1. **Register an Account**
   - Navigate to the registration page
   - Enter username, email, and password (min 6 characters)
   - Click "Register"

2. **Login**
   - Use your credentials to login
   - You'll be redirected to the dashboard

3. **Add Your First Transaction**
   - Click "Add Transaction" in the navigation
   - Select transaction type (Income/Expense)
   - Choose a category
   - Enter amount and date
   - Add an optional description
   - Click "Save Transaction"

4. **View Reports**
   - Navigate to "Reports" section
   - Select date range for analysis
   - View detailed breakdowns and insights

## 📊 Database Schema

### Users Table
```sql
- user_id (Primary Key, Integer)
- username (Text, Unique)
- email (Text, Unique)
- password (Text, Hashed)
- created_at (Timestamp)
```

### Categories Table
```sql
- category_id (Primary Key, Integer)
- category_name (Text)
- type (Text: 'Income' or 'Expense')
```

### Transactions Table
```sql
- transaction_id (Primary Key, Integer)
- user_id (Foreign Key)
- category_id (Foreign Key)
- amount (Real)
- transaction_type (Text: 'Income' or 'Expense')
- description (Text, Optional)
- transaction_date (Date)
- created_at (Timestamp)
```

## 🎯 Usage Examples

### Adding an Expense
```
Type: Expense
Category: Food
Amount: 500.00
Date: 2024-02-01
Description: Groceries from supermarket
```

### Adding Income
```
Type: Income
Category: Salary
Amount: 50000.00
Date: 2024-02-01
Description: Monthly salary
```

### Filtering Transactions
```
Start Date: 2024-01-01
End Date: 2024-01-31
Type: Expense
Category: Food
```

## 📁 Project Structure

```
finance_management_system/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── database/
│   └── finance.db             # SQLite database (auto-created)
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── dashboard.html         # Dashboard
│   ├── add_transaction.html   # Add transaction form
│   ├── edit_transaction.html  # Edit transaction form
│   ├── transactions.html      # Transaction list
│   └── reports.html           # Reports and analytics
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── js/
│       └── script.js          # Client-side JavaScript
│
└── docs/
    └── (documentation files)
```

## 🔒 Security Features

1. **Password Security**
   - SHA-256 hashing
   - No plain-text storage

2. **Input Validation**
   - Server-side validation
   - Client-side validation
   - SQL injection prevention

3. **Session Management**
   - Secure session handling
   - Login required decorators
   - User data isolation

4. **Data Protection**
   - User can only access their own data
   - Foreign key constraints
   - Cascade delete protection

## 🧪 Testing Checklist

### Functional Testing
- [x] User registration works
- [x] Login/logout works
- [x] Add income transaction
- [x] Add expense transaction
- [x] Edit transaction
- [x] Delete transaction
- [x] View all transactions
- [x] Filter transactions
- [x] Reports display correctly
- [x] Summary calculations accurate

### Security Testing
- [x] Passwords are hashed
- [x] SQL injection prevented
- [x] Session management secure
- [x] Users can only access own data
- [x] Input validation works

### Usability Testing
- [x] UI is user-friendly
- [x] Navigation is clear
- [x] Error messages are helpful
- [x] Forms have validation
- [x] Responsive on mobile

## 🐛 Troubleshooting

### Issue: Database not found
**Solution:** The database is automatically created when you first run the application. Make sure the `database/` directory exists.

### Issue: Port 5000 already in use
**Solution:** Either stop the process using port 5000 or change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: CSS/JS not loading
**Solution:** Make sure the `static/` directory structure is correct and clear your browser cache.

### Issue: Can't login after registration
**Solution:** Ensure you're using the exact username and password you registered with (case-sensitive).

## 🚀 Deployment Options

### Option 1: Local Deployment
```bash
python app.py
# Access at http://localhost:5000
```

### Option 2: Heroku Deployment
1. Create a `Procfile`:
   ```
   web: gunicorn app:app
   ```

2. Install gunicorn:
   ```bash
   pip install gunicorn
   pip freeze > requirements.txt
   ```

3. Deploy to Heroku:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Option 3: PythonAnywhere
1. Upload your files to PythonAnywhere
2. Set up a web app with Flask
3. Configure WSGI file
4. Reload the web app

### Option 4: Docker Deployment
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 📈 Future Enhancements

Potential features for future versions:
- Export data to CSV/Excel
- Budget planning and alerts
- Recurring transactions
- Multi-currency support
- Data visualization with charts (Chart.js)
- Email notifications
- Mobile app version
- Bank account integration
- Receipt image uploads
- Shared accounts for families

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is created for educational purposes. Feel free to use and modify as needed.

## 👥 Credits

**Development Team:**
- Project Design: Finance Management Team
- Implementation: All 8 Phases Completed
- Technologies: Python, Flask, SQLite, HTML/CSS/JavaScript

## 📞 Support

For questions or issues:
1. Check the Troubleshooting section
2. Review the documentation
3. Check existing issues on GitHub
4. Create a new issue with detailed information

## 🎓 Learning Resources

If you're learning from this project, check out:
- Flask Documentation: https://flask.palletsprojects.com/
- SQLite Documentation: https://www.sqlite.org/docs.html
- Python Documentation: https://docs.python.org/3/
- Web Development MDN: https://developer.mozilla.org/

## 🏆 Achievements

This project successfully implements:
- ✅ Phase 1: Planning & Design
- ✅ Phase 2: Database Setup
- ✅ Phase 3: User Authentication
- ✅ Phase 4: Add Transactions
- ✅ Phase 5: Manage Transactions
- ✅ Phase 6: Reports & Analytics
- ✅ Phase 7: UI Development
- ✅ Phase 8: Testing & Deployment
