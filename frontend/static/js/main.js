document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".primary-nav");
  const setOpen = (open) => {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.textContent = open ? "Close" : "Menu";
    nav.classList.toggle("open", open);
  };
  toggle.addEventListener("click", () => setOpen(!nav.classList.contains("open")));
  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) setOpen(false);
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".site-header")) setOpen(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && nav.classList.contains("open")) {
      setOpen(false);
      toggle.focus();
    }
  });

  // The name is sized from its number of letters. Shrink it if its letters are wide.
  const name = document.querySelector(".name");
  if (name) {
    const fit = () => {
      name.style.setProperty("--fit", 1);
      name.style.setProperty("--fit", Math.min(1, name.clientWidth / name.scrollWidth));
    };
    fit();
    document.fonts.ready.then(fit);
    window.addEventListener("resize", fit);
  }

  // The subjects after "Curious about" take turns in the same spot.
  const subjects = [...document.querySelectorAll(".subjects > span")];
  if (subjects.length > 1) {
    let current = 0;
    setInterval(() => {
      if (document.hidden) return;
      subjects.forEach((subject) => subject.classList.remove("leaving"));
      subjects[current].classList.replace("shown", "leaving");
      current = (current + 1) % subjects.length;
      subjects[current].classList.add("shown");
    }, 3600);
  }

  // Sections fade in and rise as they are scrolled into view. Pieces that arrive
  // together follow each other by a moment.
  const pieces = document.querySelectorAll(
    ".section h2, .section-intro, .about-text, .project-text, .project-facts, .jobs > *, .study, .skills > *, " +
    ".certificates > *, .section .post, .after-heading, .contact > div > :not(h2), .contact-form"
  );
  const reveal = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach((entry, index) => {
      entry.target.style.setProperty("--wait", `${Math.min(index, 5) * 0.09}s`);
      entry.target.classList.add("revealed");
      reveal.unobserve(entry.target);
    });
  }, { rootMargin: "0px 0px -10% 0px" });
  pieces.forEach((piece) => {
    piece.classList.add("reveal");
    reveal.observe(piece);
  });

  // Underline the menu link of the section being read.
  const links = [...nav.querySelectorAll('a[href^="#"]')];
  const observer = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach((entry) => {
      links.forEach((link) => link.classList.toggle("active", link.hash === `#${entry.target.id}`));
    });
  }, { rootMargin: "-25% 0px -65% 0px" });
  links.map((link) => document.getElementById(link.hash.slice(1))).filter(Boolean).forEach((section) => observer.observe(section));
});
