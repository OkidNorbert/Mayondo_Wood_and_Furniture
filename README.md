# Mayondo Wood & Furniture Management System

A comprehensive Django-based ERP system for managing a wood and furniture business. This system provides complete business management functionality including inventory, sales, customers, employees, purchases, and financial reporting.

## Features

### 🏠 Dashboard
- Real-time KPIs (Total Sales, Expenses, Net Profit)
- Interactive charts showing monthly sales vs expenses
- Recent orders overview
- Low stock alerts
- Quick action buttons

### 📦 Products Management
- Complete product catalog with categories
- Stock quantity tracking
- Low stock alerts
- Price management
- Product search and filtering

### 👥 Customer Management
- Customer database with contact information
- Order history tracking
- Customer statistics (total orders, amount spent)
- Search and filtering capabilities

### 🛒 Sales Management
- Order creation and management
- Order status tracking (Pending, Completed, Cancelled)
- Automatic stock updates
- Invoice generation and printing
- Order item management

### 🚚 Purchase Management
- Supplier management
- Purchase tracking
- Cost management
- Supplier contact information

### 👔 Employee Management
- Staff database
- Position and salary tracking
- Hire date management
- Active/inactive status
- Contact information

### 💰 Financial Management
- Expense tracking by category
- Monthly and annual reporting
- Interactive charts and graphs
- Profit margin calculations
- Export capabilities

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Frontend**: Bootstrap 5, Chart.js, FontAwesome
- **Authentication**: Django built-in authentication system
- **Admin Interface**: Django Admin with custom configurations

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Mayondo_Wood_and_Furniture
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin interface: http://127.0.0.1:8000/admin/

## User Accounts & Login Credentials

The system includes pre-configured user accounts for different roles in the MWF business:

### 🔑 **Admin Users (Full System Access)**
| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| `admin` | `admin123` | System Administrator | Full access to all modules and Django admin |

### 👔 **Manager Users (Staff Access)**
| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| `sales_manager` | `sales123` | Sales Manager | Staff access, sales module management |
| `inventory_manager` | `inventory123` | Inventory Manager | Staff access, inventory module management |
| `finance_manager` | `finance123` | Finance Manager | Staff access, finance module management |

### 👨‍💼 **Sales Agents (8 Attendants)**
| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| `agent1` | `agent123` | Sales Agent 1 | Basic access for sales operations |
| `agent2` | `agent123` | Sales Agent 2 | Basic access for sales operations |
| `agent3` | `agent123` | Sales Agent 3 | Basic access for sales operations |
| `agent4` | `agent123` | Sales Agent 4 | Basic access for sales operations |
| `agent5` | `agent123` | Sales Agent 5 | Basic access for sales operations |
| `agent6` | `agent123` | Sales Agent 6 | Basic access for sales operations |
| `agent7` | `agent123` | Sales Agent 7 | Basic access for sales operations |
| `agent8` | `agent123` | Sales Agent 8 | Basic access for sales operations |

### 🏭 **Warehouse Staff**
| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| `warehouse1` | `warehouse123` | Warehouse Manager | Basic access for inventory operations |
| `warehouse2` | `warehouse123` | Warehouse Assistant | Basic access for inventory operations |
| `warehouse3` | `warehouse123` | Warehouse Clerk | Basic access for inventory operations |

### 🔐 **Access Levels Explained**

- **Admin**: Full system control, Django admin access, all modules
- **Managers**: Staff access to Django admin, can manage their respective modules
- **Sales Agents**: Basic access for sales operations, customer management
- **Warehouse Staff**: Basic access for inventory operations, stock management

### 🚀 **How to Login**

1. **Main Application**: http://127.0.0.1:8000/accounts/login/
2. **Admin Interface**: http://127.0.0.1:8000/admin/
3. Use any of the credentials above based on your role

### 📝 **Creating Additional Users**

To create new users, you can either:
1. Use the Django admin interface (admin users only)
2. Run Django management commands
3. Use the user creation API

The system includes:
- User authentication and authorization
- Role-based access control
- Secure session management

## Project Structure

```
Mayondo_Wood_and_Furniture/
├── mayondo_wood/          # Main project settings
├── products/              # Product management app
├── customers/             # Customer management app
├── sales/                 # Sales and orders app
├── purchases/             # Purchase and supplier management
├── employees/             # Employee management app
├── finance/               # Financial management and reporting
├── dashboard/             # Dashboard and analytics
├── templates/             # HTML templates
├── static/                # Static files (CSS, JS, images)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Key Features

### Dashboard Analytics
- Real-time business metrics
- Interactive Chart.js visualizations
- Monthly sales vs expenses trends
- Low stock product alerts
- Recent orders overview

### Inventory Management
- Product catalog with categories
- Stock level monitoring
- Automatic stock updates on sales
- Low stock alerts and notifications

### Sales Processing
- Complete order management
- Customer order history
- Invoice generation
- Order status tracking
- Automatic calculations

### Financial Reporting
- Expense categorization
- Monthly and annual reports
- Profit margin calculations
- Interactive charts and graphs
- Export capabilities

### User Management
- Employee database
- Position and salary tracking
- Contact information management
- Active/inactive status

## Customization

### Adding New Product Categories
Edit the `CATEGORY_CHOICES` in `products/models.py`:
```python
CATEGORY_CHOICES = [
    ('chairs', 'Chairs'),
    ('tables', 'Tables'),
    # Add your categories here
]
```

### Adding New Expense Types
Edit the `TYPE_CHOICES` in `finance/models.py`:
```python
TYPE_CHOICES = [
    ('rent', 'Rent'),
    ('utilities', 'Utilities'),
    # Add your expense types here
]
```

### Customizing Dashboard
Modify the dashboard view in `dashboard/views.py` to add new KPIs or change the data aggregation logic.

## Testing

Run the test suite:
```bash
python manage.py test
```

The project includes comprehensive tests for:
- Model creation and validation
- View functionality
- URL routing
- Authentication

## Production Deployment

For production deployment:

1. **Environment Variables**
   - Set `DEBUG = False`
   - Configure `SECRET_KEY`
   - Set up proper database (PostgreSQL recommended)

2. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

3. **Database**
   - Use PostgreSQL for production
   - Configure proper database settings

4. **Security**
   - Use HTTPS
   - Configure proper CORS settings
   - Set up proper authentication

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions, please contact the development team or create an issue in the repository.

## Changelog

### Version 1.0.0
- Initial release
- Complete ERP functionality
- Dashboard with analytics
- All CRUD operations
- Authentication system
- Responsive design
