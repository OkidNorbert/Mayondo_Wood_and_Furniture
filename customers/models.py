from django.db import models


class Customer(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def total_orders(self):
        return self.order_set.count()
    
    @property
    def total_spent(self):
        return sum(order.total_amount for order in self.order_set.filter(status='Completed'))
