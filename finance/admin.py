from django.contrib import admin
from .models import Expense, Report


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['type', 'amount', 'date', 'description', 'created_at']
    list_filter = ['type', 'date', 'created_at']
    search_fields = ['type', 'description']
    ordering = ['-date']
    
    fieldsets = (
        ('Expense Information', {
            'fields': ('type', 'amount', 'date', 'description')
        }),
    )


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['month', 'year', 'total_sales', 'total_expenses', 'net_profit', 'created_at']
    list_filter = ['year', 'month']
    search_fields = ['year']
    ordering = ['-year', '-month']
    readonly_fields = ['net_profit']
    
    fieldsets = (
        ('Report Period', {
            'fields': ('month', 'year')
        }),
        ('Financial Summary', {
            'fields': ('total_sales', 'total_expenses', 'net_profit')
        }),
    )
