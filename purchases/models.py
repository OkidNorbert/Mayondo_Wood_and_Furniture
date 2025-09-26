from django.db import models


class Supplier(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Purchase(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    purchase_date = models.DateTimeField(auto_now_add=True)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-purchase_date']
    
    def __str__(self):
        return f"Purchase #{self.id} - {self.supplier.name}"
    
    def calculate_total(self):
        """Calculate total cost from purchase items"""
        self.total_cost = sum(item.subtotal for item in self.purchaseitem_set.all())
        self.save()
        return self.total_cost


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200, help_text="Name of the product purchased")
    quantity = models.PositiveIntegerField()
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    quality = models.CharField(max_length=20, blank=True, help_text="Quality of the purchased item")
    notes = models.TextField(blank=True)
    
    class Meta:
        unique_together = ['purchase', 'product_name']
    
    def __str__(self):
        return f"{self.product_name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        self.subtotal = self.quantity * self.unit_cost
        super().save(*args, **kwargs)
        self.purchase.calculate_total()
