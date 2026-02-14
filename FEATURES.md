# Feature Guide - E-Commerce Site

## Complete Feature Overview

### 🏠 Home Page (Product Listing)

**URL**: `/`

**Features**:
- Display all products in responsive grid (4 per page)
- Search bar at the top for product filtering
- Product cards showing:
  - Product image
  - Title and category
  - Brief description (truncated)
  - Original and discount prices
  - "View Details" button
  - "Add to Cart" button
- Pagination controls (First, Previous, Next, Last)
- Clean Bootstrap design with hover effects

**Code Files**:
- `shop/views.py` - `index()` function
- `shop/templates/shop/index.html` - HTML template
- `shop/static/shop/style.css` - Styling

---

### 🔍 Search Functionality

**How it works**:
1. User types in search box
2. Form submits with `?search=query` parameter
3. Products filtered by title (case-insensitive)
4. Results displayed on same page
5. Clear button to reset search

**Implementation**:
```python
# In views.py
search_query = request.GET.get('search', '')
if search_query:
    products = products.filter(title__icontains=search_query)
```

**Features**:
- Real-time filtering
- Works with partial matches
- Non-destructive (can clear anytime)
- Maintains pagination with search

---

### 📄 Product Detail Page

**URL**: `/product/<id>/`

**Features**:
- Large product image
- Full product details:
  - Title
  - Category
  - Full description
  - Original price (if discounted)
  - Discounted price (highlighted in red)
  - Discount percentage (calculated automatically)
- "Add to Cart" button (large)
- "Continue Shopping" button
- Professional layout with two-column design

**Code Files**:
- `shop/views.py` - `product_detail()` function
- `shop/templates/shop/detail.html` - HTML template

---

### 🛒 Shopping Cart

**How it works**:
1. User clicks "Add to Cart"
2. Item saved to browser's `localStorage`
3. Cart count updates in navbar
4. Multiple clicks increase quantity
5. Cart persists across page refreshes

**Features**:
- Client-side storage (no backend needed)
- Cart count badge shows number of items
- Click cart button to see popover
- Popover shows:
  - All items with quantities
  - Individual prices
  - Total amount
  - "Checkout" link

**Implementation**:
```javascript
// In cart.js
localStorage.setItem('cart', JSON.stringify(cart));
```

**Data Structure**:
```javascript
{
  "productId": [quantity, "Product Name", totalPrice],
  "1": [2, "Wireless Headphones", 119.98],
  "2": [1, "USB-C Cable", 14.99]
}
```

---

### 💳 Checkout Page

**URL**: `/checkout/`

**Features**:
- Left side:
  - Cart review with all items
  - Item quantities and prices
  - Grand total displayed
- Right side:
  - Shipping details form:
    - Full name
    - Email address
    - Street address
    - City
    - State
    - Zip code
  - "Place Order" button
  - "Cancel" button

**Form Validation**:
- All fields are required
- Email format validation
- Client-side: checks if cart is empty
- Server-side: creates Order in database

**After Checkout**:
- Order saved to database
- Cart remains in localStorage
- User can make another purchase

**Code Files**:
- `shop/views.py` - `checkout()` function
- `shop/templates/shop/checkout.html` - HTML template
- `shop/static/shop/cart.js` - Cart loading logic

---

### 👨‍💼 Admin Panel

**URL**: `/admin/`

**Credentials** (default):
- Username: `admin`
- Password: `admin123`

**Product Management**:
- View all products
- Add new products:
  - Title
  - Price
  - Discount price
  - Category
  - Description
  - Image URL
- Edit existing products
- Delete products
- Search products
- Filter by category
- Sort by creation date

**Order Management**:
- View all orders with customer info
- See order details:
  - Customer name and email
  - Shipping address
  - Items ordered (JSON)
  - Total amount
  - Order date
- Search orders by name or email
- Filter by creation date
- Readonly timestamps

**Code Files**:
- `shop/admin.py` - Admin configuration
- `shop/models.py` - Product and Order models

---

### 📱 Responsive Design

**Breakpoints**:
- Desktop (1200px+): Full layout
- Tablet (768px-1199px): Adjusted grid
- Mobile (< 768px): Single column, touch-optimized buttons

**Mobile Features**:
- Stack product cards vertically
- Full-width buttons
- Touch-friendly popover
- Responsive navigation
- Readable text sizes
- Proper spacing

---

### 🎨 Styling & Themes

**Color Scheme**:
```css
--primary-color: #007bff    /* Blue */
--danger-color: #dc3545     /* Red */
--success-color: #28a745    /* Green */
--warning-color: #ffc107    /* Yellow */
--dark-color: #343a40       /* Dark Gray */
--light-color: #f8f9fa      /* Light Gray */
```

**Components**:
- Bootstrap 4.5 framework
- Custom CSS (700+ lines)
- Professional shadows and transitions
- Hover effects on cards
- Animated buttons
- Clean typography

---

### 🔄 Pagination

