@echo off
REM Quick Start Script for E-Commerce Site

echo.
echo ========================================
echo     E-Commerce Site - Quick Start
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Run migrations
echo Running migrations...
python manage.py migrate

REM Create sample data
echo.
echo Creating admin user...
python manage.py shell << EOF
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Admin user created: admin / admin123")
else:
    print("Admin user already exists")

from shop.models import Product
if Product.objects.count() == 0:
    products = [
        {
            'title': 'Wireless Headphones',
            'price': 79.99,
            'discount_price': 59.99,
            'category': 'Electronics',
            'description': 'High-quality wireless headphones with noise cancellation',
            'image': 'https://via.placeholder.com/300x300?text=Headphones'
        },
        {
            'title': 'USB-C Cable',
            'price': 19.99,
            'discount_price': 14.99,
            'category': 'Accessories',
            'description': 'Durable USB-C charging and data cable',
            'image': 'https://via.placeholder.com/300x300?text=USB-C+Cable'
        },
        {
            'title': 'Phone Case',
            'price': 29.99,
            'discount_price': 0,
            'category': 'Accessories',
            'description': 'Protective phone case with premium materials',
            'image': 'https://via.placeholder.com/300x300?text=Phone+Case'
        },
        {
            'title': 'Mechanical Keyboard',
            'price': 149.99,
            'discount_price': 129.99,
            'category': 'Electronics',
            'description': 'RGB mechanical keyboard for gaming and typing',
            'image': 'https://via.placeholder.com/300x300?text=Keyboard'
        },
        {
            'title': 'Portable Speaker',
            'price': 59.99,
            'discount_price': 44.99,
            'category': 'Electronics',
            'description': 'Waterproof Bluetooth speaker with excellent sound',
            'image': 'https://via.placeholder.com/300x300?text=Speaker'
        },
    ]
    for product_data in products:
        Product.objects.create(**product_data)
    print(f"Created {len(products)} sample products")
else:
    print("Products already exist")
EOF

echo.
echo ========================================
echo     Setup Complete!
echo ========================================
echo.
echo Admin Panel: http://localhost:8000/admin
echo Username: admin
echo Password: admin123
echo.
echo Starting development server...
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver
