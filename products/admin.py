from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'cost_price', 'unit_price', 'stock_quantity', 'quality', 'is_low_stock', 'profit_margin']
    list_filter = ['category', 'quality', 'created_at']
    search_fields = ['name', 'description', 'supplier_name']
    list_editable = ['cost_price', 'unit_price', 'stock_quantity']
    ordering = ['name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'description', 'supplier_name')
        }),
        ('Pricing & Stock', {
            'fields': ('cost_price', 'unit_price', 'stock_quantity')
        }),
        ('Product Details', {
            'fields': ('quality', 'color', 'measurements')
        }),
    )
