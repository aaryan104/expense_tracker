# Expense Tracker & Budget Prediction System

A complete production-ready web application for tracking expenses, analyzing spending patterns, and predicting future budgets using machine learning and statistical analysis.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Features

### Core Features
- **User Authentication**: Secure registration, login, and logout with session management
- **Expense Management**: Add, edit, delete, search, and filter expenses
- **Category System**: Pre-defined expense categories (Food, Travel, Shopping, Bills, Entertainment, Health, Others)
- **Dashboard**: Real-time statistics, budget progress, and recent transactions
- **Analytics**: Interactive charts (pie, bar, line) for spending visualization
- **Budget Prediction**: AI-powered expense prediction using Pandas and statistical analysis
- **CSV Export**: Export expenses to CSV for external analysis
- **Profile Management**: Update user profile and view statistics

### Technical Features
- **Modern UI**: Beautiful, responsive design with Tailwind CSS
- **Dark Mode**: Built-in dark theme support
- **Mobile Responsive**: Works seamlessly on all devices
- **Security**: Password hashing, session management, input validation
- **Database**: SQLite (easily migratable to MySQL/PostgreSQL)
- **Charts**: Dynamic Chart.js integration
- **Machine Learning**: Statistical prediction for budget forecasting

## 🛠 Tech Stack

### Backend
- **Python 3.11+**: Core programming language
- **Flask 3.0+**: Web framework
- **Flask-SQLAlchemy**: Database ORM
- **Flask-Login**: User authentication
- **Pandas**: Data analysis
- **NumPy**: Numerical computing
- **Werkzeug**: Security utilities

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling
- **JavaScript**: Interactivity
- **Tailwind CSS**: Utility-first CSS framework
- **Chart.js**: Data visualization
- **Font Awesome**: Icons

### Database
- **SQLite**: Default database (production-ready)
- Support for MySQL/PostgreSQL via configuration

## 📁 Project Structure

```
expense_tracker/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── Procfile                    # Deployment configuration
├── runtime.txt                 # Python version specification
├── gunicorn_config.py          # Gunicorn configuration
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
├── models/                     # Database models
│   ├── __init__.py
│   ├── user.py                 # User model
│   ├── expense.py              # Expense model
│   ├── budget.py               # Budget model
│   └── category.py             # Category model
├── routes/                     # Application routes
│   ├── __init__.py
│   ├── auth.py                 # Authentication routes
│   ├── expenses.py             # Expense management routes
│   ├── dashboard.py            # Dashboard routes
│   ├── analytics.py            # Analytics routes
│   └── profile.py              # Profile routes
├── database/                   # Database configuration
│   └── __init__.py
├── utils/                      # Utility functions
│   ├── __init__.py
│   └── prediction.py           # Budget prediction logic
├── templates/                  # HTML templates
│   ├── base.html               # Base template
│   ├── layout.html             # Layout template (with sidebar)
│   ├── auth/                   # Authentication templates
│   │   ├── login.html
│   │   └── register.html
│   ├── dashboard/              # Dashboard templates
│   │   └── index.html
│   ├── expenses/               # Expense templates
│   │   ├── list.html
│   │   ├── add.html
│   │   └── edit.html
│   ├── analytics/              # Analytics templates
│   │   ├── index.html
│   │   └── prediction.html
│   ├── profile/                # Profile templates
│   │   ├── index.html
│   │   └── edit.html
│   └── errors/                 # Error templates
│       ├── 404.html
│       └── 500.html
└── static/                     # Static assets
    ├── css/
    ├── js/
    └── images/
```

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd expense_tracker
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and set your SECRET_KEY
# Use a strong random key for production
```

### Step 5: Run the Application

```bash
python app.py
```

### if any error was display related to Flask OR Flask_login then run the command

```bash
python -m pip install Flask Flask-SQLAlchemy Flask-Login Werkzeug pandas numpy

# Run this command for Flask import testing
python -c "import flask; print('Flask version:', flask.__version__)"

# then run again python "app.py" command
```


The application will start on `http://localhost:5000`

## 📊 Database Setup

The application uses SQLite by default. The database is automatically created on first run with the following tables:

- **users**: User accounts and authentication data
- **expenses**: Expense records with categories and amounts
- **budgets**: Budget settings per category and month
- **categories**: Pre-defined expense categories

### Default Categories

The following categories are automatically created:
- 🍔 Food
- ✈️ Travel
- 🛍️ Shopping
- 💡 Bills
- 🎬 Entertainment
- 🏥 Health
- 📦 Others

### Migrating to MySQL/PostgreSQL

To use MySQL or PostgreSQL instead of SQLite:

1. Install the appropriate database driver:
```bash
# For MySQL
pip install pymysql

# For PostgreSQL
pip install psycopg2-binary
```

2. Update the `DATABASE_URL` in your `.env` file:
```bash
# MySQL
DATABASE_URL=mysql+pymysql://user:password@localhost/expense_tracker

# PostgreSQL
DATABASE_URL=postgresql://user:password@localhost/expense_tracker
```

