from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Customer


class CustomerModelTest(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(
            name="John Doe",
            contact="1234567890",
            email="john@example.com",
            address="123 Main St"
        )

    def test_customer_creation(self):
        self.assertEqual(self.customer.name, "John Doe")
        self.assertEqual(self.customer.contact, "1234567890")
        self.assertEqual(self.customer.email, "john@example.com")
        self.assertEqual(self.customer.address, "123 Main St")

    def test_customer_string_representation(self):
        self.assertEqual(str(self.customer), "John Doe")


class CustomerViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.customer = Customer.objects.create(
            name="Test Customer",
            contact="1234567890",
            email="test@example.com",
            address="Test Address"
        )

    def test_customer_list_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Customer")

    def test_customer_detail_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers:detail', args=[self.customer.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Customer")

    def test_customer_create_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers:create'))
        self.assertEqual(response.status_code, 200)

    def test_customer_update_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers:update', args=[self.customer.pk]))
        self.assertEqual(response.status_code, 200)

    def test_customer_delete_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('customers:delete', args=[self.customer.pk]))
        self.assertEqual(response.status_code, 200)
