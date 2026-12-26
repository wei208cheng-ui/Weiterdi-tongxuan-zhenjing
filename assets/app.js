(() => {
  "use strict";

  /* ---------- reading progress ---------- */
  const progressBar = document.querySelector("[data-reading-progress]");

  const updateProgress = () => {
    if (!progressBar) return;
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = docHeight > 0 ? Math.min(1, Math.max(0, scrollTop / docHeight)) : 0;
    progressBar.style.width = `${(ratio * 100).toFixed(2)}%`;
  };

  updateProgress();
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);

  /* ---------- table of contents highlight ---------- */
  const tocLinks = Array.from(document.querySelectorAll("[data-toc-link]"));
  const sections = tocLinks
    .map((link) => {
      const id = link.getAttribute("href");
      if (!id || !id.startsWith("#")) return null;
      return document.querySelector(id);
    })
    .filter(Boolean);

  const setActive = (id) => {
    tocLinks.forEach((link) => {
      const active = link.getAttribute("href") === `#${id}`;
      link.classList.toggle("is-active", active);
      if (active) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  };

  if (sections.length) {
    let currentId = sections[0].id;

    const onScroll = () => {
      const marker = window.scrollY + window.innerHeight * 0.3;
      let nextId = sections[0].id;

      sections.forEach((section) => {
        if (section.offsetTop <= marker) {
          nextId = section.id;
        }
      });

      if (nextId !== currentId) {
        currentId = nextId;
        setActive(currentId);
      }
    };

    if ("IntersectionObserver" in window) {
      const visible = new Map();
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            visible.set(entry.target.id, entry.isIntersecting);
          });

          const firstVisible = sections.find((section) => visible.get(section.id));
          if (firstVisible) {
            currentId = firstVisible.id;
            setActive(currentId);
          }
        },
        { rootMargin: "-18% 0px -58% 0px", threshold: [0, 0.15, 0.4] }
      );
      sections.forEach((section) => observer.observe(section));
    }

    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    onScroll();
    setActive(currentId);
  }

  /* ---------- copy buttons ---------- */
  const fallbackCopy = (text) => {
    const textarea = document.createElement("textarea");
    textarea.value = text;
    textarea.setAttribute("readonly", "");
    textarea.style.position = "fixed";
    textarea.style.top = "-9999px";
    textarea.style.opacity = "0";
    document.body.appendChild(textarea);
    textarea.select();
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (error) {
      ok = false;
    }
    document.body.removeChild(textarea);
    return ok;
  };

  const copyText = async (text) => {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch (error) {
        return fallbackCopy(text);
      }
    }
    return fallbackCopy(text);
  };

  document.querySelectorAll("[data-copy-target]").forEach((button) => {
    button.addEventListener("click", async () => {
      const targetSelector = button.getAttribute("data-copy-target");
      const target = targetSelector ? document.querySelector(targetSelector) : null;
      if (!target) return;

      const originalLabel = button.textContent;
      const ok = await copyText(target.textContent.trim());
      button.classList.toggle("is-copied", ok);
      button.textContent = ok ? "已複製" : "請選取文字";

      window.setTimeout(() => {
        button.classList.remove("is-copied");
        button.textContent = originalLabel;
      }, 1700);
    });
  });

  /* ---------- subtle reveal for chapter cards / sections (optional, no hidden content without JS) ---------- */
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const revealItems = document.querySelectorAll("[data-reveal]");
    if (revealItems.length) {
      revealItems.forEach((item) => item.classList.add("is-reveal-ready"));
      const revealObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              revealObserver.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
      );
      revealItems.forEach((item) => revealObserver.observe(item));
    }
  }
})();
