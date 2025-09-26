from django.contrib import admin
from .models import Supplier, Purchase, PurchaseItem


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact', 'email', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'contact', 'email']
    ordering = ['name']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'contact', 'email')
        }),
        ('Address', {
            'fields': ('address',)
        }),
    )


class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 1
    fields = ['product_name', 'quantity', 'unit_cost', 'subtotal', 'quality']
    readonly_fields = ['subtotal']


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['id', 'supplier', 'purchase_date', 'total_cost']
    list_filter = ['purchase_date', 'supplier']
    search_fields = ['supplier__name', 'id']
    ordering = ['-purchase_date']
    inlines = [PurchaseItemInline]


@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'purchase', 'quantity', 'unit_cost', 'subtotal', 'quality']
    list_filter = ['quality', 'purchase__supplier']
    search_fields = ['product_name', 'purchase__id']
    
    fieldsets = (
        ('Purchase Information', {
            'fields': ('supplier', 'total_cost', 'notes')
        }),
    )
