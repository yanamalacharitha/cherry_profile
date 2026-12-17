document.addEventListener("DOMContentLoaded", () => {
  const nav = document.querySelectorAll(".navbar-nav .nav-link");
  const menu = document.querySelector("#navContent");
  nav.forEach(link => link.addEventListener("click", () => {
    if (window.bootstrap && menu.classList.contains("show")) {
      bootstrap.Collapse.getOrCreateInstance(menu).hide();
    }
  }));
});
