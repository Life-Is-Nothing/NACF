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

  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (location.hash) {
    document.documentElement.style.scrollBehavior = "auto";
    requestAnimationFrame(() => document.querySelector(location.hash)?.classList.add("visible"));
  }
  const header = document.querySelector(".site-header");
  const progress = document.querySelector(".scroll-progress");
  const backTop = document.querySelector(".back-top");
  function onScroll() {
    const max = document.documentElement.scrollHeight - innerHeight;
    const ratio = max > 0 ? scrollY / max : 0;
    if (progress) progress.style.width = `${ratio * 100}%`;
    header?.classList.toggle("scrolled", scrollY > 24);
    backTop?.classList.toggle("show", scrollY > 650);
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  backTop?.addEventListener("click", () => scrollTo({ top: 0, behavior: reducedMotion ? "auto" : "smooth" }));

  const glow = document.querySelector(".cursor-glow");
  if (glow && matchMedia("(pointer: fine)").matches && !reducedMotion) {
    addEventListener("pointermove", (event) => {
      glow.style.left = `${event.clientX}px`;
      glow.style.top = `${event.clientY}px`;
    }, { passive: true });
  }

  const revealItems = document.querySelectorAll(".reveal, .section-heading, .warning, .principles article, .legal-grid article");
  revealItems.forEach((item) => item.classList.add("reveal"));
  if ("IntersectionObserver" in window && !reducedMotion) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px" });
    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("visible"));
  }

  document.querySelectorAll("[data-count]").forEach((counter) => {
    const target = Number(counter.dataset.count);
    if (reducedMotion) { counter.textContent = target; return; }
    const start = performance.now();
    const duration = 1300;
    function tick(now) {
      const ratio = Math.min((now - start) / duration, 1);
      counter.textContent = Math.round(target * (1 - Math.pow(1 - ratio, 3)));
      if (ratio < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  });

  const typed = document.querySelector("[data-typed]");
  if (typed) {
    const text = typed.dataset.typed;
    if (reducedMotion) typed.textContent = text;
    else {
      let index = 0;
      const timer = setInterval(() => {
        typed.textContent = text.slice(0, ++index);
        if (index >= text.length) clearInterval(timer);
      }, 58);
    }
  }

  if (matchMedia("(pointer: fine)").matches && !reducedMotion) {
    document.querySelectorAll(".tool-card, .arsenal-chip").forEach((card) => {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        const x = event.clientX - rect.left;
        const y = event.clientY - rect.top;
        card.style.setProperty("--mx", `${x}px`);
        card.style.setProperty("--my", `${y}px`);
        const rotateX = ((y / rect.height) - .5) * -3.2;
        const rotateY = ((x / rect.width) - .5) * 3.2;
        card.style.transform = `perspective(900px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-4px)`;
      });
      card.addEventListener("pointerleave", () => { card.style.transform = ""; });
    });
  }
})();

(() => {
  const hero = document.querySelector(".hero");
  if (!hero || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const canvas = document.createElement("canvas");
  canvas.className = "matrix-rain";
  canvas.setAttribute("aria-hidden", "true");
  hero.prepend(canvas);
  const ctx = canvas.getContext("2d");
  const chars = "01<>/\\{}[]#$%&*+=?NACF";
  let columns = [], raf = 0, last = 0;
  function resize() {
    const rect = hero.getBoundingClientRect();
    canvas.width = Math.floor(rect.width);
    canvas.height = Math.floor(rect.height);
    columns = Array.from({length: Math.ceil(canvas.width / 22)}, () => Math.random() * -40);
  }
  function draw(now) {
    raf = requestAnimationFrame(draw);
    if (now - last < 66 || document.hidden) return;
    last = now;
    ctx.fillStyle = "rgba(3,8,5,.16)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.font = "15px ui-monospace, monospace";
    columns.forEach((y, i) => {
      const ch = chars[Math.floor(Math.random() * chars.length)];
      ctx.fillStyle = Math.random() > .92 ? "#ffb066" : "#22ff88";
      ctx.fillText(ch, i * 22, y * 22);
      columns[i] = y * 22 > canvas.height && Math.random() > .975 ? 0 : y + 1;
    });
  }
  resize(); addEventListener("resize", resize, {passive:true}); raf = requestAnimationFrame(draw);
})();

(() => {
  function openHashTool() {
    if (!location.hash) return;
    const card = document.querySelector(location.hash);
    const fold = card?.querySelector(".tool-fold");
    if (fold) { fold.open = true; card.scrollIntoView({block:"start"}); }
  }
  addEventListener("hashchange", openHashTool);
  openHashTool();
})();