## 🔐 Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **Session Management**: Secure session handling with Flask-Login
- **Input Validation**: Form validation and sanitization
- **SQL Injection Prevention**: SQLAlchemy ORM protects against SQL injection
- **CSRF Protection**: Configured via Flask's SECRET_KEY
- **Secure Cookies**: HTTP-only and secure cookie options

## 📈 Budget Prediction

The application uses statistical analysis and machine learning techniques to predict next month's expenses:

### Prediction Methods
1. **Moving Average**: Calculates average of last 3 months
2. **Trend Analysis**: Linear regression to identify spending trends
3. **Category Analysis**: Predicts spending by category
4. **Confidence Scoring**: Provides confidence level for predictions

### Insights Generated
- Month-over-month spending comparison
- Highest spending categories
- Weekend vs weekday spending patterns
- Overspending warnings
- Personalized recommendations

## 🚢 Deployment

### Deploy to Render

1. Push your code to GitHub
2. Create a new account on [Render](https://render.com)
3. Create a new "Web Service"
4. Connect your GitHub repository
5. Configure build settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Add environment variables (SECRET_KEY, DATABASE_URL)
7. Deploy!

### Deploy to Railway

1. Push your code to GitHub
2. Create a new account on [Railway](https://railway.app)
3. Create a new project
4. Deploy from GitHub repository
5. Railway will auto-detect Python and install dependencies
6. Add environment variables in the dashboard
7. Deploy!

### Deploy to VPS (Ubuntu)

```bash
# Install dependencies
sudo apt update
sudo apt install python3-pip python3-venv nginx

# Clone repository
git clone <repository-url>
cd expense_tracker

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Gunicorn
pip install gunicorn

# Create systemd service
sudo nano /etc/systemd/system/expense_tracker.service
```

Add the following content:
```ini
[Unit]
Description=Expense Tracker Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/expense_tracker
Environment="PATH=/path/to/expense_tracker/venv/bin"
ExecStart=/path/to/expense_tracker/venv/bin/gunicorn app:app --workers 3

[Install]
WantedBy=multi-user.target
```

```bash
# Start the service
sudo systemctl start expense_tracker
sudo systemctl enable expense_tracker

# Configure Nginx as reverse proxy
sudo nano /etc/nginx/sites-available/expense_tracker
```

Add Nginx configuration and restart:
```bash
sudo ln -s /etc/nginx/sites-available/expense_tracker /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 🧪 Testing

### Manual Testing Checklist

1. **Authentication**
   - [ ] Register a new user
   - [ ] Login with correct credentials
   - [ ] Login with incorrect credentials (should fail)
   - [ ] Logout
   - [ ] Try to access protected pages while logged out (should redirect)

2. **Expense Management**
   - [ ] Add a new expense
   - [ ] Edit an existing expense
   - [ ] Delete an expense
   - [ ] Search expenses
   - [ ] Filter by category
   - [ ] Filter by date range
   - [ ] Export to CSV

3. **Dashboard**
   - [ ] View statistics cards
   - [ ] View budget progress
   - [ ] View recent transactions

4. **Analytics**
   - [ ] View category spending pie chart
   - [ ] View monthly expenses bar chart
   - [ ] View spending trends line chart
   - [ ] View budget prediction

5. **Profile**
   - [ ] View profile page
   - [ ] Edit profile information

6. **Responsive Design**
   - [ ] Test on mobile (320px - 768px)
   - [ ] Test on tablet (768px - 1024px)
   - [ ] Test on desktop (1024px+)

## 🐛 Troubleshooting

### Common Issues

**Issue: Database lock error**
```bash
# Solution: Delete the database file and let it recreate
rm expense_tracker.db
python app.py
```

**Issue: Import errors**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue: Port already in use**
```bash
# Solution: Use a different port
python app.py
# Or kill the process using port 5000
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
# Linux/Mac
lsof -ti:5000 | xargs kill
```

## 📝 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/logout` - Logout user

### Expenses
- `GET /expenses/` - List expenses (with pagination and filters)
- `POST /expenses/add` - Add new expense
- `POST /expenses/edit/<id>` - Edit expense
- `POST /expenses/delete/<id>` - Delete expense
- `GET /expenses/export/csv` - Export expenses to CSV

### Dashboard
- `GET /dashboard/` - Main dashboard

### Analytics
- `GET /analytics/` - Analytics page
- `GET /analytics/api/category-spending` - Category spending data
- `GET /analytics/api/monthly-expenses` - Monthly expenses data
- `GET /analytics/api/spending-trends` - Spending trends data
- `GET /analytics/prediction` - Budget prediction page

### Profile
- `GET /profile/` - User profile
- `POST /profile/edit` - Edit profile

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

- **Your Name** - Initial work

## 🙏 Acknowledgments

- Flask team for the amazing framework
- Tailwind CSS for the utility-first CSS framework
- Chart.js for the beautiful charts
- Font Awesome for the icons

## 📞 Support

For support, email support@example.com or open an issue in the repository.

---

**Note**: This is a production-ready application suitable for portfolio projects, internships, and real-world deployment. Ensure to change the SECRET_KEY and configure proper environment variables before deploying to production.