**Features**:
- 4 products per page (configurable)
- Shows current page number
- Navigation buttons:
  - First page
  - Previous page
  - Next page
  - Last page
- Maintains search query across pages
- Disabled when not applicable

**Configuration**:
```python
# In views.py, line 18
paginator = Paginator(products, 4)  # Change 4 to show different per page
```

---

## Database Operations

### Creating Orders

**Process**:
1. User submits checkout form
2. View extracts form data
3. Creates Order object
4. Saves to database
5. Data persists in `Order` table

**Sample Order**:
```python
Order(
    items='{"1": [2, "Headphones", 119.98]}',
    name='John Doe',
    email='john@example.com',
    address='123 Main St',
    city='New York',
    state='NY',
    zipcode='10001',
    total=119.98
)
```

### Querying Products

**In Admin**:
- Search by product title
- Filter by category
- Sort by date added

**In Code**:
```python
# Get all products
Product.objects.all()

# Search products
Product.objects.filter(title__icontains='wireless')

# Filter by category
Product.objects.filter(category='Electronics')

# Get single product
Product.objects.get(id=1)
```

---

## JavaScript Functionality

### cart.js Features

**Functions**:
- `getCart()` - Retrieve cart from localStorage
- `saveCart()` - Save cart to localStorage
- `updateCartCount()` - Update navbar badge
- `displayCartPopover()` - Generate cart popover HTML
- `displayCheckoutCart()` - Show cart on checkout page

**Events**:
- "Add to Cart" button click
- Cart button click to show/hide popover
- Form submission (checkout)

---

## API Endpoints Summary

| Method | Endpoint | Purpose | Returns |
|--------|----------|---------|---------|
| GET | `/` | List products | HTML page |
| GET | `/product/<id>/` | Product details | HTML page |
| GET | `/checkout/` | Checkout form | HTML page |
| POST | `/checkout/` | Process order | Saves to DB |
| GET | `/admin/` | Admin login | Admin interface |

---

## File Relationships

```
Request Flow:
URL (urls.py) → View (views.py) → Model (models.py) → Template (*.html)
                                        ↓
                                    Database
                                    (SQLite)

Static Assets:
Templates → style.css (styling)
         → cart.js (functionality)
         → Bootstrap CDN (framework)
         → jQuery CDN (utilities)
```

---

## Performance Considerations

**Implemented**:
- ✓ Pagination (4 items per page)
- ✓ Efficient database queries
- ✓ Static file caching (CSS, JS)
- ✓ Image URLs (no file uploads)

**Future Optimizations**:
- Database indexing
- Query optimization
- Image CDN
- Database connection pooling
- Caching layer

---

## Security Features

**Implemented**:
- ✓ CSRF token on forms
- ✓ Django security middleware
- ✓ Admin authentication
- ✓ Input validation

**Production Considerations**:
- Change `DEBUG = False`
- Update `SECRET_KEY`
- Use HTTPS
- Implement CORS if needed
- Add rate limiting
- Use environment variables

---

## Testing Coverage

**Test Files**: `shop/tests.py`

**Tests Included**:
- Product model creation
- Product string representation
- Order model creation
- Index view functionality
- Product detail view
- Checkout view
- Search functionality

**Run Tests**:
```bash
python manage.py test                    # All tests
python manage.py test -v 2               # Verbose output
python manage.py test shop.tests.ProductModelTest  # Specific test
```

---

## Extension Ideas

**Features to Add**:
1. **User Accounts**
   - User registration
   - Order history
   - Saved addresses

2. **Payment Integration**
   - Stripe integration
   - PayPal support
   - Order confirmation emails

3. **Inventory Management**
   - Stock tracking
   - Out of stock handling
   - Low stock alerts

4. **Advanced Search**
   - Filters (price, category, rating)
   - Sorting options
   - Product recommendations

5. **Reviews & Ratings**
   - Customer reviews
   - Product ratings
   - Review moderation

6. **Email Notifications**
   - Order confirmation
   - Shipping updates
   - Marketing emails

---

## Customization Examples

### Change Products Per Page
**File**: `shop/views.py` line 18
```python
paginator = Paginator(products, 8)  # Show 8 instead of 4
```

### Add New Product Field
1. Edit `shop/models.py`:
```python
sku = models.CharField(max_length=50, unique=True)
```

2. Create migration:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Update templates

### Change Site Colors
**File**: `shop/static/shop/style.css` lines 5-11
```css
:root {
    --primary-color: #ff5722;  /* Change colors */
    --warning-color: #4caf50;
}
```

---

## Troubleshooting Features

**If cart doesn't work**:
- Check browser console for errors
- Verify localStorage is enabled
- Clear browser cache and try again

**If checkout fails**:
- Check all form fields are filled
- Verify database is migrated
- Check Django logs

**If styles not applied**:
- Run `python manage.py collectstatic`
- Clear browser cache
- Check CSS file path

---

This guide covers all features and how to use them. See README.md for more detailed documentation!
