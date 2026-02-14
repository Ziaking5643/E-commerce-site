from django.test import TestCase
from django.urls import reverse
from .models import Product, Order


class ProductModelTest(TestCase):
    """Test cases for Product model."""

    def setUp(self):
        self.product = Product.objects.create(
            title='Test Product',
            price=99.99,
            discount_price=79.99,
            category='Electronics',
            description='This is a test product',
            image='https://via.placeholder.com/300'
        )

    def test_product_creation(self):
        """Test that a product can be created."""
        self.assertEqual(self.product.title, 'Test Product')
        self.assertEqual(self.product.price, 99.99)

    def test_product_str(self):
        """Test string representation of product."""
        self.assertEqual(str(self.product), 'Test Product')


class OrderModelTest(TestCase):
    """Test cases for Order model."""

    def setUp(self):
        self.order = Order.objects.create(
            items='{"1": [1, "Test Product", 99.99]}',
            name='John Doe',
            email='john@example.com',
            address='123 Main St',
            city='New York',
            state='NY',
            zipcode='10001',
            total=99.99
        )

    def test_order_creation(self):
        """Test that an order can be created."""
        self.assertEqual(self.order.name, 'John Doe')
        self.assertEqual(self.order.email, 'john@example.com')


class ShopViewsTest(TestCase):
    """Test cases for shop views."""

    def setUp(self):
        self.product = Product.objects.create(
            title='Test Product',
            price=99.99,
            category='Test',
            description='Test description',
            image='https://via.placeholder.com/300'
        )

    def test_index_view(self):
        """Test the index view."""
        response = self.client.get(reverse('shop:index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/index.html')

    def test_product_detail_view(self):
        """Test the product detail view."""
        response = self.client.get(reverse('shop:product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/detail.html')

    def test_checkout_view(self):
        """Test the checkout view."""
        response = self.client.get(reverse('shop:checkout'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/checkout.html')

    def test_search_products(self):
        """Test product search functionality."""
        response = self.client.get(reverse('shop:index'), {'search': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.product, response.context['products'])
