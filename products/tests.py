from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Product


class ProductModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Test Chair",
            category="chairs",
            description="A test chair",
            unit_price=99.99,
            stock_quantity=10
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Chair")
        self.assertEqual(self.product.category, "chairs")
        self.assertEqual(self.product.unit_price, 99.99)
        self.assertEqual(self.product.stock_quantity, 10)

    def test_product_string_representation(self):
        self.assertEqual(str(self.product), "Test Chair")

    def test_is_low_stock_property(self):
        self.assertFalse(self.product.is_low_stock)
        
        # Test low stock
        self.product.stock_quantity = 5
        self.assertTrue(self.product.is_low_stock)


class ProductViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # Make user a manager (staff) to access product views
        self.user.is_staff = True
        self.user.save()
        self.product = Product.objects.create(
            name="Test Product",
            category="chairs",
            unit_price=50.00,
            stock_quantity=5
        )

    def test_product_list_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('products:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Product")

    def test_product_detail_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('products:detail', args=[self.product.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Product")

    def test_product_create_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('products:create'))
        self.assertEqual(response.status_code, 200)

    def test_product_update_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('products:update', args=[self.product.pk]))
        self.assertEqual(response.status_code, 200)

    def test_product_delete_view(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('products:delete', args=[self.product.pk]))
        self.assertEqual(response.status_code, 200)
