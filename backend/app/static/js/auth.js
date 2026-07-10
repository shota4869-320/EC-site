function getNextParam() {
  const params = new URLSearchParams(window.location.search);
  return params.get("next") || "/index.html";
}

function initLoginForm() {
  const form = document.getElementById("login-form");
  if (!form) return;
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    try {
      const result = await api.login(email, password);
      setToken(result.access_token);
      setUser(result.user);
      window.location.href = getNextParam();
    } catch (err) {
      showMessage(err.message, "error");
    }
  });
}

function initRegisterForm() {
  const form = document.getElementById("register-form");
  if (!form) return;
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const passwordConfirm = document.getElementById("password-confirm").value;

    if (password !== passwordConfirm) {
      showMessage("パスワードが一致しません", "error");
      return;
    }

    try {
      const result = await api.register(email, password);
      setToken(result.access_token);
      setUser(result.user);
      window.location.href = "/index.html";
    } catch (err) {
      showMessage(err.message, "error");
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initLoginForm();
  initRegisterForm();
});
