from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from products.models import Product
from customers.models import Customer
from sales.models import Order
from finance.models import Expense


class DashboardViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        # Create test data
        self.customer = Customer.objects.create(
            name="Test Customer",
            contact="1234567890",
            address="Test Address"
        )
        
        self.product = Product.objects.create(
            name="Test Product",
            category="chairs",
            unit_price=100.00,
            stock_quantity=10
        )
        
        self.order = Order.objects.create(
            customer=self.customer,
            status='Completed',
            total_amount=100.00
        )
        
        self.expense = Expense.objects.create(
            type="rent",
            amount=50.00,
            date="2024-01-01"
        )

    def test_dashboard_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('dashboard:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dashboard")

    def test_dashboard_context_data(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('dashboard:home'))
        
        # Check if context variables are present
        self.assertIn('total_sales', response.context)
        self.assertIn('total_expenses', response.context)
        self.assertIn('net_profit', response.context)
        self.assertIn('total_products', response.context)
        self.assertIn('total_customers', response.context)
        self.assertIn('total_employees', response.context)
        self.assertIn('pending_orders', response.context)
