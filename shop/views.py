from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Product, Order


def index(request):
    """Display products with search and pagination."""
    products = Product.objects.all()

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(title__icontains=search_query)

    # Pagination
    paginator = Paginator(products, 4)  # 4 products per page
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)

    context = {
        'products': products,
        'search_query': search_query,
    }
    return render(request, 'shop/index.html', context)


def product_detail(request, product_id):
    """Display product details."""
    product = Product.objects.get(id=product_id)
    
    # Calculate discount percentage
    discount_percent = 0
    if product.discount_price > 0 and product.price > 0:
        discount_percent = int(((product.price - product.discount_price) / product.price) * 100)
    
    context = {
        'product': product,
        'discount_percent': discount_percent
    }
    return render(request, 'shop/detail.html', context)


def checkout(request):
    """Handle checkout and order processing."""
    if request.method == 'POST':
        items = request.POST.get('items', '')
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zipcode = request.POST.get('zipcode', '')
        total = request.POST.get('total', 0)

        # Create and save order
        order = Order(
            items=items,
            name=name,
            email=email,
            address=address,
            city=city,
            state=state,
            zipcode=zipcode,
            total=float(total)
        )
        order.save()

    return render(request, 'shop/checkout.html')
