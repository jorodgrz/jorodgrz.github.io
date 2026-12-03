document.documentElement.classList.add("js");

// Mobile menu
const header = document.querySelector(".header");
const menu = document.querySelector(".menu");
const setMenu = (open) => {
  header.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", open);
  menu.setAttribute("aria-label", open ? "Close menu" : "Open menu");
};
menu.addEventListener("click", () => setMenu(!header.classList.contains("open")));
document.querySelector(".nav").addEventListener("click", (e) => e.target.closest("a") && setMenu(false));
document.addEventListener("keydown", (e) => e.key === "Escape" && setMenu(false));

// Copy buttons copy the text of the link beside them
for (const b of document.querySelectorAll(".copy")) {
  const link = b.previousElementSibling;
  b.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(link.textContent);
      b.classList.add("done");
      b.setAttribute("aria-label", "Copied");
      setTimeout(() => { b.classList.remove("done"); b.setAttribute("aria-label", "Copy to clipboard"); }, 1500);
    } catch {
      location.href = link.href;
    }
  });
}

// Reveal sections on scroll. Skipped when arriving at an anchor, so its target is never displaced.
if ("IntersectionObserver" in window && !location.hash && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.remove("pre"); io.unobserve(e.target); }
  });
  for (const el of document.querySelectorAll(".reveal")) { el.classList.add("pre"); io.observe(el); }
  addEventListener("hashchange", () => document.querySelectorAll(".pre").forEach((el) => el.classList.remove("pre")));
}
