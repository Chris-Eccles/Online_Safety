/* Teacher board: shared code for the three screens (teacher laptop, class screen, student device).
   Drawings are stored as percentages of the diagram's width and height (0 to 100), never pixels, so a circle drawn
   on a phone lands in the same place on the projector. */
(function () {
  "use strict";
  var SHAPES = [
    { k: "square", g: "■", c: "#2563eb", name: "Square" },
    { k: "circle", g: "●", c: "#dc2626", name: "Circle" },
    { k: "triangle", g: "▲", c: "#16a34a", name: "Triangle" },
    { k: "cross", g: "✖", c: "#d97706", name: "Cross" }
  ];
  var TF = [{ k: "true", g: "✔", c: "#15803d", name: "True" }, { k: "false", g: "✘", c: "#b91c1c", name: "False" }];
  var PENS = ["#e11d48", "#2563eb", "#111827"];
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); };

  function choices(mode) { return mode === "tf" ? TF : mode === "shapes" ? SHAPES : []; }

  // The scene's diagram, code or text. SVG goes in as an image, so nothing inside it can run.
  function media(m) {
    if (!m || !m.value) return "";
    if (m.type === "svg") return '<img class="bd-img" alt="' + esc(m.alt || "Diagram") + '" src="data:image/svg+xml;charset=utf-8,' + encodeURIComponent(m.value) + '">';
    if (m.type === "image") return /^\/[\w\-./]+$/.test(m.value) ? '<img class="bd-img" alt="' + esc(m.alt || "Diagram") + '" src="' + esc(m.value) + '">' : "";
    if (m.type === "code") return '<pre class="bd-code"><code>' + esc(m.value) + '</code></pre>';
    return '<div class="bd-text">' + esc(m.value) + '</div>';
  }
  // The stage: the media with a drawing canvas laid exactly over it
  function stage(sc, withCanvas) {
    return '<div class="bd-stage"><div class="bd-media">' + media(sc.media) + (withCanvas ? '<canvas class="bd-cv"></canvas>' : "") + '</div></div>';
  }
  // Make the canvas match the image's drawn size (call after the image loads and on resize)
  function fit(cv) {
    var box = cv.parentNode, img = box.querySelector(".bd-img, .bd-code, .bd-text"); if (!img) return null;
    var w = img.clientWidth, h = img.clientHeight, r = window.devicePixelRatio || 1;
    cv.style.left = img.offsetLeft + "px"; cv.style.top = img.offsetTop + "px"; cv.style.width = w + "px"; cv.style.height = h + "px";
    if (cv.width !== Math.round(w * r) || cv.height !== Math.round(h * r)) { cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    var ctx = cv.getContext("2d"); ctx.setTransform(r, 0, 0, r, 0, 0);
    return { ctx: ctx, W: w, H: h };
  }
  function drawStrokes(ctx, strokes, W, H, alpha, width) {
    ctx.save(); ctx.globalAlpha = alpha == null ? 1 : alpha; ctx.lineCap = "round"; ctx.lineJoin = "round";
    ctx.lineWidth = width || Math.max(3, W * 0.006);
    (strokes || []).forEach(function (s) {
      var p = s.p || s.points || []; if (!p.length) return;
      ctx.strokeStyle = /^#[0-9a-f]{6}$/i.test(s.c || s.color || "") ? (s.c || s.color) : PENS[0];
      ctx.beginPath(); ctx.moveTo(p[0][0] / 100 * W, p[0][1] / 100 * H);
      for (var i = 1; i < p.length; i++) ctx.lineTo(p[i][0] / 100 * W, p[i][1] / 100 * H);
      if (p.length === 1) ctx.lineTo(p[0][0] / 100 * W + 0.1, p[0][1] / 100 * H);
      ctx.stroke();
    });
    ctx.restore();
  }
  // Redraw a canvas whenever its image is ready or the window changes size
  function painter(cv, paint) {
    function go() { var f = fit(cv); if (f) { f.ctx.clearRect(0, 0, f.W, f.H); paint(f.ctx, f.W, f.H); } }
    var img = cv.parentNode.querySelector("img"); if (img && !img.complete) img.addEventListener("load", go);
    window.addEventListener("resize", go); go();
    return go;
  }
  // A bar chart of the answers, as HTML (clear on a projector, readable by screen readers)
  function chart(mode, counts, correct, labels) {
    var cs = choices(mode), tot = (counts || []).reduce(function (a, b) { return a + b; }, 0);
    return '<div class="bd-chart">' + cs.map(function (c, i) {
      var n = (counts || [])[i] || 0, pct = tot ? Math.round(100 * n / tot) : 0, ok = correct != null && Number(correct) === i;
      return '<div class="bd-bar' + (ok ? " ok" : correct != null ? " dim" : "") + '"><span class="bd-sh" style="color:' + c.c + '">' + c.g + '</span>' +
        '<span class="bd-lab">' + esc((labels && labels[i]) || c.name) + '</span><span class="bd-track"><i style="width:' + pct + '%;background:' + c.c + '"></i></span>' +
        '<b>' + n + '</b><small>' + pct + '%</small>' + (ok ? '<em>✓ Answer</em>' : "") + '</div>';
    }).join("") + '</div>';
  }
  // Check a deck file before it is uploaded
  function checkDeck(d) {
    var errs = [];
    if (!d || typeof d !== "object") return ["The file isn't a deck."];
    if (!d.title || String(d.title).length > 120) errs.push("The deck needs a title (up to 120 characters).");
    if (!Array.isArray(d.scenes) || !d.scenes.length || d.scenes.length > 60) errs.push("The deck needs 1 to 60 scenes.");
    (d.scenes || []).forEach(function (s, i) {
      var n = "Scene " + (i + 1) + ": ";
      if (!s.title) errs.push(n + "needs a title.");
      if (["display", "shapes", "tf", "draw"].indexOf(s.mode || "display") < 0) errs.push(n + "mode must be display, shapes, tf or draw.");
      if (s.media && ["svg", "image", "code", "text"].indexOf(s.media.type) < 0) errs.push(n + "media type must be svg, image, code or text.");
      if (s.mode === "draw" && !(s.media && (s.media.type === "svg" || s.media.type === "image"))) errs.push(n + "a drawing scene needs a diagram (svg or image).");
      if (s.correct != null && !((s.mode === "shapes" && s.correct >= 0 && s.correct <= 3) || (s.mode === "tf" && (s.correct === 0 || s.correct === 1)))) errs.push(n + "correct must be 0-3 for shapes or 0 (true) / 1 (false).");
      if (s.options && (!Array.isArray(s.options) || s.options.length !== 4)) errs.push(n + "options must be a list of four labels.");
    });
    return errs;
  }
  window.Board = { SHAPES: SHAPES, TF: TF, PENS: PENS, esc: esc, choices: choices, media: media, stage: stage, fit: fit,
    drawStrokes: drawStrokes, painter: painter, chart: chart, checkDeck: checkDeck };
})();
