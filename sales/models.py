from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from customers.models import Customer
from products.models import Product


class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    
    PAYMENT_TYPE_CHOICES = [
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('bank_overdraft', 'Bank Overdraft'),
        ('bank_transfer', 'Bank Transfer'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    transport_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    transport_provided = models.BooleanField(default=False)
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES, default='cash')
    sales_agent = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    last_modified = models.DateTimeField(auto_now=True, help_text="Last time this order was modified")
    
    class Meta:
        ordering = ['-order_date']
    
    def __str__(self):
        return f"Order #{self.id} - {self.customer.name}"
    
    def calculate_total(self):
        # Calculate subtotal from order items
        self.subtotal = sum(item.subtotal for item in self.orderitem_set.all())
        
        # Calculate transport charge (5% if transport is provided)
        if self.transport_provided:
            self.transport_charge = self.subtotal * Decimal('0.05')
        else:
            self.transport_charge = Decimal('0.00')
        
        # Calculate total amount
        self.total_amount = self.subtotal + self.transport_charge
        self.save()
        return self.total_amount


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        unique_together = ['order', 'product']
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        self.subtotal = self.quantity * self.unit_price
        super().save(*args, **kwargs)
        self.order.calculate_total()
