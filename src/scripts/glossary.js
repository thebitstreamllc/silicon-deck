const popover = document.getElementById("term-popover");
const title = document.getElementById("term-title");
const body = document.getElementById("term-body");
let terms = null;
let active = null;

async function loadTerms() {
  if (terms) return terms;
  const response = await fetch("/glossary.json");
  terms = await response.json();
  return terms;
}

function closePopover() {
  if (!popover) return;
  popover.hidden = true;
  if (active) active.setAttribute("aria-expanded", "false");
  active = null;
}

document.addEventListener("click", async (event) => {
  const button = event.target.closest("button.term");
  if (!button) {
    if (popover && !popover.hidden && !event.target.closest("#term-popover")) closePopover();
    return;
  }
  const data = await loadTerms();
  const term = data.find((item) => item.id === button.dataset.term);
  if (!term || !popover || !title || !body) return;
  title.textContent = `${term.term}: ${term.short}`;
  body.textContent = term.definition;
  popover.hidden = false;
  const rect = button.getBoundingClientRect();
  const top = Math.min(window.scrollY + rect.bottom + 8, window.scrollY + window.innerHeight - popover.offsetHeight - 12);
  const left = Math.min(window.scrollX + rect.left, window.scrollX + window.innerWidth - popover.offsetWidth - 12);
  popover.style.top = `${Math.max(8, top)}px`;
  popover.style.left = `${Math.max(8, left)}px`;
  if (active) active.setAttribute("aria-expanded", "false");
  active = button;
  button.setAttribute("aria-expanded", "true");
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closePopover();
});
