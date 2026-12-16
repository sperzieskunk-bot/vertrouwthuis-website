/* VertrouwThuis — menu en formulieren */
(function () {
  "use strict";

  /* Formulieren gaan via Web3Forms (web3forms.com) als e-mail naar info@vertrouwthuis.nl.
     De sleutel is openbaar bedoeld; de ontvanger stel je in op app.web3forms.com.
     Leeg = nog niet gekoppeld; de site laat dan een nette melding zien. */
  var FORM_ENDPOINT = "https://api.web3forms.com/submit";
  var FORM_ACCESS_KEY = "28cc533a-8692-4961-b184-d9a8193ba7d6";
  var PHONE = "0182 239 399";

  var root = document.documentElement;

  // Menu op mobiel
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("hoofdmenu");
  function setMenu(open) {
    var bar = document.querySelector(".site-header");
    if (open && bar) nav.style.top = Math.max(0, bar.getBoundingClientRect().bottom) + "px";
    nav.classList.toggle("is-open", open);
    root.classList.toggle("menu-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.querySelector("use").setAttribute("href", "assets/img/icons.svg#" + (open ? "i-close" : "i-menu"));
    toggle.querySelector(".nav-toggle__label").textContent = open ? "Sluiten" : "Menu";
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setMenu(!nav.classList.contains("is-open")); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { setMenu(false); toggle.focus(); }
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    window.matchMedia("(min-width: 1000px)").addEventListener("change", function (m) { if (m.matches) setMenu(false); });
  }

  // Zachte lijn onder de header zodra je scrolt
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 4); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Jaartal in de footer
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Formulieren
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    var status = form.querySelector(".form-status");
    var button = form.querySelector("button[type=submit]");

    function show(state, text) {
      status.hidden = false;
      status.dataset.state = state;
      status.textContent = text;
      status.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var trap = form.querySelector(".hp input");
      if (trap && trap.value) return; // spam-bot

      if (!FORM_ENDPOINT) {
        show("info", "Dit formulier is nog niet gekoppeld. Bel ons op " + PHONE + " of mail naar info@vertrouwthuis.nl.");
        return;
      }

      var data = new FormData(form);
      data.delete("website");
      data.append("access_key", FORM_ACCESS_KEY);
      data.append("subject", "Website: " + form.dataset.form);
      data.append("from_name", "Website VertrouwThuis");
      data.append("Formulier", form.dataset.form);
      data.append("Pagina", location.href);

      var label = button.textContent;
      button.disabled = true;
      button.textContent = "Bezig met versturen…";
      var je = form.dataset.tone === "je"; // informele aanspreekvorm (ambulante begeleiding)
      show("info", je ? "Je bericht wordt verstuurd…" : "Uw bericht wordt verstuurd…");

      fetch(FORM_ENDPOINT, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); return r.json(); })
        .then(function (res) { if (!res || String(res.success) !== "true") throw new Error((res && res.message) || "niet verstuurd"); })
        .then(function () {
          form.reset();
          show("ok", je ? "Bedankt! Je bericht is verstuurd. We nemen zo snel mogelijk contact met je op."
                        : "Bedankt! Uw bericht is verstuurd. We nemen zo snel mogelijk contact met u op.");
        })
        .catch(function () {
          show("error", "Het versturen is niet gelukt. Probeer het later nog eens of bel ons op " + PHONE + ".");
        })
        .then(function () { button.disabled = false; button.textContent = label; });
    });
  });
})();
