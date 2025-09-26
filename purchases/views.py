from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from .models import Supplier, Purchase
from .forms import SupplierForm, PurchaseForm, PurchaseItemFormSet
from mayondo_wood.decorators import manager_required


@manager_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        suppliers = suppliers.filter(name__icontains=search_query)
    
    # Pagination
    paginator = Paginator(suppliers, 10)
    page_number = request.GET.get('page')
    suppliers = paginator.get_page(page_number)
    
    context = {
        'suppliers': suppliers,
        'search_query': search_query,
    }
    return render(request, 'purchases/supplier_list.html', context)


@login_required
def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier created successfully!')
            return redirect('purchases:supplier_list')
    else:
        form = SupplierForm()
    
    return render(request, 'purchases/supplier_form.html', {'form': form, 'title': 'Add Supplier'})


@login_required
def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier updated successfully!')
            return redirect('purchases:supplier_list')
    else:
        form = SupplierForm(instance=supplier)
    
    return render(request, 'purchases/supplier_form.html', {
        'form': form, 
        'title': 'Edit Supplier',
        'supplier': supplier
    })


@login_required
def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted successfully!')
        return redirect('purchases:supplier_list')
    
    return render(request, 'purchases/supplier_confirm_delete.html', {'supplier': supplier})


@manager_required
def purchase_list(request):
    purchases = Purchase.objects.all().select_related('supplier')
    
    # Pagination
    paginator = Paginator(purchases, 10)
    page_number = request.GET.get('page')
    purchases = paginator.get_page(page_number)
    
    context = {
        'purchases': purchases,
    }
    return render(request, 'purchases/list.html', context)


@login_required
def purchase_create(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        formset = PurchaseItemFormSet(request.POST)
        
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                purchase = form.save()
                formset.instance = purchase
                formset.save()
                
                purchase.calculate_total()
                messages.success(request, 'Purchase created successfully!')
                return redirect('purchases:list')
    else:
        form = PurchaseForm()
        formset = PurchaseItemFormSet()
    
    return render(request, 'purchases/form.html', {
        'form': form, 
        'formset': formset,
        'title': 'Add Purchase'
    })


@login_required
def purchase_update(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    
    if request.method == 'POST':
        form = PurchaseForm(request.POST, instance=purchase)
        formset = PurchaseItemFormSet(request.POST, instance=purchase)
        
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            purchase.calculate_total()
            messages.success(request, 'Purchase updated successfully!')
            return redirect('purchases:list')
    else:
        form = PurchaseForm(instance=purchase)
        formset = PurchaseItemFormSet(instance=purchase)
    
    return render(request, 'purchases/form.html', {
        'form': form, 
        'formset': formset,
        'title': 'Edit Purchase',
        'purchase': purchase
    })


@login_required
def purchase_delete(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    
    if request.method == 'POST':
        purchase.delete()
        messages.success(request, 'Purchase deleted successfully!')
        return redirect('purchases:list')
    
    return render(request, 'purchases/confirm_delete.html', {'purchase': purchase})
