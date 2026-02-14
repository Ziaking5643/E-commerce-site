# E-Commerce Site - Architecture & Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER BROWSER                              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────────────────────┐  ┌──────────────────────────┐  │
│  │  HTML Templates        │  │  localStorage (Cart)     │  │
│  │  - index.html          │  │  {                       │  │
│  │  - detail.html         │  │    "1": [2, "Item", 50]  │  │
│  │  - checkout.html       │  │  }                       │  │
│  └────────────────────────┘  └──────────────────────────┘  │
│                                                              │
│  ┌────────────────────────┐  ┌──────────────────────────┐  │
│  │  CSS Styling           │  │  JavaScript              │  │
│  │  (Bootstrap + custom)  │  │  - cart.js               │  │
│  └────────────────────────┘  └──────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
                            ↕
         HTTP Requests & Responses (AJAX)
                            ↕
┌─────────────────────────────────────────────────────────────┐
│               DJANGO WEB SERVER                              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  URL Router (urls.py)                                  │ │
│  │  / → index                                             │ │
│  │  /product/<id>/ → product_detail                      │ │
│  │  /checkout/ → checkout                                 │ │
│  └────────────────────────────────────────────────────────┘ │
│                            ↓                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  View Functions (views.py)                             │ │
│  │  - index()           - product_detail()                │ │
│  │  - checkout()                                          │ │
│  └────────────────────────────────────────────────────────┘ │
│                            ↓                                 │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  ORM Models (models.py)                                │ │
│  │  - Product                                             │ │
│  │  - Order                                               │ │
│  └────────────────────────────────────────────────────────┘ │
│                            ↓                                 │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                 SQLite DATABASE                              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────┐  ┌──────────────────────────┐ │
│  │  Products Table         │  │  Orders Table            │ │
│  │  - id                   │  │  - id                    │ │
│  │  - title                │  │  - items (JSON)          │ │
│  │  - price                │  │  - name                  │ │
│  │  - discount_price       │  │  - email                 │ │
│  │  - category             │  │  - address               │ │
│  │  - description          │  │  - city                  │ │
│  │  - image                │  │  - state                 │ │
│  │  - created_at           │  │  - zipcode               │ │
│  │                         │  │  - total                 │ │
│  │                         │  │  - created_at            │ │
│  └─────────────────────────┘  └──────────────────────────┘ │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## User Journey Flow

```
┌─────────────┐
│   VISITOR   │
└──────┬──────┘
       │
       ↓
   ┌───────────────────┐
   │  BROWSE PRODUCTS  │   ← Display all products
   │  (Index Page)     │      Search bar
   └────────┬──────────┘      Pagination
            │
            ├─────→  View Details → See full product info
            │                        Add to Cart
            │
            ├─────→  Search → Filter products by name
            │
            └─────→  Pagination → Browse other pages
                                  ↓
       ┌────────────────────────────────────┐
       │   SHOPPING CART (localStorage)     │
       │   - Add items                      │
       │   - View cart items                │
       │   - See total                      │
       └────────────────┬───────────────────┘
                        │
                        ↓
       ┌────────────────────────────────────┐
       │   CHECKOUT                         │
       │   - Review items                   │
       │   - Enter shipping details         │
       │   - Confirm order                  │
       └────────────────┬───────────────────┘
                        │
                        ↓
       ┌────────────────────────────────────┐
       │   ORDER PLACED ✓                   │
       │   - Saved to database              │
       │   - Viewable in admin              │
       └────────────────────────────────────┘
```

---

## File Request/Response Flow

```
USER REQUEST
    │
    ↓
┌──────────────────────────────────────────┐
│  Django URL Router (ecommerce/urls.py)   │
│  - Matches request URL pattern           │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  Shop URL Router (shop/urls.py)          │
│  - '/' → shop:index                      │
│  - 'product/<id>/' → shop:product_detail │
│  - 'checkout/' → shop:checkout           │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  View Function (shop/views.py)           │
│  - Fetch data from models                │
│  - Process form data                     │
│  - Prepare context                       │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  ORM Query (Models)                      │
│  - Product.objects.all()                 │
│  - Order.objects.create()                │
│  - Query Database                        │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  SQLite Database                         │
│  - Execute SQL                           │
│  - Return Results                        │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  Django Template Renderer                │
│  - Load template file                    │
│  - Insert context data                   │
│  - Generate HTML                         │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  HTTP Response                           │
│  - HTML content                          │
│  - Status 200 OK                         │
└──────────────┬───────────────────────────┘
               │
               ↓
┌──────────────────────────────────────────┐
│  Browser Renders Page                    │
│  - Parse HTML                            │
│  - Load CSS (style.css)                  │
│  - Load JS (cart.js)                     │
│  - Display to User                       │
└──────────────────────────────────────────┘
```

---

## Database Schema Diagram

