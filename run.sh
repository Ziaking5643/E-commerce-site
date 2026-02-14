#!/bin/bash
# Quick Start Script for E-Commerce Site (macOS/Linux)

echo ""
echo "========================================"
echo "   E-Commerce Site - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✓ Python 3 found"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Run migrations
echo "🗄️  Running migrations..."
python manage.py migrate

# Create superuser
echo ""
echo "👤 Creating admin user..."
python manage.py shell << EOF
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("✓ Admin user created: admin / admin123")
else:
    print("→ Admin user already exists")
EOF

# Load sample products
echo ""
echo "🛍️  Loading sample products..."
python manage.py shell < load_products.py

echo ""
echo "========================================"
echo "     Setup Complete!"
echo "========================================"
echo ""
echo "Admin Panel: http://localhost:8000/admin"
echo "Username: admin"
echo "Password: admin123"
echo ""
echo "Starting development server..."
echo "Press Ctrl+C to stop the server"
echo ""

python manage.py runserver
