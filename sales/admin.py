from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ['product', 'quantity', 'unit_price', 'subtotal']
    readonly_fields = ['subtotal']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'order_date', 'status', 'subtotal', 'transport_charge', 'total_amount', 'payment_type', 'sales_agent', 'last_modified']
    list_filter = ['status', 'payment_type', 'transport_provided', 'order_date', 'last_modified']
    search_fields = ['customer__name', 'id', 'sales_agent']
    ordering = ['-order_date']
    readonly_fields = ['last_modified']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('customer', 'status', 'notes')
        }),
        ('Audit Information', {
            'fields': ('sales_agent', 'last_modified'),
            'classes': ('collapse',)
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'quantity', 'unit_price', 'subtotal']
    list_filter = ['order__status', 'order__order_date']
    search_fields = ['order__customer__name', 'product__name']
