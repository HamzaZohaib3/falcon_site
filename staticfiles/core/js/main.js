document.addEventListener("DOMContentLoaded", function () {
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Sticky navbar state ---------- */
  var navbar = document.querySelector(".navbar");
  var onScroll = function () {
    if (!navbar) return;
    if (window.scrollY > 40) {
      navbar.classList.add("is-scrolled");
    } else {
      navbar.classList.remove("is-scrolled");
    }
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile nav toggle ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      toggle.classList.toggle("is-open");
      links.classList.toggle("is-open");
      document.body.style.overflow = links.classList.contains("is-open") ? "hidden" : "";
    });
    links.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        toggle.classList.remove("is-open");
        links.classList.remove("is-open");
        document.body.style.overflow = "";
      });
    });
  }

  /* ---------- Stagger helpers ---------- */
  document.querySelectorAll(".contact-tile").forEach(function (el, i) {
    el.style.setProperty("--i", String(i));
  });

  /* ---------- Scroll reveal ---------- */
  var revealEls = document.querySelectorAll("[data-reveal]");
  if ("IntersectionObserver" in window && revealEls.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -48px 0px" }
    );
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- Animated stat counters (eased) ---------- */
  var counters = document.querySelectorAll("[data-counter]");
  if (counters.length && "IntersectionObserver" in window) {
    var easeOut = function (t) { return 1 - Math.pow(1 - t, 3); };
    var counterIO = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          var el = entry.target;
          var raw = el.getAttribute("data-counter");
          var match = raw.match(/[\d.]+/);
          if (!match) return;
          var target = parseFloat(match[0]);
          var suffix = raw.replace(match[0], "");
          var isInt = target % 1 === 0;
          var duration = 1100;
          var start = null;
          var tick = function (ts) {
            if (start === null) start = ts;
            var p = Math.min(1, (ts - start) / duration);
            var value = target * easeOut(p);
            el.textContent = (isInt ? Math.round(value) : value.toFixed(1)) + suffix;
            if (p < 1) requestAnimationFrame(tick);
            else el.textContent = (isInt ? Math.round(target) : target.toFixed(1)) + suffix;
          };
          if (reduceMotion) {
            el.textContent = (isInt ? Math.round(target) : target.toFixed(1)) + suffix;
          } else {
            requestAnimationFrame(tick);
          }
          counterIO.unobserve(el);
        });
      },
      { threshold: 0.4 }
    );
    counters.forEach(function (el) { counterIO.observe(el); });
  }

  /* Soft parallax for animated hero backdrop */
  var heroAnim = document.querySelector(".hero-anim");
  if (heroAnim && !reduceMotion) {
    window.addEventListener("scroll", function () {
      var y = window.scrollY;
      if (y < window.innerHeight) {
        heroAnim.style.transform = "translateY(" + (y * 0.15) + "px)";
      }
    }, { passive: true });
  }

  /* ---------- Back to top ---------- */
  var toTop = document.querySelector(".to-top");
  if (toTop) {
    window.addEventListener("scroll", function () {
      toTop.classList.toggle("is-visible", window.scrollY > 600);
    }, { passive: true });
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ---------- Active nav link (fallback based on current path) ---------- */
  var current = window.location.pathname;
  document.querySelectorAll(".nav-links a").forEach(function (a) {
    if (a.getAttribute("href") === current) a.classList.add("active");
  });
});
