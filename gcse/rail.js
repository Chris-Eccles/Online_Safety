/* Worksheet sidebar. It only presses the controls the worksheet already has (page tabs, Finish later, Ask the teacher,
   accessibility, light or dark, hand in), so how they work is unchanged. Loaded by ws.js once a worksheet is built. */
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  var svg = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>'; };
  var I = { chev: '<path d="M9 6l6 6-6 6"/>', all: '<path d="M5 6h14M5 12h14M5 18h14"/>', back: '<path d="M11 6l-6 6 6 6M5 12h14"/>',
    save: '<path d="M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"/>', ask: '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M10 9a2 2 0 113 1.7c-.7.4-1 .7-1 1.3M12 14h.01"/>',
    a11y: '<circle cx="12" cy="5" r="1.6"/><path d="M5 9h14M12 9v6M12 15l-3 6M12 15l3 6"/>', theme: '<path d="M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z"/>',
    hand: '<path d="M4 12l16-8-6 16-3-6z"/>', more: '<circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/>' };
  function item(act, label, icon, cls) {
    return '<button type="button" class="rit ' + (cls || "") + '" data-act="' + act + '" title="' + label + '"><span class="ric">' + (icon || svg(I[act])) + '</span><span class="rlb">' + label + '</span></button>';
  }
  var pager = $(".pager"), tabs = pager ? [].slice.call(pager.querySelectorAll("li button")) : [];
  var names = tabs.map(function (b) { return b.textContent.replace(b.querySelector("span").textContent, ""); });
  var prep = $("header.top .brand > a");
  var tools = (prep ? item("back", "Back to prep") : "") + item("save", "Finish later") + ($("#ask-btn") ? item("ask", "Ask the teacher") : "") +
    item("a11y", "Accessibility") + item("theme", "Light or dark") + item("hand", "Hand in", "", "hand");

  var nav = document.createElement("nav"); nav.id = "rail"; nav.setAttribute("aria-label", "Worksheet");
  nav.innerHTML = '<div class="rhead"><div class="rring" role="img"><span></span></div><button type="button" id="rtog" data-act="tog">' + svg(I.chev) + '</button></div>' +
    (tabs.length ? '<p class="rcap">Pages</p>' + names.map(function (n, i) { return item("page", n, "<b></b>", "pg"); }).join("") + item("all", "Show all", "", "rdesk") : "") +
    '<div class="rgrow"></div><hr><div class="rtools rdesk">' + tools + '</div>' + item("more", "More", "", "rphone");
  var sheet = document.createElement("div"); sheet.id = "rail-sheet"; sheet.hidden = true;
  sheet.innerHTML = (tabs.length ? item("all", "Show all") : "") + tools;
  var toast = document.createElement("div"); toast.id = "rail-toast"; toast.setAttribute("role", "status");
  var bar = document.createElement("div"); bar.className = "rbar"; bar.innerHTML = "<i></i>";
  document.body.append(nav, sheet, toast, bar);
  document.body.classList.add("has-rail");

  // Open to start with on desktops; the student's own choice is remembered
  var open; try { open = localStorage.getItem("abity-rail"); } catch (e) {}
  setOpen(open ? open === "1" : window.innerWidth >= 1100);
  // The page takes its new width in one step, then glides there. Animating the padding re-wrapped the text on every frame.
  function glide(change) {
    var still = matchMedia("(prefers-reduced-motion: reduce)").matches || document.documentElement.classList.contains("a11y-still");
    var parts = [].slice.call(document.querySelectorAll("body > header, body > main, body > footer, body > p"));
    var mid = function (el) { var r = el.getBoundingClientRect(); return r.left + r.width / 2; };
    // keep whatever the student is reading at the same height on screen
    var anchor = window.scrollY > 0 && [].filter.call(document.querySelectorAll("main > *, main .page > *"), function (el) { var r = el.getBoundingClientRect(); return r.height && r.top >= 0; })[0];
    var top = anchor && anchor.getBoundingClientRect().top, from = parts.map(mid);
    change();
    if (anchor) window.scrollBy({ top: anchor.getBoundingClientRect().top - top, behavior: "instant" });
    if (still) return;
    parts.forEach(function (el, i) {
      var dx = from[i] - mid(el);
      if (dx && el.animate) el.animate([{ transform: "translateX(" + dx + "px)" }, { transform: "none" }], { duration: 280, easing: "cubic-bezier(.2,.8,.2,1)" });
    });
  }
  function setOpen(o) {
    glide(function () { document.body.classList.toggle("rail-open", o); });
    var t = $("#rtog"); t.setAttribute("aria-expanded", o); t.setAttribute("aria-label", o ? "Close the sidebar" : "Open the sidebar");
    window.dispatchEvent(new Event("resize"));
  }

  var pgs = [].slice.call(nav.querySelectorAll(".pg"));
  function sync() {
    var one = !!pager && !$("main").classList.contains("paged");
    pgs.forEach(function (b, i) {
      var done = tabs[i].classList.contains("done"), on = tabs[i].getAttribute("aria-current") === "page";
      b.classList.toggle("done", done); b.classList.toggle("on", on);
      if (on) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
      b.querySelector("b").textContent = done ? "✓" : i + 1;
      b.setAttribute("aria-label", names[i] + (done ? ", finished" : ""));
    });
    document.querySelectorAll('#rail [data-act="all"],#rail-sheet [data-act="all"]').forEach(function (b) {
      b.classList.toggle("on", one); b.querySelector(".rlb").textContent = one ? "One page" : "Show all"; b.title = one ? "Show one page at a time" : "Show all on one page";
    });
    var w = parseFloat($("#pg").style.width) || 0, ring = $(".rring");
    ring.style.setProperty("--p", w); ring.firstChild.textContent = Math.round(w) + "%";
    ring.title = $("#pg-t").textContent; ring.setAttribute("aria-label", "Progress: " + $("#pg-t").textContent);
    bar.firstChild.style.width = w + "%";
    var ask = $("#ask-btn"), has = !!ask && ask.classList.contains("has");
    document.querySelectorAll('[data-act="ask"],[data-act="more"]').forEach(function (b) { b.classList.toggle("dot", has); });
  }
  var mo = new MutationObserver(sync);
  if (pager) { mo.observe(pager, { subtree: true, attributes: true, attributeFilter: ["class", "aria-current"] }); mo.observe($("main"), { attributes: true, attributeFilter: ["class"] }); }
  mo.observe($("#pg"), { attributes: true, attributeFilter: ["style"] });
  mo.observe($("#pg-t"), { childList: true });
  if ($("#ask-btn")) mo.observe($("#ask-btn"), { attributes: true, attributeFilter: ["class"] });
  sync();

  var timer;
  function say(m) { toast.textContent = m; toast.classList.add("show"); clearTimeout(timer); timer = setTimeout(function () { toast.classList.remove("show"); }, 3200); }
  function press(s) { var el = $(s); if (el) el.click(); }
  // Hand in appears on the last page once every question is checked; until then, show what is left
  function handIn() {
    var one = !$("main").classList.contains("paged");
    if (tabs.length && !one) tabs[tabs.length - 1].click();
    var box = $("#handin"), left = document.querySelectorAll(".todo button").length;
    var to = box || (left ? $(".todo") : $("#summary"));
    if (!box) say("Check every question first, then you can hand in.");
    setTimeout(function () { to.scrollIntoView({ behavior: "smooth", block: "center" }); }, 60);
  }
  function act(e) {
    var b = e.target.closest("[data-act]"); if (!b) return;
    e.stopPropagation();
    var a = b.dataset.act;
    if (a === "tog") { var o = !document.body.classList.contains("rail-open"); try { localStorage.setItem("abity-rail", o ? "1" : "0"); } catch (err) {} return setOpen(o); }
    if (a === "more") { sheet.hidden = !sheet.hidden; b.setAttribute("aria-expanded", !sheet.hidden); return; }
    sheet.hidden = true;
    if (a === "page") tabs[pgs.indexOf(b)].click();
    else if (a === "all") { press(".pager .onepage"); window.scrollTo(0, 0); }
    else if (a === "back") location.href = prep.href;
    else if (a === "save") press("#fl-btn");
    else if (a === "ask") press("#ask-btn");
    else if (a === "a11y") press("#a11y-btn");
    else if (a === "theme") press("#theme-btn");
    else if (a === "hand") handIn();
  }
  nav.addEventListener("click", act); sheet.addEventListener("click", act);
  document.addEventListener("click", function (e) { if (!e.target.closest("#rail,#rail-sheet")) sheet.hidden = true; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") sheet.hidden = true; });
})();
