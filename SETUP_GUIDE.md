# Mayondo Wood & Furniture Management System - Setup Guide

## Quick Setup (Recommended)

### Option 1: Automated Setup Script
```bash
# Clone or download the project
# Navigate to the project directory
cd Mayondo_Wood_and_Furniture

# Run the automated setup script
python setup.py
```

### Option 2: Manual Setup
Follow the steps below if you prefer manual setup or if the automated script fails.

## Manual Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

### Step 1: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Database Setup
```bash
# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

### Step 4: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Step 5: Start the Server
```bash
python manage.py runserver 0.0.0.0:8000
```

### Step 6: Access the Application
Open your browser and go to: `http://localhost:8000`

## Default User Accounts

After running the setup, you can create these user accounts:

### Admin Account
- **Username**: admin
- **Password**: (set during superuser creation)
- **Access**: Full system access

### Manager Account
```bash
python manage.py shell -c "
from django.contrib.auth.models import User
user = User.objects.create_user('manager', 'manager@mwf.com', 'manager123')
user.is_staff = True
user.save()
print('Manager account created: manager / manager123')
"
```

### Sales Agent Account
```bash
python manage.py shell -c "
from django.contrib.auth.models import User
user = User.objects.create_user('agent1', 'agent1@mwf.com', 'agent123')
user.save()
print('Sales agent account created: agent1 / agent123')
"
```

### Warehouse Staff Account
```bash
python manage.py shell -c "
from django.contrib.auth.models import User
user = User.objects.create_user('warehouse', 'warehouse@mwf.com', 'warehouse123')
user.save()
print('Warehouse staff account created: warehouse / warehouse123')
"
```

## System Features

### Dashboard
- Business overview with key metrics
- Monthly sales vs expenses chart
- Recent orders and low stock alerts
- Quick action buttons

### Product Management
- Add/edit/delete products
- Track stock quantities
- Set selling prices and cost prices
- Quality, color, and measurement tracking

### Customer Management
- Customer database
- Contact information
- Order history

### Sales Management
- Create sales orders
- Track order status (Pending/Completed/Cancelled)
- Payment type tracking (Cash/Cheque/Credit)
- Transport charge calculation (5% when MWF provides transport)
- Sales agent tracking
- PDF invoice generation

### Purchase Management
- Supplier management
- Purchase orders with individual items
- Cost tracking and quality assessment
- Automatic total calculation

### Employee Management
- Employee database
- Role-based access control
- Contact information

### Expense Management
- Track business expenses
- Categorize expenses
- Date and amount tracking

### Reports
- Financial reports
- Sales reports
- Purchase reports
- Excel export functionality

## User Roles and Permissions

### Admin
- Full system access
- Can see all orders and data
- User management
- System configuration

### Manager
- Full system access
- Can see all orders and data
- Cannot manage users
- Cannot access admin panel

### Sales Agent
- Can create and manage their own orders
- Can view customers and products
- Cannot see other agents' orders
- Cannot access purchases or expenses

### Warehouse Staff
- Can view products and stock levels
- Can update stock quantities
- Cannot create orders or access financial data

## Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Kill process using port 8000
# On Linux/Mac:
lsof -ti:8000 | xargs kill -9
# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

#### 2. Database Issues
```bash
# Reset database (WARNING: This will delete all data)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

#### 3. Static Files Issues
```bash
# Clear static files and recollect
rm -rf staticfiles/
python manage.py collectstatic --noinput
```

#### 4. Virtual Environment Issues
```bash
# Remove and recreate virtual environment
rm -rf venv/
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Getting Help

If you encounter issues:
1. Check the Django logs in the terminal
2. Ensure all dependencies are installed
3. Verify Python version compatibility
4. Check file permissions

## Production Deployment

For production deployment, consider:
- Using PostgreSQL instead of SQLite
- Setting up proper web server (nginx + gunicorn)
- Configuring SSL certificates
- Setting up regular database backups
- Using environment variables for sensitive settings

## Support

For technical support or feature requests, please contact the development team.
