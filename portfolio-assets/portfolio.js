(() => {
  "use strict";

  const grid = document.getElementById("project-grid");
  const search = document.getElementById("project-search");
  const controls = document.getElementById("catalogue-controls");
  if (!grid || !search || !controls) return;

  const cards = Array.from(grid.querySelectorAll(".project-card"));
  const filters = Array.from(controls.querySelectorAll("[data-filter]"));
  const count = document.getElementById("project-count");
  const status = document.getElementById("search-status");
  const empty = document.getElementById("empty-state");
  const reset = document.getElementById("reset-search");
  let selected = "all";

  const normalize = (value) => value.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

  function update() {
    const terms = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    let shown = 0;
    cards.forEach((card) => {
      const matchesCategory = selected === "all" || card.dataset.category === selected;
      const text = normalize(card.dataset.search || card.textContent || "");
      const matchesSearch = terms.every((term) => text.includes(term));
      card.hidden = !(matchesCategory && matchesSearch);
      if (!card.hidden) shown += 1;
    });
    const label = `${shown} ${shown === 1 ? "project" : "projects"}`;
    count.textContent = shown === cards.length ? label : `${shown} of ${cards.length} projects`;
    status.textContent = `${label} shown${selected === "all" ? "" : ` in ${selected}`}${search.value.trim() ? ` for “${search.value.trim()}”` : ""}.`;
    empty.hidden = shown !== 0;
    grid.hidden = shown === 0;
  }

  filters.forEach((button) => {
    button.addEventListener("click", () => {
      selected = button.dataset.filter;
      filters.forEach((filter) => filter.setAttribute("aria-pressed", String(filter === button)));
      update();
    });
  });

  search.addEventListener("input", update);
  search.addEventListener("search", update);
  search.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && search.value) {
      search.value = "";
      update();
      event.preventDefault();
    }
  });

  reset.addEventListener("click", () => {
    search.value = "";
    selected = "all";
    filters.forEach((filter) => filter.setAttribute("aria-pressed", String(filter.dataset.filter === "all")));
    update();
    search.focus();
  });

  controls.hidden = false;
})();
