function renderCart(cart) {
  const container = document.getElementById("cart-content");

  if (!cart.items.length) {
    container.innerHTML = `
      <div class="empty-state">
        <p>カートに商品がありません</p>
        <a href="/index.html" class="btn">商品を見る</a>
      </div>
    `;
    return;
  }

  const rows = cart.items
    .map(
      (item) => `
        <tr data-product-id="${item.product_id}">
          <td>${item.name}</td>
          <td>¥${item.price.toLocaleString()}</td>
          <td>
            <div class="qty-control">
              <button class="qty-decrease" ${item.quantity <= 1 ? "disabled" : ""}>-</button>
              <span>${item.quantity}</span>
              <button class="qty-increase" ${item.quantity >= item.stock ? "disabled" : ""}>+</button>
            </div>
          </td>
          <td>¥${item.subtotal.toLocaleString()}</td>
          <td><button class="btn btn-outline btn-remove">削除</button></td>
        </tr>
      `
    )
    .join("");

  container.innerHTML = `
    <table class="cart-table">
      <thead>
        <tr>
          <th>商品名</th>
          <th>単価</th>
          <th>数量</th>
          <th>小計</th>
          <th></th>
        </tr>
      </thead>
      <tbody>${rows}</tbody>
    </table>
    <div class="cart-summary">
      <div class="cart-summary-box">
        <div class="cart-summary-row">
          <span>合計</span>
          <span class="value">¥${cart.total.toLocaleString()}</span>
        </div>
        <button class="btn btn-full" id="checkout-btn">レジに進む</button>
      </div>
    </div>
  `;

  container.querySelectorAll("tr[data-product-id]").forEach((row) => {
    const productId = Number(row.dataset.productId);
    row.querySelector(".qty-increase")?.addEventListener("click", () => changeQuantity(productId, 1));
    row.querySelector(".qty-decrease")?.addEventListener("click", () => changeQuantity(productId, -1));
    row.querySelector(".btn-remove").addEventListener("click", () => removeItem(productId));
  });

  document.getElementById("checkout-btn").addEventListener("click", checkout);
}

async function loadCart() {
  try {
    const cart = await api.getCart();
    renderCart(cart);
  } catch (e) {
    showMessage(e.message, "error");
  }
}

async function changeQuantity(productId, delta) {
  const currentItem = document.querySelector(`tr[data-product-id="${productId}"] span`);
  const currentQty = currentItem ? Number(currentItem.textContent) : 1;
  const newQty = currentQty + delta;
  if (newQty < 1) return;
  try {
    const cart = await api.updateCartItem(productId, newQty);
    renderCart(cart);
    refreshCartBadge();
  } catch (e) {
    showMessage(e.message, "error");
  }
}

async function removeItem(productId) {
  try {
    const cart = await api.removeCartItem(productId);
    renderCart(cart);
    refreshCartBadge();
    showMessage("商品をカートから削除しました", "success");
  } catch (e) {
    showMessage(e.message, "error");
  }
}

async function checkout() {
  try {
    const order = await api.checkout();
    refreshCartBadge();
    window.location.href = `/orders.html?completed=${order.id}`;
  } catch (e) {
    showMessage(e.message, "error");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  if (!requireLogin("/cart.html")) return;
  loadCart();
});
