from django.db import models
from django.core.validators import MinValueValidator


class Employee(models.Model):
    POSITION_CHOICES = [
        ('manager', 'Manager'),
        ('salesperson', 'Salesperson'),
        ('craftsman', 'Craftsman'),
        ('accountant', 'Accountant'),
        ('admin', 'Administrator'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=50, choices=POSITION_CHOICES)
    salary = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    hire_date = models.DateField()
    contact = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - {self.get_position_display()}"
