// Initialize cart from localStorage
function getCart() {
    return JSON.parse(localStorage.getItem('cart')) || {};
}

function saveCart(cart) {
    localStorage.setItem('cart', JSON.stringify(cart));
}

function updateCartCount() {
    const cart = getCart();
    const count = Object.keys(cart).length;
    document.getElementById('cart-count').textContent = `(${count})`;
}

function displayCartPopover() {
    const cart = getCart();

    if (Object.keys(cart).length === 0) {
        document.getElementById('cart-btn').setAttribute('data-content', 
            '<p class="text-muted">Your cart is empty</p><a href="/" class="btn btn-primary btn-sm">Continue Shopping</a>');
    } else {
        let html = '<div style="max-height: 300px; overflow-y: auto;">';
        let total = 0;

        for (const itemId in cart) {
            const [quantity, name, price] = cart[itemId];
            total += price;
            html += `
                <div class="mb-2">
                    <strong>${quantity}x</strong> ${name}
                    <br>
                    <small>Rs. ${price.toFixed(2)}</small>
                </div>
                <hr style="margin: 5px 0;">
            `;
        }

        html += `</div>
            <hr>
            <strong>Total: Rs. ${total.toFixed(2)}</strong>
            <br><br>
            <a href="/checkout/" class="btn btn-warning btn-sm btn-block">Proceed to Checkout</a>
        `;

        document.getElementById('cart-btn').setAttribute('data-content', html);
    }

    // Reinitialize popover
    $('[data-toggle="popover"]').popover('dispose');
    $('[data-toggle="popover"]').popover();
}

// Add to cart functionality
document.addEventListener('DOMContentLoaded', function() {
    updateCartCount();
    displayCartPopover();

    // Add to cart buttons
    document.querySelectorAll('.add-to-cart').forEach(button => {
        button.addEventListener('click', function() {
            const productId = this.getAttribute('data-id');
            const productName = this.getAttribute('data-name');
            const productPrice = parseFloat(this.getAttribute('data-price'));

            const cart = getCart();

            if (cart[productId]) {
                // Increase quantity
                cart[productId][0] += 1;
                cart[productId][2] += productPrice;
            } else {
                // Add new item
                cart[productId] = [1, productName, productPrice];
            }

            saveCart(cart);
            updateCartCount();
            displayCartPopover();

            // Show feedback
            this.textContent = '✓ Added to Cart';
            setTimeout(() => {
                this.textContent = '🛒 Add to Cart';
            }, 1500);
        });
    });

    // Cart button click handler
    const cartBtn = document.getElementById('cart-btn');
    if (cartBtn) {
        cartBtn.addEventListener('click', function() {
            displayCartPopover();
        });
    }
});
