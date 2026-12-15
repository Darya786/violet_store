let cartCount = 0;

function addToCart() {
    cartCount++;

    document.getElementById("cart-count").textContent = cartCount;

    alert("Товар добавлен в корзину!");
}

function showCart() {
    alert("Количество товаров в корзине: " + cartCount);
}