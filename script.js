let cart = JSON.parse(localStorage.getItem('cart')) || [];

// ADD TO CART
function addToCart(name, price, image) {
    let quantity = parseInt(prompt(`How many "${name}" do you want?`));
    if (!quantity || quantity < 1) return alert("Invalid quantity");

    let existing = cart.find(item => item.name === name);

    if (existing) {
        existing.quantity += quantity;
        existing.total = existing.quantity * price;
    } else {
        cart.push({
            name: name,
            price: price,
            quantity: quantity,
            image: image,
            total: price * quantity
        });
    }

    localStorage.setItem("cart", JSON.stringify(cart));       
    alert("Product added to cart!");
}

// SHOW CART
function displayCart() {
    let cartItems = JSON.parse(localStorage.getItem("cart")) || [];
    let container = document.getElementById("cartContainer");

    if (!container) return;

    if (cartItems.length === 0) {
        container.innerHTML = "<p>Your cart is empty.</p>";
        return;
    }

    let html = "";
    let grandTotal = 0;

    cartItems.forEach(item => {
        grandTotal += item.total;

        html += `
            <div class="cart-item">
                <img src="${item.image}" alt="${item.name}">
                <div>
                    <h4>${item.name}</h4>
                    <p>Price: ${item.price}</p>
                    <p>Quantity: ${item.quantity}</p>
                    <p><strong>Total: ${item.total}</strong></p>
                </div>
            </div>
        `;
    });

    html += `<h3 class="grand-total">Grand Total: ${grandTotal}</h3>`;
    container.innerHTML = html;
}

// PLACE ORDER
function placeOrder() {
    let cartItems = JSON.parse(localStorage.getItem("cart")) || [];
    if (cartItems.length === 0) {
        alert("Cart is empty!");
        return;
    }

    alert("Order placed successfully!");
    localStorage.removeItem("cart");
    displayCart();
}