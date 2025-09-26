from django import forms
from .models import Supplier, Purchase, PurchaseItem


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'contact', 'email', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['supplier', 'notes']
        widgets = {
            'supplier': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class PurchaseItemForm(forms.ModelForm):
    QUALITY_CHOICES = [
        ('', 'Select Quality'),
        ('premium', 'Premium'),
        ('standard', 'Standard'),
        ('economy', 'Economy'),
        ('low_grade', 'Low Grade'),
    ]
    
    quality = forms.ChoiceField(
        choices=QUALITY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    
    class Meta:
        model = PurchaseItem
        fields = ['product_name', 'quantity', 'unit_cost', 'quality', 'notes']
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'unit_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.TextInput(attrs={'class': 'form-control'}),
        }


PurchaseItemFormSet = forms.inlineformset_factory(
    Purchase, PurchaseItem, form=PurchaseItemForm, extra=1, can_delete=True
)
