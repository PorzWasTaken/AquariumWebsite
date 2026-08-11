/**
 * Bangsaen Aquarium site — small progressive-enhancement script.
 * No dependencies. Handles the mobile nav toggle and, on the species
 * directory page, a lightweight client-side text filter.
 */
(function () {
  "use strict";

  function initNavToggle() {
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav) return;

    toggle.addEventListener("click", function () {
      var isOpen = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });

    // Collapse the mobile menu automatically if the viewport grows past
    // the breakpoint where nav is always visible.
    var mq = window.matchMedia("(min-width: 720px)");
    function handleBreakpoint(e) {
      if (e.matches) {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    }
    if (mq.addEventListener) {
      mq.addEventListener("change", handleBreakpoint);
    }
  }

  function initSpeciesFilter() {
    var input = document.getElementById("species-search");
    var cards = document.querySelectorAll("[data-species-card]");
    if (!input || !cards.length) return;

    var status = document.getElementById("species-search-status");

    input.addEventListener("input", function () {
      var term = input.value.trim().toLowerCase();
      var visibleCount = 0;

      cards.forEach(function (card) {
        var haystack = (card.getAttribute("data-search") || "").toLowerCase();
        var matches = haystack.indexOf(term) !== -1;
        card.hidden = !matches;
        if (matches) visibleCount += 1;
      });

      if (status) {
        status.textContent =
          term === ""
            ? "Showing all " + cards.length + " species."
            : "Showing " + visibleCount + " of " + cards.length + " species.";
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initNavToggle();
    initSpeciesFilter();
  });
})();
