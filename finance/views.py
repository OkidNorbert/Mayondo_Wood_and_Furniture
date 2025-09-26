from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Sum
from django.http import JsonResponse
from datetime import datetime, timedelta
from .models import Expense, Report
from .forms import ExpenseForm, ReportForm
from sales.models import Order
from mayondo_wood.decorators import manager_required


@manager_required
def expense_list(request):
    expenses = Expense.objects.all()
    
    # Filter by type
    type_filter = request.GET.get('type')
    if type_filter:
        expenses = expenses.filter(type=type_filter)
    
    # Pagination
    paginator = Paginator(expenses, 10)
    page_number = request.GET.get('page')
    expenses = paginator.get_page(page_number)
    
    context = {
        'expenses': expenses,
        'type_filter': type_filter,
    }
    return render(request, 'finance/expenses.html', context)


@manager_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense created successfully!')
            return redirect('finance:expenses')
    else:
        form = ExpenseForm()
    
    return render(request, 'finance/expense_form.html', {'form': form, 'title': 'Add Expense'})


@manager_required
def expense_update(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('finance:expenses')
    else:
        form = ExpenseForm(instance=expense)
    
    return render(request, 'finance/expense_form.html', {
        'form': form, 
        'title': 'Edit Expense',
        'expense': expense
    })


@manager_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('finance:expenses')
    
    return render(request, 'finance/expense_confirm_delete.html', {'expense': expense})


@manager_required
def reports(request):
    # Get current year data
    current_year = datetime.now().year
    current_month = datetime.now().month
    
    # Monthly data for charts
    monthly_data = []
    for month in range(1, 13):
        month_sales = Order.objects.filter(
            order_date__year=current_year,
            order_date__month=month,
            status='Completed'
        ).aggregate(total=Sum('total_amount'))['total'] or 0
        
        month_expenses = Expense.objects.filter(
            date__year=current_year,
            date__month=month
        ).aggregate(total=Sum('amount'))['total'] or 0
        
        month_profit = month_sales - month_expenses
        month_margin = 0
        if month_sales > 0:
            month_margin = (month_profit / month_sales) * 100
            
        monthly_data.append({
            'month': month,
            'sales': float(month_sales),
            'expenses': float(month_expenses),
            'profit': float(month_profit),
            'margin': float(month_margin)
        })
    
    # Yearly totals
    yearly_sales = Order.objects.filter(
        order_date__year=current_year,
        status='Completed'
    ).aggregate(total=Sum('total_amount'))['total'] or 0
    
    yearly_expenses = Expense.objects.filter(
        date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    yearly_profit = yearly_sales - yearly_expenses
    
    # Calculate profit margin
    profit_margin = 0
    if yearly_sales > 0:
        profit_margin = (yearly_profit / yearly_sales) * 100
    
    context = {
        'monthly_data': monthly_data,
        'yearly_sales': yearly_sales,
        'yearly_expenses': yearly_expenses,
        'yearly_profit': yearly_profit,
        'profit_margin': profit_margin,
        'current_year': current_year,
    }
    return render(request, 'finance/reports.html', context)


@login_required
def generate_report(request):
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save()
            messages.success(request, 'Report generated successfully!')
            return redirect('finance:reports')
    else:
        form = ReportForm()
    
    return render(request, 'finance/generate_report.html', {'form': form})
