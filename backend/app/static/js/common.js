function showMessage(text, type = "error") {
  const area = document.getElementById("message-area");
  if (!area) return;
  const div = document.createElement("div");
  div.className = `message ${type}`;
  div.textContent = text;
  area.innerHTML = "";
  area.appendChild(div);
  window.scrollTo({ top: 0, behavior: "smooth" });
  if (type === "success") {
    setTimeout(() => {
      if (div.parentNode) div.remove();
    }, 4000);
  }
}

function requireLogin(redirectTo) {
  if (!getToken()) {
    const target = redirectTo ? `?next=${encodeURIComponent(redirectTo)}` : "";
    window.location.href = `/login.html${target}`;
    return false;
  }
  return true;
}

async function refreshCartBadge() {
  const badge = document.getElementById("cart-count");
  if (!badge) return;
  if (!getToken()) {
    badge.style.display = "none";
    return;
  }
  try {
    const cart = await api.getCart();
    const count = cart.items.reduce((sum, item) => sum + item.quantity, 0);
    badge.textContent = count;
    badge.style.display = count > 0 ? "inline-flex" : "none";
  } catch (e) {
    badge.style.display = "none";
  }
}

function renderNavAuth() {
  const el = document.getElementById("nav-auth");
  if (!el) return;
  const user = getUser();
  if (user && getToken()) {
    el.innerHTML = `
      <span class="nav-user">${user.email}</span>
      <button class="btn btn-outline" id="logout-btn">ログアウト</button>
    `;
    document.getElementById("logout-btn").addEventListener("click", async () => {
      try {
        await api.logout();
      } catch (e) {
        /* ignore */
      }
      clearSession();
      window.location.href = "/index.html";
    });
  } else {
    el.innerHTML = `
      <a href="/login.html" class="btn btn-outline">ログイン</a>
      <a href="/register.html" class="btn">新規登録</a>
    `;
  }
}

document.addEventListener("DOMContentLoaded", () => {
  renderNavAuth();
  refreshCartBadge();
});
