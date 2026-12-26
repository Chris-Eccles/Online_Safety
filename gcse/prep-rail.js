/* Prep sidebar: the worksheet's rail (rail.css) on prep pages. It only presses the controls the prep already has
   (mission tabs, Worksheet, Class board, accessibility, light or dark), so how they work is unchanged. */
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  var svg = function (d) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>'; };
  var I = { chev: '<path d="M9 6l6 6-6 6"/>', back: '<path d="M11 6l-6 6 6 6M5 12h14"/>', list: '<path d="M5 6h14M5 12h14M5 18h14"/>',
    ws: '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7"/>', board: '<path d="M3 5h18v11H3zM9 20h6M12 16v4"/>',
    a11y: '<circle cx="12" cy="5" r="1.6"/><path d="M5 9h14M12 9v6M12 15l-3 6M12 15l3 6"/>', theme: '<path d="M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z"/>',
    more: '<circle cx="5" cy="12" r="1.4"/><circle cx="12" cy="12" r="1.4"/><circle cx="19" cy="12" r="1.4"/>' };
  function item(act, label, icon, cls) {
    return '<button type="button" class="rit ' + (cls || "") + '" data-act="' + act + '" title="' + label + '"><span class="ric">' + (icon || svg(I[act])) + '</span><span class="rlb">' + label + '</span></button>';
  }
  var chips = [].slice.call(document.querySelectorAll("#chips .chip"));
  var names = chips.map(function (c) { return c.textContent.replace(c.querySelector(".n").textContent, ""); });
  var home = $("header.top .brand > a");
  var links = (home ? item("back", "My work") : "") + ($("#wsbtn") && !$("#wsbtn").hidden ? item("ws", "Worksheet") : "") +
    ($("#boardbtn") ? item("board", "Class board") : "");
  var looks = item("a11y", "Accessibility") + item("theme", "Light or dark");

  var nav = document.createElement("nav"); nav.id = "rail"; nav.setAttribute("aria-label", "Prep");
  nav.innerHTML = '<div class="rhead"><div class="rring" role="img"><span></span></div><button type="button" id="rtog" data-act="tog">' + svg(I.chev) + '</button></div>' +
    '<p class="rcap">Missions</p>' + names.map(function (n, i) { return item("page", n, "<b></b>", "pg rdesk"); }).join("") +
    '<div class="rgrow"></div><hr><div class="rtools rdesk">' + links + looks + '</div>' +
    item("list", "Missions", "", "rphone") + item("ws", "Worksheet", "", "rphone") + item("board", "Board", "", "rphone") + item("more", "More", "", "rphone");
  var sheet = document.createElement("div"); sheet.id = "rail-sheet"; sheet.hidden = true;
  var bar = document.createElement("div"); bar.className = "rbar"; bar.innerHTML = "<i></i>";
  document.body.append(nav, sheet, bar);
  document.body.classList.add("has-rail", "prep-rail");

  var open; try { open = localStorage.getItem("abity-rail"); } catch (e) {}
  setOpen(open ? open === "1" : window.innerWidth >= 1100);
  function setOpen(o) {
    document.body.classList.toggle("rail-open", o);
    var t = $("#rtog"); t.setAttribute("aria-expanded", o); t.setAttribute("aria-label", o ? "Close the sidebar" : "Open the sidebar");
    window.dispatchEvent(new Event("resize"));
  }

  function sync() {
    document.querySelectorAll("#rail .pg,#rail-sheet .pg").forEach(function (b) {
      var i = +b.dataset.i, done = chips[i].classList.contains("done"), on = chips[i].classList.contains("on");
      b.classList.toggle("done", done); b.classList.toggle("on", on);
      if (on) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
      b.querySelector("b").textContent = done ? "✓" : i + 1;
      b.setAttribute("aria-label", names[i] + (done ? ", finished" : ""));
    });
    // grey until the teacher opens it, like the buttons in the header
    ["ws", "board"].forEach(function (a) {
      var src = $(a === "ws" ? "#wsbtn" : "#boardbtn");
      document.querySelectorAll('[data-act="' + a + '"]').forEach(function (b) {
        b.hidden = !src || src.hidden; var shut = !!src && src.classList.contains("shut");
        b.style.opacity = shut ? ".45" : ""; b.setAttribute("aria-disabled", shut); b.title = (src && src.title) || "";
      });
    });
    var w = parseFloat($("#xpbar").style.width) || 0, ring = $(".rring");
    ring.style.setProperty("--p", w); ring.firstChild.textContent = Math.round(w) + "%";
    ring.title = $("#xptext").textContent; ring.setAttribute("aria-label", "Progress: " + $("#xptext").textContent);
    bar.firstChild.style.width = w + "%";
  }
  [].forEach.call(nav.querySelectorAll(".pg"), function (b, i) { b.dataset.i = i; });
  var mo = new MutationObserver(sync);
  mo.observe($("#chips"), { subtree: true, attributes: true, attributeFilter: ["class"] });
  mo.observe($("#xpbar"), { attributes: true, attributeFilter: ["style"] });
  ["#wsbtn", "#boardbtn"].forEach(function (s) { if ($(s)) mo.observe($(s), { attributes: true, attributeFilter: ["class", "hidden", "title"] }); });
  sync();

  function press(s) { var el = $(s); if (el) el.click(); }
  function fill(which) {
    sheet.innerHTML = which === "list" ? names.map(function (n, i) { return item("page", n, "<b></b>", "pg").replace("<button", '<button data-i="' + i + '"'); }).join("")
      : (home ? item("back", "My work") : "") + looks;
    sheet.dataset.which = which; sync();
  }
  function act(e) {
    var b = e.target.closest("[data-act]"); if (!b) return;
    e.stopPropagation();
    var a = b.dataset.act;
    if (a === "tog") { var o = !document.body.classList.contains("rail-open"); try { localStorage.setItem("abity-rail", o ? "1" : "0"); } catch (err) {} return setOpen(o); }
    if (a === "list" || a === "more") { var shut = !sheet.hidden && sheet.dataset.which === a; fill(a); sheet.hidden = shut; return; }
    sheet.hidden = true;
    if (a === "page") chips[+b.dataset.i].click();
    else if (a === "back") location.href = home.href;
    else if (a === "ws") press("#wsbtn");
    else if (a === "board") press("#boardbtn");
    else if (a === "a11y") press("#a11y-btn");
    else if (a === "theme") press("#theme-btn");
  }
  nav.addEventListener("click", act); sheet.addEventListener("click", act);
  document.addEventListener("click", function (e) { if (!e.target.closest("#rail,#rail-sheet")) sheet.hidden = true; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") sheet.hidden = true; });
})();