```
┌─────────────────────────────────────────┐
│            PRODUCTS TABLE               │
├─────────────────────────────────────────┤
│ PK  id                  INT AUTO_INC    │
│     title              VARCHAR(200)     │
│     price              FLOAT            │
│     discount_price     FLOAT            │
│     category           VARCHAR(200)     │
│     description        TEXT             │
│     image              VARCHAR(300)     │
│ *   created_at         DATETIME         │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│            ORDERS TABLE                 │
├─────────────────────────────────────────┤
│ PK  id                  INT AUTO_INC    │
│     items              TEXT (JSON)      │
│     name               VARCHAR(200)     │
│     email              VARCHAR(200)     │
│     address            VARCHAR(1000)    │
│     city               VARCHAR(200)     │
│     state              VARCHAR(200)     │
│     zipcode            VARCHAR(200)     │
│     total              FLOAT            │
│ *   created_at         DATETIME         │
└─────────────────────────────────────────┘

* Auto-filled timestamps

RELATIONSHIPS:
- Products are independent
- Orders store product data as JSON (no foreign key)
- Many orders can contain many products
```

---

## Cart Data Structure

```
localStorage['cart'] = {
  "productId": [quantity, "name", totalPrice],
  
  Example:
  {
    "1": [2, "Wireless Headphones", 119.98],
    "2": [1, "USB-C Cable", 14.99],
    "5": [3, "Phone Case", 89.97]
  }
  
  Total Items: 3 products (6 units)
  Grand Total: $224.94
}
```

---

## Page Structure

### Index Page (/)
```
┌─────────────────────────────────────────────┐
│  NAVBAR                                     │
│  [Logo] [Cart Button with count]            │
├─────────────────────────────────────────────┤
│  SEARCH BAR                                 │
│  [Search input] [Search Button] [Clear]     │
├─────────────────────────────────────────────┤
│  PRODUCTS GRID (4 columns)                  │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  │
│  │ IMG  │  │ IMG  │  │ IMG  │  │ IMG  │  │
│  │Title │  │Title │  │Title │  │Title │  │
│  │Price │  │Price │  │Price │  │Price │  │
│  │ Btns │  │ Btns │  │ Btns │  │ Btns │  │
│  └──────┘  └──────┘  └──────┘  └──────┘  │
├─────────────────────────────────────────────┤
│  PAGINATION                                 │
│  [First] [<] [Page 1 of 3] [>] [Last]      │
├─────────────────────────────────────────────┤
│  FOOTER                                     │
│  © 2024 E-Shop. All rights reserved.        │
└─────────────────────────────────────────────┘
```

### Product Detail Page (/product/<id>/)
```
┌──────────────────────────────────────────────┐
│  NAVBAR                                      │
├──────────────────────────────────────────────┤
│  ┌────────────────────────────────────────┐ │
│  │          PRODUCT DETAIL                │ │
│  │  ┌──────────┐    ┌──────────────────┐ │ │
│  │  │          │    │ Title            │ │ │
│  │  │          │    │ Category         │ │ │
│  │  │  IMAGE   │    │                  │ │ │
│  │  │          │    │ Price: $79.99    │ │ │
│  │  │          │    │ Discount: $59.99 │ │ │
│  │  │          │    │ Save 25%         │ │ │
│  │  │          │    │                  │ │ │
│  │  │          │    │ Description...   │ │ │
│  │  │          │    │                  │ │ │
│  │  │          │    │ [Add to Cart]    │ │ │
│  │  │          │    │ [Continue Shop]  │ │ │
│  │  └──────────┘    └──────────────────┘ │ │
│  └────────────────────────────────────────┘ │
├──────────────────────────────────────────────┤
│  FOOTER                                      │
└──────────────────────────────────────────────┘
```

### Checkout Page (/checkout/)
```
┌──────────────────────────────────────────────┐
│  NAVBAR                                      │
├────────────────────┬────────────────────────┤
│  ORDER SUMMARY     │  SHIPPING DETAILS      │
│  ┌──────────────┐  │  ┌──────────────────┐  │
│  │Items in Cart │  │  │ Name: [____]     │  │
│  │2x Headphones │  │  │ Email: [____]    │  │
│  │$119.98       │  │  │ Address: [____]  │  │
│  │              │  │  │ City: [____]     │  │
│  │1x Cable      │  │  │ State: [____]    │  │
│  │$14.99        │  │  │ Zip: [____]      │  │
│  │              │  │  │                  │  │
│  │Total: $134.97   │  │ [Place Order]    │  │
│  └──────────────┘  │  │ [Cancel]         │  │
│                    │  └──────────────────┘  │
└────────────────────┴────────────────────────┘
│  FOOTER                                      │
└──────────────────────────────────────────────┘
```

---

## Admin Interface Structure

