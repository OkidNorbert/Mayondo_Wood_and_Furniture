from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from .models import Order, OrderItem
from .forms import OrderForm, OrderItemFormSet
from customers.models import Customer
from products.models import Product


@login_required
def order_list(request):
    # Base queryset
    orders = Order.objects.all().select_related('customer')
    
    # Role-based filtering
    user = request.user
    if user.is_superuser:
        # Admin can see all orders
        pass
    elif user.is_staff:
        # Managers can see all orders
        pass
    else:
        # Regular users (agents, warehouse staff) can only see their own orders
        # Match by sales_agent field with user's username or full name
        user_identifier = user.get_full_name() or user.username
        orders = orders.filter(
            sales_agent__icontains=user.username
        ) | orders.filter(
            sales_agent__icontains=user_identifier
        )
    
    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    # Pagination
    paginator = Paginator(orders, 10)
    page_number = request.GET.get('page')
    orders = paginator.get_page(page_number)
    
    context = {
        'orders': orders,
        'status_filter': status_filter,
    }
    return render(request, 'sales/list.html', context)


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    
    # Role-based access control
    user = request.user
    if not user.is_superuser and not user.is_staff:
        # Regular users (agents, warehouse staff) can only access their own orders
        user_identifier = user.get_full_name() or user.username
        if user.username not in order.sales_agent and user_identifier not in order.sales_agent:
            messages.error(request, 'You do not have permission to view this order.')
            return redirect('sales:list')
    
    order_items = order.orderitem_set.all().select_related('product')
    
    context = {
        'order': order,
        'order_items': order_items,
    }
    return render(request, 'sales/detail.html', context)


@login_required
def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST, user=request.user)
        formset = OrderItemFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                order = form.save()
                formset.instance = order
                formset.save()
                
                # Update stock quantities
                for item in order.orderitem_set.all():
                    product = item.product
                    product.stock_quantity -= item.quantity
                    product.save()
                
                order.calculate_total()
                messages.success(request, 'Order created successfully!')
                return redirect('sales:detail', pk=order.pk)
    else:
        form = OrderForm(user=request.user)
        formset = OrderItemFormSet()
    
    context = {
        'form': form,
        'formset': formset,
        'title': 'Create Order'
    }
    return render(request, 'sales/form.html', context)


@login_required
def order_update(request, pk):
    order = get_object_or_404(Order, pk=pk)
    
    # Role-based access control
    user = request.user
    if not user.is_superuser and not user.is_staff:
        # Regular users (agents, warehouse staff) can only edit their own orders
        user_identifier = user.get_full_name() or user.username
        if user.username not in order.sales_agent and user_identifier not in order.sales_agent:
            messages.error(request, 'You do not have permission to edit this order.')
            return redirect('sales:list')
    
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order, user=request.user)
        formset = OrderItemFormSet(request.POST, instance=order)
        
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            order.calculate_total()
            messages.success(request, 'Order updated successfully!')
            return redirect('sales:detail', pk=order.pk)
    else:
        form = OrderForm(instance=order, user=request.user)
        formset = OrderItemFormSet(instance=order)
    
    context = {
        'form': form,
        'formset': formset,
        'title': 'Edit Order',
        'order': order
    }
    return render(request, 'sales/form.html', context)


@login_required
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    
    # Role-based access control
    user = request.user
    if not user.is_superuser and not user.is_staff:
        # Regular users (agents, warehouse staff) can only delete their own orders
        user_identifier = user.get_full_name() or user.username
        if user.username not in order.sales_agent and user_identifier not in order.sales_agent:
            messages.error(request, 'You do not have permission to delete this order.')
            return redirect('sales:list')
    
    if request.method == 'POST':
        # Restore stock quantities
        for item in order.orderitem_set.all():
            product = item.product
            product.stock_quantity += item.quantity
            product.save()
        
        order.delete()
        messages.success(request, 'Order deleted successfully!')
        return redirect('sales:list')
    
    return render(request, 'sales/confirm_delete.html', {'order': order})


@login_required
def print_invoice(request, pk):
    order = get_object_or_404(Order, pk=pk)
    
    # Role-based access control
    user = request.user
    if not user.is_superuser and not user.is_staff:
        # Regular users (agents, warehouse staff) can only print invoices for their own orders
        user_identifier = user.get_full_name() or user.username
        if user.username not in order.sales_agent and user_identifier not in order.sales_agent:
            messages.error(request, 'You do not have permission to print this invoice.')
            return redirect('sales:list')
    
    order_items = order.orderitem_set.all().select_related('product')
    
    context = {
        'order': order,
        'order_items': order_items,
    }
    return render(request, 'sales/invoice.html', context)


@login_required
def complete_order(request, pk):
    """Change order status from Pending to Completed"""
    order = get_object_or_404(Order, pk=pk)
    
    # Role-based access control
    user = request.user
    if not user.is_superuser and not user.is_staff:
        # Regular users (agents, warehouse staff) can only complete their own orders
        user_identifier = user.get_full_name() or user.username
        if user.username not in order.sales_agent and user_identifier not in order.sales_agent:
            messages.error(request, 'You do not have permission to complete this order.')
            return redirect('sales:list')
    
    if request.method == 'POST':
        if order.status == 'Pending':
            order.status = 'Completed'
            order.save()
            messages.success(request, f'Order #{order.id} has been marked as completed!')
        else:
            messages.warning(request, f'Order #{order.id} is already {order.status.lower()}.')
        
        return redirect('sales:detail', pk=order.pk)
    
    return render(request, 'sales/complete_order.html', {'order': order})
