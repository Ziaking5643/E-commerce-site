# E-Commerce Site - Quick Reference Guide

## Quick Start (Windows)

```bash
# Navigate to project
cd e:\django\ecommerce

# Run the setup script
run.bat
```

This will:
✓ Create virtual environment
✓ Install Django
✓ Setup database
✓ Create admin account (admin/admin123)
✓ Load 5 sample products
✓ Start development server

## Quick Start (macOS/Linux)

```bash
# Navigate to project
cd ~/django/ecommerce

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data (optional)
python manage.py shell < load_products.py

# Start server
python manage.py runserver
```

## Project URLs

| URL | Purpose |
|-----|---------|
| http://localhost:8000 | Home page (product listing) |
| http://localhost:8000/admin | Admin panel |
| http://localhost:8000/product/1 | Product detail |
| http://localhost:8000/checkout | Checkout |

## Key Files

```
ecommerce/
├── manage.py                  # Django management
├── requirements.txt           # Dependencies
├── run.bat                    # Windows startup script
├── README.md                  # Full documentation
│
├── ecommerce/
│   ├── settings.py           # Django configuration
│   ├── urls.py               # Project routing
│   ├── wsgi.py               # WSGI config
│   └── asgi.py               # ASGI config
│
└── shop/
    ├── models.py             # Database models
    ├── views.py              # View functions
    ├── urls.py               # App routing
    ├── admin.py              # Admin config
    ├── tests.py              # Unit tests
    │
    ├── static/shop/
    │   ├── style.css         # Styling
    │   └── cart.js           # Cart functionality
    │
    └── templates/shop/
        ├── base.html         # Base template
        ├── index.html        # Product listing
        ├── detail.html       # Product detail
        └── checkout.html     # Checkout form
```

## Core Features

### 1. Product Listing
- ✓ Display all products
- ✓ 4 products per page
- ✓ Responsive grid layout
- ✓ Click to view details

### 2. Search
- ✓ Real-time search by title
- ✓ Case-insensitive
- ✓ Clear button

### 3. Shopping Cart
- ✓ Client-side (localStorage)
- ✓ Add to cart
- ✓ Cart count badge
- ✓ Cart popover with items
- ✓ Checkout button

### 4. Checkout
- ✓ Display cart items
- ✓ Customer form
- ✓ Address details
- ✓ Total calculation
- ✓ Order submission

### 5. Admin Panel
- ✓ Manage products
- ✓ View orders
- ✓ Search and filter
- ✓ Edit/delete items

## Database Schema

### Product Table
```
id (PK)
title (CharField)
price (FloatField)
discount_price (FloatField)
category (CharField)
description (TextField)
image (CharField) - URL
created_at (DateTimeField)
```

### Order Table
```
id (PK)
items (TextField) - JSON
name (CharField)
email (CharField)
address (CharField)
city (CharField)
state (CharField)
zipcode (CharField)
total (FloatField)
created_at (DateTimeField)
```

## Customization Examples

### Change Products Per Page
In `shop/views.py` line 18:
```python
paginator = Paginator(products, 6)  # Change 4 to 6
```

### Add Product Field
1. Edit `shop/models.py`:
```python
class Product(models.Model):
    # ... existing fields ...
    sku = models.CharField(max_length=50, unique=True)  # New field
```

2. Create migration:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Update templates and admin

### Modify Styling
Edit `shop/static/shop/style.css`:
```css
:root {
    --primary-color: #007bff;      /* Change main color */
    --warning-color: #ffc107;      /* Change button color */
}
```

## Running Tests

```bash
# Run all tests
python manage.py test

# Run specific test class
python manage.py test shop.tests.ProductModelTest

# Run with verbosity
python manage.py test -v 2

# Run with coverage
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Generate HTML report
```

## Troubleshooting

### Issue: Static files not loading (CSS/JS not working)
```bash
python manage.py collectstatic --noinput
```

### Issue: Database errors
```bash
python manage.py migrate
```

### Issue: "Port already in use"
```bash
python manage.py runserver 8001
# Or use different port: 8002, 8003, etc.
```

### Issue: Admin login not working
```bash
python manage.py createsuperuser
```

## Common Commands

```bash
# Start development server
python manage.py runserver

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic

# Create empty migration
python manage.py makemigrations --empty shop --name description
```

## Development Workflow

1. **Start server**: `python manage.py runserver`
2. **Visit site**: http://localhost:8000
3. **Admin panel**: http://localhost:8000/admin
4. **Add products**: Through admin panel
5. **Test features**: Browse, search, add to cart, checkout
6. **View orders**: In admin panel

## Performance Tips

- Cache static files in production
- Use CDN for images
- Optimize database queries
- Use database indexing for frequently searched fields
- Implement pagination (already done)

## Security Notes

⚠️ **Development Only Settings:**
- `DEBUG = True` (should be False in production)
- `SECRET_KEY` needs to be changed for production
- Database is SQLite (use PostgreSQL for production)

## Next Steps

1. ✓ Install and run the application
2. ✓ Add sample products via admin
3. ✓ Test shopping cart functionality
4. ✓ Process test orders
5. Consider: User authentication, payment gateway, email notifications

## Support Files

- **README.md**: Full documentation
- **requirements.txt**: Python dependencies
- **run.bat**: Automated setup (Windows)

---

Happy shopping! 🛍️
