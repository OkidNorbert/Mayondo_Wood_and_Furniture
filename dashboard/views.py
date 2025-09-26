from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import datetime, timedelta
from sales.models import Order
from finance.models import Expense
from products.models import Product
from customers.models import Customer
from employees.models import Employee
from mayondo_wood.decorators import role_required


@login_required
def dashboard(request):
    # Get current date and calculate date ranges
    now = timezone.now()
    current_month = now.month
    current_year = now.year
    
    # Last 30 days
    thirty_days_ago = now - timedelta(days=30)
    
    # KPIs - Last 30 days
    total_sales = Order.objects.filter(
        order_date__gte=thirty_days_ago,
        status='Completed'
    ).aggregate(total=Sum('total_amount'))['total'] or 0
    
    total_expenses = Expense.objects.filter(
        date__gte=thirty_days_ago.date()
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    net_profit = total_sales - total_expenses
    
    # Additional metrics
    total_products = Product.objects.count()
    total_customers = Customer.objects.count()
    total_employees = Employee.objects.filter(is_active=True).count()
    pending_orders = Order.objects.filter(status='Pending').count()
    
    # Monthly sales vs expenses for chart (last 12 months)
    monthly_data = []
    for i in range(12):
        month_date = now - timedelta(days=30 * i)
        month_start = month_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        
        if i == 0:
            month_end = now
        else:
            next_month = month_start + timedelta(days=32)
            month_end = next_month.replace(day=1) - timedelta(days=1)
        
        month_sales = Order.objects.filter(
            order_date__gte=month_start,
            order_date__lte=month_end,
            status='Completed'
        ).aggregate(total=Sum('total_amount'))['total'] or 0
        
        month_expenses = Expense.objects.filter(
            date__gte=month_start.date(),
            date__lte=month_end.date()
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        monthly_data.append({
            'month': month_start.strftime('%b %Y'),
            'sales': float(month_sales),
            'expenses': float(month_expenses),
            'profit': float(month_sales - month_expenses)
        })
    
    # Reverse to show oldest to newest
    monthly_data.reverse()
    
    # Recent orders
    recent_orders = Order.objects.select_related('customer').order_by('-order_date')[:5]
    
    # Low stock products
    low_stock_products = Product.objects.filter(stock_quantity__lt=10)[:5]
    
    context = {
        'total_sales': total_sales,
        'total_expenses': total_expenses,
        'net_profit': net_profit,
        'total_products': total_products,
        'total_customers': total_customers,
        'total_employees': total_employees,
        'pending_orders': pending_orders,
        'monthly_data': monthly_data,
        'recent_orders': recent_orders,
        'low_stock_products': low_stock_products,
    }
    
    return render(request, 'dashboard/home.html', context)
