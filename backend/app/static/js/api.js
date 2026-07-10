const API_BASE = "/api";
const TOKEN_KEY = "ec_token";
const USER_KEY = "ec_user";

function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

function setToken(token) {
  if (token) {
    localStorage.setItem(TOKEN_KEY, token);
  } else {
    localStorage.removeItem(TOKEN_KEY);
  }
}

function getUser() {
  const raw = localStorage.getItem(USER_KEY);
  return raw ? JSON.parse(raw) : null;
}

function setUser(user) {
  if (user) {
    localStorage.setItem(USER_KEY, JSON.stringify(user));
  } else {
    localStorage.removeItem(USER_KEY);
  }
}

function clearSession() {
  setToken(null);
  setUser(null);
}

function extractErrorMessage(data, status) {
  if (data && data.detail) {
    if (Array.isArray(data.detail)) {
      return data.detail.map((d) => d.msg).join(" / ");
    }
    return data.detail;
  }
  return `エラーが発生しました (${status})`;
}

async function apiFetch(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  const token = getToken();
  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  const text = await res.text();
  let data = null;
  if (text) {
    try {
      data = JSON.parse(text);
    } catch (e) {
      data = null;
    }
  }

  if (!res.ok) {
    if (res.status === 401) {
      clearSession();
    }
    throw new Error(extractErrorMessage(data, res.status));
  }

  return data;
}

const api = {
  register: (email, password) =>
    apiFetch("/auth/register", { method: "POST", body: JSON.stringify({ email, password }) }),
  login: (email, password) =>
    apiFetch("/auth/login", { method: "POST", body: JSON.stringify({ email, password }) }),
  logout: () => apiFetch("/auth/logout", { method: "POST" }),
  me: () => apiFetch("/auth/me"),
  listProducts: () => apiFetch("/products/"),
  getCart: () => apiFetch("/cart/"),
  addToCart: (productId, quantity = 1) =>
    apiFetch("/cart/add", { method: "POST", body: JSON.stringify({ product_id: productId, quantity }) }),
  updateCartItem: (productId, quantity) =>
    apiFetch(`/cart/items/${productId}`, { method: "PATCH", body: JSON.stringify({ quantity }) }),
  removeCartItem: (productId) => apiFetch(`/cart/items/${productId}`, { method: "DELETE" }),
  checkout: () => apiFetch("/orders/checkout", { method: "POST" }),
  listOrders: () => apiFetch("/orders/"),
};
