let allProducts = [];
let activeCategory = "すべて";

function initials(name) {
  return name.slice(0, 1);
}

function renderCategoryFilters(categories) {
  const wrap = document.getElementById("category-filters");
  wrap.innerHTML = "";
  ["すべて", ...categories].forEach((cat) => {
    const btn = document.createElement("button");
    btn.className = "filter-btn" + (cat === activeCategory ? " active" : "");
    btn.textContent = cat;
    btn.addEventListener("click", () => {
      activeCategory = cat;
      renderProducts();
      renderCategoryFilters(categories);
    });
    wrap.appendChild(btn);
  });
}

function renderProducts() {
  const grid = document.getElementById("product-grid");
  const visible =
    activeCategory === "すべて" ? allProducts : allProducts.filter((p) => p.category === activeCategory);

  if (visible.length === 0) {
    grid.innerHTML = `<div class="empty-state">商品がありません</div>`;
    return;
  }

  grid.innerHTML = visible
    .map((p) => {
      const lowStock = p.stock <= 5;
      const outOfStock = p.stock <= 0;
      return `
        <div class="product-card">
          <div class="product-thumb" style="background:${p.color}">${initials(p.name)}</div>
          <div class="product-body">
            <div class="product-category">${p.category}</div>
            <div class="product-name">${p.name}</div>
            <div class="product-desc">${p.description}</div>
            <div class="product-footer">
              <span class="product-price">¥${p.price.toLocaleString()}</span>
              <span class="product-stock ${lowStock ? "low" : ""}">
                ${outOfStock ? "在庫切れ" : `残り${p.stock}点`}
              </span>
            </div>
            <button class="btn btn-full" data-id="${p.id}" ${outOfStock ? "disabled" : ""}>
              ${outOfStock ? "在庫切れ" : "カートに追加"}
            </button>
          </div>
        </div>
      `;
    })
    .join("");

  grid.querySelectorAll("button[data-id]").forEach((btn) => {
    btn.addEventListener("click", () => addToCart(Number(btn.dataset.id)));
  });
}

async function addToCart(productId) {
  if (!getToken()) {
    window.location.href = "/login.html?next=/index.html";
    return;
  }
  try {
    await api.addToCart(productId, 1);
    showMessage("カートに追加しました", "success");
    refreshCartBadge();
  } catch (e) {
    showMessage(e.message, "error");
  }
}

async function loadProducts() {
  try {
    allProducts = await api.listProducts();
    const categories = [...new Set(allProducts.map((p) => p.category))];
    renderCategoryFilters(categories);
    renderProducts();
  } catch (e) {
    showMessage(e.message, "error");
  }
}

document.addEventListener("DOMContentLoaded", loadProducts);
