// Lavender (light, the colours in the CSS) and Carbon (dark). The choice stays on this device.
// Carbon is worked out from the page's own colours, so new pages and widgets follow without extra CSS.
(function () {
  var MOON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z"/></svg>',
    SUN = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.5 1.5M6.5 17.5L5 19"/></svg>';
  var KEY = "abity-theme", dark = false, obs, btn;
  try { dark = localStorage.getItem(KEY) === "dark"; } catch (e) {}

  var FIXED = { "6a4af0": "#C8FF4D", "4e32c4": "#B4EB3C", "7b5cff": "#2DE2C4", "ebe7fd": "#232E22", "f2f0fa": "#0A0C0A" };
  var RE = /#(?:[0-9a-f]{8}|[0-9a-f]{6}|[0-9a-f]{3})\b|rgba?\([^)]*\)|(?<![-\w#.])(?:white|black)(?![-\w(])/gi;

  function parse(c) {
    var s = c.toLowerCase(), m;
    if (s === "white") return [255, 255, 255, 1];
    if (s === "black") return [0, 0, 0, 1];
    if (s[0] === "#") {
      s = s.slice(1); if (s.length === 3) s = s.replace(/./g, "$&$&");
      return [0, 2, 4].map(function (i) { return parseInt(s.substr(i, 2), 16); }).concat(s.length === 8 ? parseInt(s.substr(6), 16) / 255 : 1);
    }
    m = s.match(/[\d.]+/g); if (!m) return null;
    return [+m[0], +m[1], +m[2], m[3] === undefined ? 1 : +m[3]];
  }
  function hsl(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var x = Math.max(r, g, b), n = Math.min(r, g, b), l = (x + n) / 2, d = x - n, h = 0, s = 0;
    if (d) { s = d / (1 - Math.abs(2 * l - 1)); h = x === r ? ((g - b) / d + 6) % 6 : x === g ? (b - r) / d + 2 : (r - g) / d + 4; }
    return [h * 60, s, l];
  }
  function out(h, s, l, a) { return "hsla(" + Math.round(h) + "," + Math.round(s * 100) + "%," + Math.round(l * 100) + "%," + a + ")"; }

  // kind: text, line, or fill. onDark: the same rule paints a dark background, so light text stays light.
  function map(c, kind, onDark) {
    var v = parse(c); if (!v || v[3] === 0) return c;
    var key = v.slice(0, 3).map(function (n) { return (n < 16 ? "0" : "") + Math.round(n).toString(16); }).join("");
    var x = hsl(v[0], v[1], v[2]), h = x[0], s = x[1], l = x[2], a = v[3];
    if (FIXED[key] && a === 1 && !(kind === "text" && key === "f2f0fa")) return FIXED[key];
    var white = key === "ffffff";
    if (kind === "text") {
      if (white) return onDark ? c : "#0A0C0A";
      if (l < 0.25 && s < 0.6) return "#EEF3EE";
      if (s < 0.3) return "#AAB6AD";
      return out(h, Math.min(s, 0.9), Math.max(l, 0.68), a);
    }
    if (kind === "line") {
      if (white) return "#1C2420";
      if (s < 0.45 && (l > 0.6 || l < 0.3) || l > 0.85) return "#36433B";
      return out(h, s * 0.8, l < 0.55 ? 0.55 : 0.42, a);
    }
    if (white) return a === 1 ? "#1C2420" : "rgba(20,26,22," + a + ")";
    if (l > 0.85) return s < 0.6 || (h > 180 && h < 260) ? "#232D27" : out(h, 0.35, 0.16, a);
    if (l > 0.6) return s < 0.45 ? "#36433B" : c;
    if (l < 0.25) return "#141A16";
    return out(h, s, Math.max(l, 0.66), a);
  }
  function kindOf(p) {
    if (p === "color" || p === "fill" || p === "caret-color" || p === "-webkit-text-fill-color" || p === "--ink" || p === "--muted") return "text";
    if (/^(border|outline|stroke)/.test(p) || p === "--line" || p === "--field") return "line";
    if (/^--/.test(p) && !/(bg|soft|tint|card|wash)/.test(p)) return "text";
    return "fill";
  }
  function darken(css) {
    var bg = /(?:^|;)\s*background(?:-color)?\s*:\s*([^;]+)/i.exec(css), onDark = false;
    if (bg) {
      var first = (bg[1].match(RE) || [])[0], v = first && parse(first);
      if (v) onDark = hsl(v[0], v[1], v[2])[2] < 0.25;
    }
    // split on the semicolons that end declarations (not those inside url() data)
    return css.split(/;(?![^(]*\))/).map(function (d) {
      var i = d.indexOf(":"); if (i < 0) return d;
      var p = d.slice(0, i).trim().toLowerCase(), val = d.slice(i + 1);
      if (/shadow|mask|^content$|font/.test(p)) return d;
      return d.slice(0, i + 1) + val.replace(RE, function (c) { return map(c, kindOf(p), onDark); });
    }).join(";");
  }

  function rules(list) {
    [].forEach.call(list, function (r) {
      if (r.media && /print/.test(r.media.mediaText)) return;
      // the class board stays lavender in both themes
      if (r.selectorText && /board-hero|#boardbtn/.test(r.selectorText)) return;
      if (r.style) {
        if (dark && r._light === undefined) { r._light = r.style.cssText; r.style.cssText = darken(r._light); }
        else if (!dark && r._light !== undefined) { r.style.cssText = r._light; delete r._light; }
      }
      if (r.cssRules) rules(r.cssRules);
    });
  }
  function element(el) {
    if (!el.getAttribute || (el.closest && el.closest("#theme-btn"))) return;
    ["style", "fill", "stroke"].forEach(function (name) {
      var now = el.getAttribute(name), store = el._theme || (el._theme = {}), was = store[name];
      if (!dark) { if (was && now === was.to) el.setAttribute(name, was.from); delete store[name]; return; }
      if (!now || (was && now === was.to)) return;
      var to = name === "style" ? darken(now) : now.replace(RE, function (c) { return map(c, kindOf(name)); });
      if (to === now) return;
      store[name] = { from: now, to: to };
      el.setAttribute(name, to);
    });
  }
  function tree(node) { element(node); if (node.querySelectorAll) [].forEach.call(node.querySelectorAll("[style],[fill],[stroke]"), element); }
  function sheets() { [].forEach.call(document.styleSheets, function (s) { try { rules(s.cssRules); } catch (e) {} }); }

  function apply() {
    document.documentElement.setAttribute("data-theme", dark ? "dark" : "light");
    document.documentElement.style.colorScheme = dark ? "dark" : "light";
    sheets(); tree(document.documentElement);
    if (btn) { btn.innerHTML = dark ? SUN : MOON; btn.setAttribute("aria-label", dark ? "Switch to light colours" : "Switch to dark colours"); }
  }
  function watch() {
    obs = new MutationObserver(function (list) {
      var styles = false;
      list.forEach(function (m) {
        if (m.type === "attributes") return element(m.target);
        [].forEach.call(m.addedNodes, function (n) {
          if (n.nodeName === "STYLE" || n.nodeName === "LINK") { styles = true; if (n.nodeName === "LINK") n.addEventListener("load", sheets); }
          else if (n.nodeType === 1) tree(n);
        });
      });
      if (styles) sheets();
    });
    obs.observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ["style", "fill", "stroke"] });
  }
  function button() {
    var head = document.querySelector("header.top > div, header.bar > div");
    btn = document.createElement("button"); btn.type = "button"; btn.id = "theme-btn";
    btn.style.cssText = "all:unset;cursor:pointer;display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(127,127,127,.28);font-size:18px;flex:none;" +
      (head ? "margin-left:auto" : "position:fixed;top:10px;right:10px;z-index:9995");
    btn.addEventListener("click", function () { dark = !dark; try { localStorage.setItem(KEY, dark ? "dark" : "light"); } catch (e) {} apply(); });
    (head || document.body).appendChild(btn);
    apply();
  }

  apply(); watch();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", button); else button();
  addEventListener("load", sheets);
  // print in the light colours
  var wasDark;
  addEventListener("beforeprint", function () { wasDark = dark; dark = false; apply(); });
  addEventListener("afterprint", function () { dark = wasDark; apply(); });
})();
