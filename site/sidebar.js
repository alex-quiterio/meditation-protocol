// Sidebar table of contents: collapsible branches, follows your reading position, drawer on small screens.
// Inlined into the published page by site/build.py.
(() => {
  const nav = document.getElementById("mirror-toc");
  const button = document.getElementById("toc-toggle");
  if (!nav || !button) return;
  const root = document.documentElement;
  const wide = window.matchMedia("(min-width: 1100px)");

  const remember = (open) => {
    try {
      localStorage.setItem("mirror-toc-open", open ? "1" : "0");
    } catch {}
  };
  const setOpen = (open, save = true) => {
    root.classList.toggle("toc-open", open);
    button.setAttribute("aria-expanded", String(open));
    if (save && wide.matches) remember(open);
  };
  let saved = null;
  try {
    saved = localStorage.getItem("mirror-toc-open");
  } catch {}
  setOpen(wide.matches && saved !== "0", false);
  wide.addEventListener("change", () => setOpen(wide.matches && saved !== "0", false));
  button.addEventListener("click", () => setOpen(!root.classList.contains("toc-open")));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !wide.matches) setOpen(false, false);
  });
  document.getElementById("toc-scrim")?.addEventListener("click", () => setOpen(false, false));

  // Branches fold: a small chevron in front of every entry that has sub-entries.
  for (const li of nav.querySelectorAll("li")) {
    if (!li.querySelector(":scope > ul")) continue;
    li.classList.add("branch");
    const twisty = document.createElement("button");
    twisty.className = "twisty";
    twisty.type = "button";
    twisty.setAttribute("aria-label", "Show subsections");
    twisty.addEventListener("click", () => li.classList.toggle("open"));
    li.prepend(twisty);
  }
  nav.addEventListener("click", (e) => {
    if (e.target.closest("a") && !wide.matches) setOpen(false, false);
  });

  // Follow the reader: highlight the section on screen, unfold its path, keep it visible in the sidebar.
  const links = new Map();
  for (const a of nav.querySelectorAll('a[href^="#"]')) links.set(decodeURIComponent(a.getAttribute("href").slice(1)), a);
  let current = null;
  const mark = (id) => {
    const a = links.get(id);
    if (!a || a === current) return;
    current?.classList.remove("active");
    a.classList.add("active");
    current = a;
    for (let li = a.closest("li"); li; li = li.parentElement?.closest("li")) li.classList.add("open");
    const r = a.getBoundingClientRect();
    const n = nav.getBoundingClientRect();
    if (r.top < n.top + 48 || r.bottom > n.bottom - 48) nav.scrollTop += r.top - n.top - n.height / 3;
  };
  const watch = new IntersectionObserver(
    (entries) => {
      for (const e of entries) if (e.isIntersecting) mark(e.target.id);
    },
    { rootMargin: "-64px 0px -70% 0px" },
  );
  for (const id of links.keys()) {
    const el = document.getElementById(id);
    if (el) watch.observe(el);
  }
})();
