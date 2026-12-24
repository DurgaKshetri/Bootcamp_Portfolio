// A saved choice is applied in base.html before the page is drawn.
(() => {
  const root = document.documentElement;
  const button = document.querySelector(".theme-toggle");
  const sync = () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    button.textContent = next === "dark" ? "Dark" : "Light";
    button.setAttribute("aria-label", `${button.textContent} background`);
  };
  sync();
  button.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    try {
      localStorage.setItem("portfolio-theme", root.dataset.theme);
    } catch (error) {
      // Private browsing can block storage. The switch still works for this page.
    }
    sync();
  });
})();
