from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'salary', 'hire_date', 'is_active', 'created_at']
    list_filter = ['position', 'is_active', 'hire_date']
    search_fields = ['name', 'position', 'email']
    list_editable = ['is_active']
    ordering = ['name']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'hire_date', 'is_active')
        }),
        ('Contact Information', {
            'fields': ('contact', 'email', 'address')
        }),
        ('Employment Details', {
            'fields': ('salary',)
        }),
    )