```
┌──────────────────────────────────────────┐
│  DJANGO ADMIN PANEL                      │
├──────────────────────────────────────────┤
│  Login: admin / admin123                 │
├──────────────────────────────────────────┤
│  DASHBOARD                               │
│  ┌────────────────────────────────────┐  │
│  │ Products [+Add] [Search] [Filter]  │  │
│  │ ┌────────────────────────────────┐ │  │
│  │ │ ID │ Title    │ Price │ Action │ │  │
│  │ ├────────────────────────────────┤ │  │
│  │ │ 1  │Headphone │ 79.99 │ Edit   │ │  │
│  │ │ 2  │Cable     │ 19.99 │ Delete │ │  │
│  │ └────────────────────────────────┘ │  │
│  └────────────────────────────────────┘  │
│                                          │
│  ┌────────────────────────────────────┐  │
│  │ Orders [Search] [Filter]           │  │
│  │ ┌────────────────────────────────┐ │  │
│  │ │ ID │ Customer │ Total │ Date  │ │  │
│  │ ├────────────────────────────────┤ │  │
│  │ │ 1  │ John Doe │ 134.97│ Today │ │  │
│  │ │ 2  │ Jane Doe │ 89.99 │ Today │ │  │
│  │ └────────────────────────────────┘ │  │
│  └────────────────────────────────────┘  │
└──────────────────────────────────────────┘
```

---

## Technology Stack Diagram

```
┌─────────────────────────────────────┐
│      FRONTEND (Client-Side)         │
├─────────────────────────────────────┤
│ ┌─────────────────────────────────┐ │
│ │ HTML5                           │ │
│ │ - Semantic markup               │ │
│ │ - Bootstrap 4.5 classes         │ │
│ └─────────────────────────────────┘ │
│ ┌─────────────────────────────────┐ │
│ │ CSS3 + Bootstrap                │ │
│ │ - Responsive design             │ │
│ │ - Custom styling                │ │
│ │ - Media queries                 │ │
│ └─────────────────────────────────┘ │
│ ┌─────────────────────────────────┐ │
│ │ JavaScript (ES6+)               │ │
│ │ - DOM manipulation              │ │
│ │ - localStorage API              │ │
│ │ - Event handling                │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│      BACKEND (Server-Side)          │
├─────────────────────────────────────┤
│ ┌─────────────────────────────────┐ │
│ │ Python 3.8+                     │ │
│ │ - Server runtime                │ │
│ └─────────────────────────────────┘ │
│ ┌─────────────────────────────────┐ │
│ │ Django 4.2                      │ │
│ │ - Web framework                 │ │
│ │ - URL routing                   │ │
│ │ - Template engine               │ │
│ │ - ORM (Object-Relational Map)   │ │
│ │ - Admin interface               │ │
│ └─────────────────────────────────┘ │
│ ┌─────────────────────────────────┐ │
│ │ SQLite3                         │ │
│ │ - Database                      │ │
│ │ - Persistence                   │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│      DEPLOYMENT                     │
├─────────────────────────────────────┤
│ - Development: runserver            │
│ - Production: gunicorn + nginx      │
│ - Database: SQLite → PostgreSQL     │
└─────────────────────────────────────┘
```

---

## Request/Response Cycle for "Add to Cart"

```
1. USER CLICKS "Add to Cart" BUTTON
   │
   ↓
2. JAVASCRIPT EVENT HANDLER TRIGGERED (cart.js)
   │
   ├─ Get product ID, name, price
   ├─ Retrieve current cart from localStorage
   ├─ Add/update item in cart object
   ├─ Save updated cart to localStorage
   │
   ↓
3. UPDATE UI
   ├─ Update cart count badge
   ├─ Show feedback message
   ├─ Regenerate cart popover HTML
   │
   ↓
4. DATA PERSISTS
   ├─ Survives page refresh
   ├─ Survives browser close/open
   ├─ Lost only if cache cleared
   │
   ↓
5. USER CAN PROCEED
   ├─ Browse more products
   ├─ View cart contents
   ├─ Go to checkout
```

---

## Checkout & Order Processing Flow

```
1. USER FILLS FORM & CLICKS "PLACE ORDER"
   │
   ↓
2. CLIENT-SIDE VALIDATION
   ├─ All fields required?
   ├─ Email format valid?
   ├─ Cart not empty?
   │
   ↓
3. FORM SUBMITTED (POST to /checkout/)
   │
   ├─ Cart items (JSON)
   ├─ Name, email
   ├─ Address, city, state, zip
   ├─ Total amount
   │
   ↓
4. DJANGO PROCESSES REQUEST (views.py)
   │
   ├─ Extract POST data
   ├─ Validate data
   ├─ Create Order object
   ├─ Save to database
   │
   ↓
5. ORDER SAVED IN DATABASE
   │
   ├─ ID auto-generated
   ├─ Timestamp recorded
   ├─ Items stored as JSON
   ├─ Can be viewed in admin
   │
   ↓
6. USER SEES CHECKOUT PAGE
   │
   ├─ Cart remains in localStorage
   ├─ Can make new purchases
   ├─ Or browse more products
```

---

This architecture provides a clean, scalable foundation for an e-commerce application!
