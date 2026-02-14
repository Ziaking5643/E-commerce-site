from django.db import models


class Product(models.Model):
    """Product model for the e-commerce store."""
    title = models.CharField(max_length=200)
    price = models.FloatField()
    discount_price = models.FloatField(default=0)
    category = models.CharField(max_length=200)
    description = models.TextField()
    image = models.CharField(max_length=300)  # URL to image
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Order(models.Model):
    """Order model to store customer orders."""
    items = models.TextField()  # JSON string of items
    name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=200)
    state = models.CharField(max_length=200)
    zipcode = models.CharField(max_length=200)
    total = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Order {self.id} - {self.name}"
