/* Pillars FinCrime Advisory site behaviour. No dependencies except optional GSAP. */
(function () {
  "use strict";

  /* ------------------------------------------------------------------
     Leads are delivered by the Gushwork leads.js tag in each page <head>.
     formEndpoint / inbox are only used if that tag is ever removed.
  ------------------------------------------------------------------ */
  var CONFIG = {
    formEndpoint: "",
    inbox: "pillarsfincrimeadvisory@gmail.com",
    phone: "+12818251603"
  };

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var store = {
    get: function (k, t) { try { return (t || sessionStorage).getItem(k); } catch (e) { return null; } },
    set: function (k, v, t) { try { (t || sessionStorage).setItem(k, v); } catch (e) {} }
  };

  /* ---------- Attribution: capture UTM + referrer once per visitor ---------- */
  (function () {
    var p = new URLSearchParams(location.search), utm = {};
    ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "fbclid", "li_fat_id"].forEach(function (k) { if (p.get(k)) utm[k] = p.get(k); });
    if (Object.keys(utm).length) store.set("pfa_utm", JSON.stringify(utm), localStorage);
    if (!store.get("pfa_ref", localStorage)) store.set("pfa_ref", document.referrer || "direct", localStorage);
    if (!store.get("pfa_landing", localStorage)) store.set("pfa_landing", location.pathname, localStorage);
  })();

  /* ---------- Nav: solid once the hero leaves ---------- */
  var nav = $(".nav"), hero = $(".hero, .phero"), actionbar = $(".actionbar");
  if (nav && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(function (e) {
      var past = !e[0].isIntersecting;
      nav.classList.toggle("is-solid", past);
      if (actionbar) actionbar.classList.toggle("is-on", past);
    }, { rootMargin: "-" + (nav.offsetHeight + 8) + "px 0px 0px 0px" }).observe(hero);
  } else if (nav) { nav.classList.add("is-solid"); }

  /* ---------- Mega menu ---------- */
  var megaBtn = $("[data-mega-btn]"), mega = $("[data-mega]"), megaTimer;
  function setMega(open) {
    if (!megaBtn) return;
    megaBtn.setAttribute("aria-expanded", open ? "true" : "false");
    mega.classList.toggle("is-open", open);
  }
  if (megaBtn) {
    megaBtn.addEventListener("click", function () { setMega(megaBtn.getAttribute("aria-expanded") !== "true"); });
    var li = megaBtn.parentElement;
    li.addEventListener("mouseenter", function () { clearTimeout(megaTimer); setMega(true); });
    li.addEventListener("mouseleave", function () { megaTimer = setTimeout(function () { setMega(false); }, 160); });
    document.addEventListener("click", function (e) { if (!li.contains(e.target)) setMega(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && mega.classList.contains("is-open")) { setMega(false); megaBtn.focus(); } });
    li.addEventListener("focusout", function (e) { if (!li.contains(e.relatedTarget)) setMega(false); });
  }

  /* ---------- Mobile sheet ---------- */
  var sheet = $("[data-sheet]"), burger = $("[data-burger]");
  function setSheet(open) {
    if (!sheet) return;
    sheet.classList.toggle("is-open", open);
    sheet.setAttribute("aria-hidden", open ? "false" : "true");
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.style.overflow = open ? "hidden" : "";
    if (open) $("[data-sheet-close]").focus(); else burger.focus();
  }
  if (burger) {
    burger.addEventListener("click", function () { setSheet(true); });
    $("[data-sheet-close]").addEventListener("click", function () { setSheet(false); });
    $$("a", sheet).forEach(function (a) { a.addEventListener("click", function () { setSheet(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && sheet.classList.contains("is-open")) setSheet(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window && !reduce) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); ro.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    $$("[data-reveal]").forEach(function (el) { ro.observe(el); });
  } else { $$("[data-reveal]").forEach(function (el) { el.classList.add("is-in"); }); }

  /* ---------- Services tabs ---------- */
  $$("[data-tabs]").forEach(function (root) {
    var tabs = $$("[role=tab]", root);
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab, panel = document.getElementById(t.getAttribute("aria-controls"));
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        if (on) { panel.hidden = false; panel.classList.remove("is-entering"); void panel.offsetWidth; panel.classList.add("is-entering"); }
        else if (window.matchMedia("(min-width: 1061px)").matches) panel.hidden = true;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var n = e.key === "ArrowDown" || e.key === "ArrowRight" ? 1 : e.key === "ArrowUp" || e.key === "ArrowLeft" ? -1 : 0;
        if (n) { e.preventDefault(); select(tabs[(i + n + tabs.length) % tabs.length], true); }
      });
    });
    var mq = window.matchMedia("(min-width: 1061px)");
    function sync() { tabs.forEach(function (t) { var p = document.getElementById(t.getAttribute("aria-controls")); p.hidden = mq.matches ? t.getAttribute("aria-selected") !== "true" : false; }); }
    mq.addEventListener ? mq.addEventListener("change", sync) : mq.addListener(sync);
    sync();
  });

  /* ---------- Testimonial rail ---------- */
  $$("[data-rail]").forEach(function (rail) {
    var wrap = rail.closest("section");
    $$("[data-rail-dir]", wrap).forEach(function (b) {
      b.addEventListener("click", function () {
        var card = rail.firstElementChild, step = card ? card.getBoundingClientRect().width + 20 : 400;
        rail.scrollBy({ left: step * Number(b.getAttribute("data-rail-dir")), behavior: reduce ? "auto" : "smooth" });
      });
    });
  });

  /* ---------- Forms ---------- */
  function validEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }
  function setInvalid(field, bad) { if (field) field.classList.toggle("is-invalid", bad); }

  function collect(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = data[k] ? data[k] + ", " + v : v; });
    data.page = location.pathname;
    data.landing_page = store.get("pfa_landing", localStorage) || "";
    data.referrer = store.get("pfa_ref", localStorage) || "";
    var utm = store.get("pfa_utm", localStorage); if (utm) { try { Object.assign(data, JSON.parse(utm)); } catch (e) {} }
    var quiz = store.get("pfa_quiz"); if (quiz && !data.readiness_result) data.readiness_result = quiz;
    return data;
  }

  function mailtoFallback(data) {
    var lines = Object.keys(data).filter(function (k) { return data[k]; }).map(function (k) { return k.replace(/_/g, " ") + ": " + data[k]; });
    var subject = "Consultation request" + (data.company ? " - " + data.company : "");
    location.href = "mailto:" + CONFIG.inbox + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
  }

  /* Gushwork leads.js (in <head>) captures and sends every form tagged data-request-type.
     This handler runs first (capture phase): it blocks invalid submissions so incomplete
     leads never reach the dashboard, then shows our own success / error states. */
  var gw = !!document.querySelector('script[src*="leads.js"]');

  $$("form[data-lead]").forEach(function (form) {
    var card = form.closest(".form-card"), status = $(".form__status", form), btn = $("button[type=submit]", form);
    var needs = $("input[name=services_needed]", form), label = btn.innerHTML, timer = null;

    function syncNeeds() {
      if (!needs) return;
      var picked = $$("input[data-need]:checked", form).map(function (c) { return c.value; });
      if (picked.length || $$("input[data-need]", form).length) needs.value = picked.join(", ");
    }
    $$("input[data-need]", form).forEach(function (c) { c.addEventListener("change", syncNeeds); });
    syncNeeds();

    $$("input, select, textarea", form).forEach(function (el) {
      el.addEventListener("blur", function () { if (el.closest(".field.is-invalid")) check(el); });
      el.addEventListener("input", function () { if (el.closest(".field.is-invalid")) check(el); });
    });
    function check(el) {
      var f = el.closest(".field"), bad = false;
      if (el.required && !el.value.trim()) bad = true;
      if (el.type === "email" && el.value && !validEmail(el.value.trim())) bad = true;
      setInvalid(f, bad); return !bad;
    }
    function busy(on) { btn.disabled = on; btn.classList.toggle("is-loading", on); btn.innerHTML = on ? "Sending..." : label; }
    function done() {
      clearTimeout(timer); busy(false); card.classList.add("is-sent");
      if (window.dataLayer) window.dataLayer.push({ event: "lead_submit", form: form.getAttribute("data-lead") });
    }
    function fail() {
      clearTimeout(timer); busy(false);
      status.className = "form__status is-error";
      status.innerHTML = 'That did not go through. Please call <a href="tel:' + CONFIG.phone + '">281-825-1603</a> or email <a href="mailto:' + CONFIG.inbox + '">' + CONFIG.inbox + "</a>.";
    }

    form.addEventListener("gw-leads:submitted", done);

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      syncNeeds();
      var ok = true, first = null;
      $$("[required]", form).forEach(function (el) { if (!check(el)) { ok = false; first = first || el; } });
      if (!ok) { e.stopImmediatePropagation(); first.focus(); return; }
      status.className = "form__status";

      if (gw) {
        // leads.js sends the lead on this same event; wait for its confirmation.
        busy(true);
        timer = setTimeout(fail, 15000);
        return;
      }
      // Fallbacks when leads.js is absent: optional JSON endpoint, else the visitor's email app.
      var data = collect(form);
      if (!CONFIG.formEndpoint) { mailtoFallback(data); card.classList.add("is-sent"); return; }
      busy(true);
      fetch(CONFIG.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); done(); })
        .catch(fail);
    }, true);
  });

  /* ---------- Readiness check ---------- */
  var quiz = $("[data-quiz]");
  if (quiz) {
    var steps = $$(".quiz__step", quiz), qs = steps.filter(function (s) { return s.hasAttribute("data-q"); });
    var fill = $(".quiz__fill", quiz), count = $("[data-quiz-count]", quiz), back = $("[data-quiz-back]", quiz);
    var answers = new Array(qs.length), cur = 0;
    function show(i) {
      steps.forEach(function (s, j) { s.hidden = j !== i; s.classList.remove("is-in"); });
      void steps[i].offsetWidth; steps[i].classList.add("is-in");
      cur = i;
      var done = Math.min(i, qs.length);
      fill.style.transform = "scaleX(" + (done / qs.length) + ")";
      count.textContent = i < qs.length ? "Question " + (i + 1) + " of " + qs.length : "Your result";
      back.disabled = i === 0;
      var rs = $("[data-quiz-restart]", quiz); if (rs) rs.hidden = i < qs.length;
      var focusable = $(".opt, input, .result__score", steps[i]);
      if (focusable && i > 0) focusable.focus({ preventScroll: true });
    }
    qs.forEach(function (s, i) {
      $$(".opt", s).forEach(function (o) {
        o.addEventListener("click", function () {
          $$(".opt", s).forEach(function (x) { x.setAttribute("aria-pressed", x === o ? "true" : "false"); });
          answers[i] = Number(o.getAttribute("data-v"));
          setTimeout(function () { if (i + 1 < qs.length) show(i + 1); else result(); }, reduce ? 0 : 260);
        });
      });
    });
    back.addEventListener("click", function () { if (cur > 0) show(cur - 1); });
    function result() {
      var total = answers.reduce(function (a, b) { return a + b; }, 0), full = answers.filter(function (v) { return v === 2; }).length;
      var res = steps[steps.length - 1];
      $("[data-score]", res).textContent = full;
      var meter = $(".result__meter", res); meter.innerHTML = "";
      answers.forEach(function (v) { var i = document.createElement("i"); if (v === 2) i.className = "on"; else if (v === 1) i.className = "part"; meter.appendChild(i); });
      var tier = total >= 10 ? "strong" : total >= 6 ? "gaps" : "exposed";
      $$("[data-tier]", res).forEach(function (el) { el.hidden = el.getAttribute("data-tier") !== tier; });
      var gaps = $(".result__gaps", res); gaps.innerHTML = "";
      qs.forEach(function (s, i) {
        var sp = document.createElement("span"); sp.textContent = s.getAttribute("data-q");
        if (answers[i] === 2) sp.className = "good";
        gaps.appendChild(sp);
      });
      var summary = "Score " + total + "/12, " + full + "/6 fully in place. Gaps: " + qs.filter(function (s, i) { return answers[i] < 2; }).map(function (s) { return s.getAttribute("data-q"); }).join("; ");
      var hidden = $("input[name=readiness_result]", res); if (hidden) hidden.value = summary;
      store.set("pfa_quiz", summary);
      if (window.dataLayer) window.dataLayer.push({ event: "readiness_complete", score: total });
      show(steps.length - 1);
    }
    $$("[data-quiz-restart]", quiz).forEach(function (b) { b.addEventListener("click", function () { answers = new Array(qs.length); $$(".opt", quiz).forEach(function (x) { x.setAttribute("aria-pressed", "false"); }); show(0); }); });
    show(0);
  }

  /* ---------- Nudge: one dismissable prompt per session, past mid-page ---------- */
  var nudge = $("[data-nudge]"), trigger = $("[data-nudge-trigger]");
  if (nudge && trigger && !store.get("pfa_nudge") && "IntersectionObserver" in window) {
    var no = new IntersectionObserver(function (e) {
      if (e[0].isIntersecting && !store.get("pfa_quiz")) { nudge.classList.add("is-on"); no.disconnect(); }
    });
    no.observe(trigger);
    $(".nudge__x", nudge).addEventListener("click", function () { nudge.classList.remove("is-on"); store.set("pfa_nudge", "1"); });
    $$("a", nudge).forEach(function (a) { a.addEventListener("click", function () { nudge.classList.remove("is-on"); store.set("pfa_nudge", "1"); }); });
  }

  /* ---------- Hero video: fade in once frames are playing; none for reduced motion ---------- */
  var hv = $("[data-hero-video]");
  if (hv) {
    if (reduce) { hv.removeAttribute("autoplay"); hv.pause(); hv.remove(); }
    else {
      var ready = function () { hv.classList.add("is-ready"); };
      if (hv.readyState >= 3 && !hv.paused) ready();
      hv.addEventListener("playing", ready, { once: true });
      var p = hv.play && hv.play(); if (p && p.catch) p.catch(function () {});
    }
  }

  /* ---------- Year ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Motion (GSAP, optional) ---------- */
  if (reduce || !window.gsap) return;
  var gsap = window.gsap;
  if (window.ScrollTrigger) gsap.registerPlugin(window.ScrollTrigger);

  // Hero: the photo settles from a slight push-in while the copy rises in sequence.
  var heroImg = $(".hero__media, .phero__media img");
  if (heroImg) gsap.fromTo(heroImg, { scale: 1.12 }, { scale: 1, duration: 2.4, ease: "expo.out" });

  if (!window.ScrollTrigger) return;
  var mm = gsap.matchMedia();
  mm.add("(min-width: 1061px)", function () {
    // Five pillars: the columns rise from the plinth to carry the beam, in order.
    var cols = $$(".temple .col");
    if (cols.length) {
      gsap.from(cols, {
        scaleY: 0.18, opacity: 0, duration: 1.2, ease: "expo.out", stagger: 0.12,
        scrollTrigger: { trigger: ".temple", start: "top 78%", once: true }
      });
      gsap.from($$(".temple .col__shaft > *"), {
        opacity: 0, y: 12, duration: 0.6, ease: "power2.out", stagger: 0.03, delay: 0.5,
        scrollTrigger: { trigger: ".temple", start: "top 78%", once: true }
      });
      gsap.from(".temple__beam, .temple__pediment", { y: -30, opacity: 0, duration: 1, ease: "expo.out", scrollTrigger: { trigger: ".temple", start: "top 78%", once: true } });
    }
    // Process line draws as the steps scroll into view.
    var proc = $(".process");
    if (proc) gsap.fromTo(proc, { "--p": 0 }, { "--p": 1, ease: "none", scrollTrigger: { trigger: proc, start: "top 80%", end: "bottom 60%", scrub: 0.6 } });
  });
  // Large photos ease from a slight zoom as they enter, giving depth without parallax jank.
  $$(".split__media img, .founder__media .frame img, .tile--photo img").forEach(function (img) {
    gsap.fromTo(img, { scale: 1.12 }, { scale: 1, ease: "none", scrollTrigger: { trigger: img, start: "top bottom", end: "bottom 40%", scrub: 0.8 } });
  });
})();
