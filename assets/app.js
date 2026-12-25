(() => {
  const year = document.querySelector("[data-year]");
  if (year) year.textContent = new Date().getFullYear();

  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    nav.addEventListener("click", (event) => {
      if (event.target.closest("a")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  document.querySelectorAll(".copy-button").forEach((button) => {
    button.addEventListener("click", async () => {
      const code = button.parentElement.querySelector("code")?.textContent || "";
      try {
        await navigator.clipboard.writeText(code);
        button.textContent = "Copié";
      } catch {
        button.textContent = "Sélectionne le code";
      }
      setTimeout(() => { button.textContent = "Copier"; }, 1800);
    });
  });

  const search = document.querySelector("#tool-search");
  const filters = [...document.querySelectorAll(".filter")];
  const cards = [...document.querySelectorAll(".tool-card[data-group]")];
  const sections = [...document.querySelectorAll("[data-section]")];
  const count = document.querySelector("#tool-count");
  const noResults = document.querySelector("#no-results");
  let activeFilter = "all";

  function normalize(value) {
    return value.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  function applyFilters() {
    if (!cards.length) return;
    const query = normalize(search?.value.trim() || "");
    let visible = 0;
    cards.forEach((card) => {
      const groupMatch = activeFilter === "all" || card.dataset.group === activeFilter;
      const searchMatch = !query || normalize(card.dataset.search || "").includes(query);
      const show = groupMatch && searchMatch;
      card.hidden = !show;
      if (show) visible += 1;
    });
    sections.forEach((section) => {
      section.hidden = ![...section.querySelectorAll(".tool-card")].some((card) => !card.hidden);
    });
    if (count) count.textContent = `${visible} outil${visible > 1 ? "s" : ""} affiché${visible > 1 ? "s" : ""}`;
    if (noResults) noResults.hidden = visible !== 0;
  }

  search?.addEventListener("input", applyFilters);
  filters.forEach((button) => {
    button.addEventListener("click", () => {
      activeFilter = button.dataset.filter;
      filters.forEach((item) => item.classList.toggle("active", item === button));
      applyFilters();
    });
  });
  applyFilters();
})();
