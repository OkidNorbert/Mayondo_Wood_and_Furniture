from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Employee
from .forms import EmployeeForm
from mayondo_wood.decorators import manager_required


@manager_required
def employee_list(request):
    employees = Employee.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        employees = employees.filter(name__icontains=search_query)
    
    # Filter by position
    position_filter = request.GET.get('position')
    if position_filter:
        employees = employees.filter(position=position_filter)
    
    # Pagination
    paginator = Paginator(employees, 10)
    page_number = request.GET.get('page')
    employees = paginator.get_page(page_number)
    
    context = {
        'employees': employees,
        'search_query': search_query,
        'position_filter': position_filter,
    }
    return render(request, 'employees/list.html', context)


@login_required
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employees/detail.html', {'employee': employee})


@manager_required
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee created successfully!')
            return redirect('employees:list')
    else:
        form = EmployeeForm()
    
    return render(request, 'employees/form.html', {'form': form, 'title': 'Add Employee'})


@manager_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee updated successfully!')
            return redirect('employees:list')
    else:
        form = EmployeeForm(instance=employee)
    
    return render(request, 'employees/form.html', {
        'form': form, 
        'title': 'Edit Employee',
        'employee': employee
    })


@manager_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employees:list')
    
    return render(request, 'employees/confirm_delete.html', {'employee': employee})
