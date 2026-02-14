from shop.models import Product

# Sample products data
products_data = [
    {
        'title': 'Wireless Headphones',
        'price': 79.99,
        'discount_price': 59.99,
        'category': 'Electronics',
        'description': 'High-quality wireless headphones with noise cancellation, 30-hour battery life, and premium comfort padding.',
        'image': 'https://via.placeholder.com/300x300?text=Wireless+Headphones'
    },
    {
        'title': 'USB-C Cable',
        'price': 19.99,
        'discount_price': 14.99,
        'category': 'Accessories',
        'description': 'Durable USB-C charging and data cable with fast charging support. Works with all USB-C devices.',
        'image': 'https://via.placeholder.com/300x300?text=USB-C+Cable'
    },
    {
        'title': 'Phone Case',
        'price': 29.99,
        'discount_price': 0,
        'category': 'Accessories',
        'description': 'Protective phone case with premium materials, shock absorption, and elegant design. Available in multiple colors.',
        'image': 'https://via.placeholder.com/300x300?text=Phone+Case'
    },
    {
        'title': 'Mechanical Keyboard',
        'price': 149.99,
        'discount_price': 129.99,
        'category': 'Electronics',
        'description': 'RGB mechanical keyboard for gaming and typing with custom switches, programmable keys, and aluminum frame.',
        'image': 'https://via.placeholder.com/300x300?text=Mechanical+Keyboard'
    },
    {
        'title': 'Portable Speaker',
        'price': 59.99,
        'discount_price': 44.99,
        'category': 'Electronics',
        'description': 'Waterproof Bluetooth speaker with excellent sound quality, 12-hour battery life, and rugged design.',
        'image': 'https://via.placeholder.com/300x300?text=Portable+Speaker'
    },
    {
        'title': 'Screen Protector',
        'price': 12.99,
        'discount_price': 9.99,
        'category': 'Accessories',
        'description': 'Tempered glass screen protector with easy installation and 9H hardness rating. Pack of 2.',
        'image': 'https://via.placeholder.com/300x300?text=Screen+Protector'
    },
    {
        'title': 'Laptop Stand',
        'price': 39.99,
        'discount_price': 29.99,
        'category': 'Accessories',
        'description': 'Adjustable aluminum laptop stand for improved posture and cooling. Fits laptops up to 17 inches.',
        'image': 'https://via.placeholder.com/300x300?text=Laptop+Stand'
    },
    {
        'title': 'Webcam HD',
        'price': 89.99,
        'discount_price': 69.99,
        'category': 'Electronics',
        'description': '1080p HD webcam with auto-focus, built-in microphone, and universal compatibility with computers.',
        'image': 'https://via.placeholder.com/300x300?text=Webcam+HD'
    },
]

# Create products
print("Loading sample products...")
for product_data in products_data:
    product, created = Product.objects.get_or_create(
        title=product_data['title'],
        defaults=product_data
    )
    if created:
        print(f"✓ Created: {product.title}")
    else:
        print(f"→ Already exists: {product.title}")

print(f"\nTotal products in database: {Product.objects.count()}")
print("Sample products loaded successfully!")
