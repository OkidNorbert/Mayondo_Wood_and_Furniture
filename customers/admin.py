from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact', 'email', 'total_orders', 'total_spent', 'created_at']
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
