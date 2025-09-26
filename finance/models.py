from django.db import models
from django.core.validators import MinValueValidator


class Expense(models.Model):
    TYPE_CHOICES = [
        ('rent', 'Rent'),
        ('utilities', 'Utilities'),
        ('materials', 'Materials'),
        ('equipment', 'Equipment'),
        ('marketing', 'Marketing'),
        ('transportation', 'Transportation'),
        ('maintenance', 'Maintenance'),
        ('other', 'Other'),
    ]
    
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    date = models.DateField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.get_type_display()} - ${self.amount}"


class Report(models.Model):
    month = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 13)])
    year = models.PositiveIntegerField()
    total_sales = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_expenses = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_profit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['month', 'year']
        ordering = ['-year', '-month']
    
    def __str__(self):
        return f"Report - {self.month}/{self.year}"
    
    def save(self, *args, **kwargs):
        self.net_profit = self.total_sales - self.total_expenses
        super().save(*args, **kwargs)
