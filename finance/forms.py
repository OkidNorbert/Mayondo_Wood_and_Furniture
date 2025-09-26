from django import forms
from .models import Expense, Report


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['type', 'amount', 'date', 'description']
        widgets = {
            'type': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['month', 'year', 'total_sales', 'total_expenses']
        widgets = {
            'month': forms.Select(attrs={'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_sales': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'total_expenses': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }
