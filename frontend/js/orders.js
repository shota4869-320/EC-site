function formatDate(iso) {
  const d = new Date(iso);
  return d.toLocaleString("ja-JP", { year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" });
}

function renderOrders(orders, completedId) {
  const container = document.getElementById("orders-content");

  if (!orders.length) {
    container.innerHTML = `
      <div class="empty-state">
        <p>注文履歴がありません</p>
        <a href="/index.html" class="btn">商品を見る</a>
      </div>
    `;
    return;
  }

  container.innerHTML = orders
    .map((order) => {
      const items = order.items
        .map(
          (item) => `
            <div class="order-item-row">
              <span>${item.product_name} x ${item.quantity}</span>
              <span>¥${item.subtotal.toLocaleString()}</span>
            </div>
          `
        )
        .join("");
      return `
        <div class="order-card">
          <div class="order-card-header">
            <span class="order-id">注文番号 #${order.id}${Number(completedId) === order.id ? "(ご注文ありがとうございました)" : ""}</span>
            <span class="order-date">${formatDate(order.created_at)}</span>
          </div>
          ${items}
          <div class="order-total">合計 ¥${order.total.toLocaleString()}</div>
        </div>
      `;
    })
    .join("");
}

async function loadOrders() {
  const params = new URLSearchParams(window.location.search);
  const completedId = params.get("completed");
  if (completedId) {
    showMessage("ご注文が完了しました。ありがとうございます!", "success");
  }
  try {
    const orders = await api.listOrders();
    renderOrders(orders, completedId);
  } catch (e) {
    showMessage(e.message, "error");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  if (!requireLogin("/orders.html")) return;
  loadOrders();
});
