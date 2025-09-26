from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('chairs', 'Chairs'),
        ('tables', 'Tables'),
        ('beds', 'Beds'),
        ('cabinets', 'Cabinets'),
        ('sofas', 'Sofas'),
        ('desks', 'Desks'),
        ('shelves', 'Shelves'),
        ('other', 'Other'),
    ]
    
    QUALITY_CHOICES = [
        ('premium', 'Premium'),
        ('standard', 'Standard'),
        ('economy', 'Economy'),
    ]
    
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, help_text="Cost price from supplier")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Selling price to customer")
    stock_quantity = models.PositiveIntegerField(default=0)
    quality = models.CharField(max_length=20, choices=QUALITY_CHOICES, default='standard')
    color = models.CharField(max_length=50, blank=True, help_text="Optional color specification")
    measurements = models.CharField(max_length=100, blank=True, help_text="Optional measurements (e.g., 120x80x40 cm)")
    supplier_name = models.CharField(max_length=200, blank=True, help_text="Primary supplier for this product")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def is_low_stock(self):
        return self.stock_quantity < 10
    
    @property
    def profit_margin(self):
        """Calculate profit margin percentage"""
        if self.cost_price > 0:
            return ((self.unit_price - self.cost_price) / self.cost_price) * 100
        return 0
