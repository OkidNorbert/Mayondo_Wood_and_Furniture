from django import forms
from .models import Order, OrderItem
from customers.models import Customer
from products.models import Product


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'status', 'transport_provided', 'payment_type', 'sales_agent', 'notes']
        widgets = {
            'customer': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'transport_provided': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'payment_type': forms.Select(attrs={'class': 'form-control'}),
            'sales_agent': forms.TextInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Auto-fill sales agent name based on logged-in user
        if user and not self.instance.pk:  # Only for new orders
            if user.is_superuser:
                self.fields['sales_agent'].initial = 'Admin'
            elif user.is_staff:
                self.fields['sales_agent'].initial = f'Manager ({user.get_full_name() or user.username})'
            else:
                self.fields['sales_agent'].initial = f'Agent ({user.get_full_name() or user.username})'


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity', 'unit_price']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control product-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control quantity'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control unit-price', 'step': '0.01'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Update product choices to include price data
        products = Product.objects.all()
        choices = [('', 'Select a product')]
        for product in products:
            choices.append((product.id, f"{product.name} - UGX {product.unit_price:,.0f}"))
        
        self.fields['product'].choices = choices
        
        # Set initial unit price if product is selected
        if 'product' in self.initial and self.initial['product']:
            try:
                product = Product.objects.get(id=self.initial['product'])
                self.fields['unit_price'].initial = product.unit_price
            except Product.DoesNotExist:
                pass


OrderItemFormSet = forms.inlineformset_factory(
    Order, OrderItem, form=OrderItemForm, extra=1, can_delete=True
)
