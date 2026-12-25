/* abity.co.uk motion: squishy buttons and switches, sliding choices, rolling scores, drag to reorder,
   a pulse or shake on marking,
   smooth drop-downs and a drawn tick on hand-in. Loaded by a11y.js (and by admin.html).
   Everything is skipped when the device or the accessibility panel asks for reduced motion. */
(function () {
  if (window.AbityFx || !Element.prototype.animate) return;
  window.AbityFx = true;
  var root = document.documentElement;
  var still = function () { return root.classList.contains("a11y-still") || matchMedia("(prefers-reduced-motion: reduce)").matches; };
  var OUT = "cubic-bezier(.22,1,.36,1)", SPRING = "cubic-bezier(.34,1.56,.64,1)";

  var css = document.createElement("style");
  css.textContent =
    // admin switches: the knob stretches while held, then springs across
    "button.sw::after{transition:transform .35s " + SPRING + ",width .15s}" +
    "button.sw:not(:disabled):active::after{width:29px}button.sw[aria-checked=true]:not(:disabled):active::after{transform:translateX(15px)}" +
    // accessibility panel tick boxes drawn as switches
    "#a11y-panel .toggle input[type=checkbox]{-webkit-appearance:none;appearance:none;position:relative;flex:none;width:50px;height:28px;margin:0;border-radius:999px;background:#cbd5e1;cursor:pointer;transition:background .2s}" +
    "#a11y-panel .toggle input[type=checkbox]::after{content:'';position:absolute;top:3px;left:3px;width:22px;height:22px;border-radius:11px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.3);transition:transform .35s " + SPRING + ",width .15s}" +
    "#a11y-panel .toggle input[type=checkbox]:checked{background:var(--navy,#1E3A5F)}#a11y-panel .toggle input[type=checkbox]:checked::after{transform:translateX(22px)}" +
    "#a11y-panel .toggle input[type=checkbox]:active::after{width:29px}#a11y-panel .toggle input[type=checkbox]:checked:active::after{transform:translateX(15px)}" +
    ".fx-grip{cursor:grab;touch-action:none;-webkit-user-select:none;user-select:none;padding:4px 6px;color:#94a3b8;font-size:20px;line-height:1}" +
    ".fx-lift{position:relative;z-index:5;cursor:grabbing;box-shadow:0 10px 24px rgba(15,23,42,.22)}" +
    ".fx-tick{display:block;width:72px;height:72px;margin:0 0 8px;fill:none;stroke:#16a34a;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}" +
    "@media (prefers-reduced-motion:reduce){button.sw::after,#a11y-panel .toggle input::after{transition:none}}";
  document.head.appendChild(css);

  /* 1. Buttons sink to 95% and spring back */
  var PRESS = "button,.btn,.les-b,a.lesson,.tile,.next-up,.board-hero.live,label.opt,.jump a,.past-c a";
  var held = null, anim = new WeakMap();
  function down(el) {
    if (!el || el.disabled || el.matches(".sw,.fx-grip") || still()) return;
    held = el;
    var to = el.offsetWidth > 320 ? ".98" : ".95";
    if (anim.has(el)) anim.get(el).cancel();
    anim.set(el, el.animate([{ scale: "1" }, { scale: to }], { duration: 90, easing: "ease-out", fill: "forwards" }));
  }
  function up() {
    var el = held; held = null;
    if (!el) return;
    var from = getComputedStyle(el).scale; if (from === "none") from = "1";
    if (anim.has(el)) anim.get(el).cancel();
    anim.set(el, el.animate([{ scale: from }, { scale: "1.035", offset: .45 }, { scale: ".99", offset: .75 }, { scale: "1" }], { duration: 420, easing: "ease-out" }));
  }
  document.addEventListener("pointerdown", function (e) { if (e.button === 0 && e.target.closest) down(e.target.closest(PRESS)); }, true);
  document.addEventListener("keydown", function (e) { if (!e.repeat && (e.key === "Enter" || e.key === " ") && e.target.closest) down(e.target.closest(PRESS)); }, true);
  ["pointerup", "pointercancel", "dragend", "keyup"].forEach(function (ev) { document.addEventListener(ev, up, true); });

  /* 2. Choices (True / False, sort it, writing mode, amounts): a blob squishes across to the new choice */
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("button[aria-pressed]");
    if (!b || still()) return;
    var was = [].filter.call(b.parentNode.children, function (x) { return x !== b && x.getAttribute("aria-pressed") === "true"; })[0];
    if (!was) return;
    var a = was.getBoundingClientRect();
    setTimeout(function () {
      if (b.getAttribute("aria-pressed") !== "true" || was.getAttribute("aria-pressed") === "true") return;
      var z = b.getBoundingClientRect(), blob = document.createElement("i");
      var box = function (r) { return { left: r.left + "px", top: r.top + "px", width: r.width + "px", height: r.height + "px" }; };
      var mid = { left: Math.min(a.left, z.left), top: Math.min(a.top, z.top) };
      mid.width = Math.max(a.right, z.right) - mid.left; mid.height = Math.max(a.bottom, z.bottom) - mid.top;
      if (Math.abs(a.top - z.top) < 2) { mid.top += a.height * .12; mid.height = a.height * .76; }
      blob.setAttribute("aria-hidden", "true");
      blob.style.cssText = "position:fixed;z-index:9990;pointer-events:none;border-radius:10px;background:var(--navy,#1E3A5F);opacity:.4";
      document.body.appendChild(blob);
      blob.animate([box(a), box(mid), box(z)], { duration: 320, easing: OUT, fill: "forwards" }).onfinish = function () {
        blob.animate([{ opacity: .4 }, { opacity: 0 }], { duration: 140 }).onfinish = function () { blob.remove(); };
      };
    }, 0);
  }, true);

  /* 3. Drop-downs open fast, then slow down */
  document.addEventListener("click", function (e) {
    var s = e.target.closest && e.target.closest("summary");
    var d = s && s.parentNode;
    if (!d || d.open || still()) return;
    var from = d.offsetHeight;
    setTimeout(function () {
      if (!d.open) return;
      var to = d.offsetHeight, was = d.style.overflow;
      d.style.overflow = "hidden";
      var run = d.animate([{ height: from + "px" }, { height: to + "px" }], { duration: 350, easing: OUT });
      run.onfinish = run.oncancel = function () { d.style.overflow = was; };
    }, 0);
  }, true);

  /* 4. Scores and progress: changed digits roll into place, 100ms apart */
  var ROLL = "#pg-t,#xptext,.summary .big,#submit-box .big,#prog-txt";
  function roll(el) {
    var text = el.textContent, old = el.fxText;
    if (text === old || el.firstElementChild && !el.fxRolled) return;
    el.fxText = text;
    if (still() || !/\d/.test(text) || (old === undefined && !el.matches(".big"))) return;
    var was = (old || "").match(/\d+/g) || [], n = 0, moved = 0;
    el.textContent = "";
    text.split(/(\d+)/).forEach(function (part, i) {
      if (!(i % 2)) return el.appendChild(document.createTextNode(part));
      var span = document.createElement("span");
      span.textContent = part; span.style.display = "inline-block";
      el.appendChild(span);
      if (was[n++] !== part) span.animate([{ translate: "0 .9em", opacity: 0 }, { translate: "0 -.12em", opacity: 1, offset: .7 }, { translate: "0 0", opacity: 1 }],
        { duration: 450, delay: 100 * moved++, easing: "ease-out", fill: "backwards" });
    });
    el.fxRolled = true;
  }

  /* 5. Handed in: the circle draws, then the tick */
  function tick(el) {
    if (el.fxTick || el.textContent.indexOf("Handed in") !== 0) return;
    el.fxTick = true;
    var NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg");
    svg.setAttribute("class", "fx-tick"); svg.setAttribute("viewBox", "0 0 72 72"); svg.setAttribute("aria-hidden", "true");
    svg.innerHTML = '<circle cx="36" cy="36" r="31" pathLength="1" transform="rotate(-90 36 36)"/><path d="M22 37l10 10 19-21" pathLength="1"/>';
    el.parentNode.insertBefore(svg, el);
    if (still()) return;
    [].forEach.call(svg.children, function (shape, i) {
      shape.style.strokeDasharray = "1";
      shape.animate([{ strokeDashoffset: 1, opacity: 0 }, { opacity: 1, offset: .02 }, { strokeDashoffset: 0, opacity: 1 }],
        { duration: i ? 200 : 270, delay: i ? 270 : 0, easing: OUT, fill: "both" });
    });
  }

  /* 6. Put in order: drag by the grip; the item lifts and the others slide out of the way */
  function grips() {
    [].forEach.call(document.querySelectorAll(".rank li"), function (li) {
      if (li.querySelector(".fx-grip")) return;
      var g = document.createElement("i");
      g.className = "fx-grip"; g.textContent = "≡"; g.title = "Drag to move"; g.setAttribute("aria-hidden", "true");
      li.insertBefore(g, li.firstChild);
    });
  }
  function slide(el, from) {
    var dy = from - el.offsetTop;
    if (dy && !still()) el.animate([{ translate: "0 " + dy + "px" }, { translate: "0 0" }], { duration: 200, easing: OUT });
  }
  document.addEventListener("pointerdown", function (e) {
    var g = e.target.closest && e.target.closest(".fx-grip");
    if (!g || e.button !== 0) return;
    var li = g.parentNode, ol = li.parentNode, arrows = li.querySelector("button");
    if (arrows && arrows.disabled) return;   // already marked
    e.preventDefault();
    var grab = e.clientY - li.getBoundingClientRect().top;
    li.classList.add("fx-lift");
    if (!still()) li.style.scale = "1.05";
    function move(ev) {
      li.style.translate = "0 0";
      var y = ev.clientY - grab, mid = y + li.offsetHeight / 2;
      // move the neighbours round the held item, so it stays in the document while being dragged
      var prev = li.previousElementSibling, next = li.nextElementSibling, other, r, was;
      if (prev && (r = prev.getBoundingClientRect()) && mid < r.top + r.height / 2) { other = prev; was = other.offsetTop; ol.insertBefore(other, next); slide(other, was); }
      else if (next && (r = next.getBoundingClientRect()) && mid > r.top + r.height / 2) { other = next; was = other.offsetTop; ol.insertBefore(other, li); slide(other, was); }
      li.style.translate = "0 " + (y - li.getBoundingClientRect().top) + "px";
    }
    function drop() {
      removeEventListener("pointermove", move); removeEventListener("pointerup", drop); removeEventListener("pointercancel", drop);
      var t = li.style.translate;
      li.style.translate = ""; li.style.scale = ""; li.classList.remove("fx-lift");
      if (t && !still()) li.animate([{ translate: t }, { translate: "0 0" }], { duration: 200, easing: SPRING });
      ol.dispatchEvent(new CustomEvent("abity:reorder", { bubbles: true }));
    }
    addEventListener("pointermove", move); addEventListener("pointerup", drop); addEventListener("pointercancel", drop);
  }, true);
  // arrow buttons slide too
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".rank [data-up],.rank [data-down]");
    if (!b) return;
    var items = [].slice.call(b.closest(".rank").children), tops = items.map(function (x) { return x.offsetTop; });
    setTimeout(function () { items.forEach(function (x, i) { slide(x, tops[i]); }); }, 0);
  }, true);

  /* 7. Marking: a right answer pops with a green pulse, a wrong one gives a gentle shake. No sound.
     Only answers marked after the student has tapped or typed, so saved work stays still on reload. */
  var RIGHT = "button.right,.opt.right,.row.right,select.right,.match button.done,.feedback.ok,.fb:not(.no):not(.part):not(.none):not(.hidden)";
  var WRONG = "button.wrong,.opt.wrong,.row.wrong,select.wrong,.mcq.got-wrong,.feedback.bad,.fb.no,.fb.none";
  var seen = new Set(), touched = false;
  ["pointerdown", "keydown"].forEach(function (ev) { document.addEventListener(ev, function () { if (!touched) { scan(); touched = true; } }, true); });
  function mark(el, right) {
    var box = el.closest("[id],[data-mcq]") || document.body;
    var key = [right, box.id || box.getAttribute("data-mcq"), el.tagName, [].indexOf.call(box.getElementsByTagName(el.tagName), el), el.textContent.slice(0, 80)].join("|");
    if (seen.has(key)) return;
    seen.add(key);
    if (!touched || still()) return;
    // when the student is wrong, the shown correct option doesn't celebrate
    if (right && el.matches(".opt") && el.parentNode.querySelector(".opt.wrong")) return;
    if (right) el.animate([{ scale: "1", boxShadow: "0 0 0 0 rgba(22,163,74,.55)" }, { scale: "1.035", offset: .35 }, { scale: "1", boxShadow: "0 0 0 12px rgba(22,163,74,0)" }], { duration: 550, easing: "ease-out" });
    else el.animate([0, -7, 6, -4, 2, 0].map(function (x) { return { translate: x + "px 0" }; }), { duration: 400, easing: "ease-in-out" });
  }

  function scan() {
    grips();
    [].forEach.call(document.querySelectorAll(ROLL), roll);
    [].forEach.call(document.querySelectorAll(RIGHT), function (el) { mark(el, true); });
    [].forEach.call(document.querySelectorAll(WRONG), function (el) { mark(el, false); });
    [].forEach.call(document.querySelectorAll("#handin h2,#submit-box .eyebrow"), tick);
  }
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ["class"] });
  scan();
})();
