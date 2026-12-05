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
  // "compare" puts two items side by side: { type: "compare", left: { title, value, code }, right: { ... } }
  function media(m) {
    if (m && m.type === "compare") {
      var side = function (x) { x = x || {};
        return '<div class="bd-side"><h3>' + esc(x.title || "") + '</h3>' + (x.code ? '<pre class="bd-code"><code>' + esc(x.value || "") + '</code></pre>' : '<div class="bd-text">' + esc(x.value || "") + '</div>') + '</div>'; };
      return '<div class="bd-compare">' + side(m.left) + side(m.right) + '</div>';
    }
    if (!m || !m.value) return "";
    if (m.type === "svg") return '<img class="bd-img" alt="' + esc(m.alt || "Diagram") + '" src="data:image/svg+xml;charset=utf-8,' + encodeURIComponent(m.value) + '">';
    if (m.type === "image") return /^\/[\w\-./]+$/.test(m.value) ? '<img class="bd-img" alt="' + esc(m.alt || "Diagram") + '" src="' + esc(m.value) + '">' : "";
    if (m.type === "code") return '<pre class="bd-code"><code>' + esc(m.value) + '</code></pre>';
    return '<div class="bd-text">' + esc(m.value) + '</div>';
  }
  // The stage: the media with a drawing canvas laid exactly over it
  function stage(sc, withCanvas) {
    if (!withCanvas && !media(sc.media)) return "";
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
  // ---------- typed answers (the same rules as abity.board_norm and abity.board_match in the database) ----------
  function norm(t) { return String(t == null ? "" : t).trim().replace(/\s+/g, " ").toLowerCase().replace(/\s*[.!?]+$/, ""); }
  function wrongAnswers(w) { return Array.isArray(w.answers) ? w.answers : w.answer ? [w.answer] : []; }
  // ok (accepted, or marked correct by hand), a listed wrong answer, or other
  function match(sc, marks, t) {
    var n = norm(t);
    if ((sc.accept || []).some(function (a) { return norm(a) === n; }) || (marks || []).indexOf(n) >= 0) return { kind: "ok", ord: 0 };
    var ws = sc.wrong || [];
    for (var i = 0; i < ws.length; i++) if (wrongAnswers(ws[i]).some(function (a) { return a && norm(a) === n; })) return { kind: "wrong", ord: i + 1, w: ws[i] };
    return { kind: "other", ord: 999 };
  }
  // Typed answers grouped for the teacher: correct, each listed wrong answer, then each different "other" answer
  function typedGroups(sc, marks, who) {
    var g = {}, order = [];
    (who || []).forEach(function (p) {
      if (p.text == null) return;
      var m = match(sc, marks, p.text), k = m.kind === "other" ? "o:" + norm(p.text) : m.kind + ":" + m.ord;
      if (!g[k]) { g[k] = { kind: m.kind, ord: m.ord, key: k, label: m.kind === "ok" ? "Correct" : m.kind === "wrong" ? wrongAnswers(m.w)[0] : p.text,
        misconception: m.w ? m.w.misconception || "" : "", norm: norm(p.text), marked: m.kind === "ok" && (marks || []).indexOf(norm(p.text)) >= 0 && !(sc.accept || []).some(function (a) { return norm(a) === norm(p.text); }), people: [] }; order.push(k); }
      g[k].people.push(p);
    });
    return order.map(function (k) { return g[k]; }).sort(function (a, b) { return a.ord - b.ord || b.people.length - a.people.length || (a.label < b.label ? -1 : 1); });
  }
  // One line: "18 correct, 6 said 'stores data permanently', 4 other"
  function summary(groups) {
    var ok = 0, other = 0, parts = [];
    groups.forEach(function (x) { if (x.kind === "ok") ok += x.people.length; else if (x.kind === "other") other += x.people.length; });
    parts.push(ok + " correct");
    groups.forEach(function (x) { if (x.kind === "wrong") parts.push(x.people.length + " said '" + x.label + "'"); });
    if (other) parts.push(other + " other");
    return parts.join(", ");
  }

  // ---------- routes ----------
  var TRIGGER_ORDER = { wrong: 0, split: 1, correct: 2 };
  // Which of a question's routes the results trigger, strongest first: a targeted misconception, then split, then skip ahead
  function routes(sc, counts, who, marks) {
    var rs = sc.routes || [], mode = sc.mode, total = 0, right = 0, shares = [], byMis = {}, byAnswer = {};
    if (mode === "type") {
      var gs = typedGroups(sc, marks, who);
      gs.forEach(function (x) {
        var n = x.people.length; total += n; shares.push(n);
        if (x.kind === "ok") right += n;
        if (x.kind === "wrong") { byAnswer[x.ord - 1] = (byAnswer[x.ord - 1] || 0) + n; if (x.misconception) byMis[x.misconception] = (byMis[x.misconception] || 0) + n; }
      });
    } else {
      (counts || []).forEach(function (n, i) {
        total += n; shares.push(n); byAnswer[i] = n;
        if (sc.correct != null && Number(sc.correct) === i) right += n;
        var mis = (sc.misconceptions || [])[i]; if (mis) byMis[mis] = (byMis[mis] || 0) + n;
      });
    }
    var pct = function (n) { return total ? Math.round(100 * n / total) : 0; };
    var top = shares.length ? Math.max.apply(null, shares) : 0;
    var out = rs.map(function (r, i) {
      var t = r.trigger || {}, fired = false, why = "", share = 0;
      if (!total) return { i: i, r: r, fired: false, why: "No answers yet." };
      if (t.type === "correct") {
        share = pct(right); fired = share >= Number(t.min); why = share + "% correct (route at " + t.min + "% or more)";
      } else if (t.type === "wrong") {
        var wi = mode === "type" ? (sc.wrong || []).findIndex(function (w) { return wrongAnswers(w).some(function (a) { return norm(a) === norm(t.answer); }); }) : Number(t.answer);
        var n = t.misconception != null ? (byMis[t.misconception] || 0) : (byAnswer[wi] || 0);
        share = pct(n); fired = share >= Number(t.min);
        why = share + "% " + (t.misconception != null ? "showed this misconception" : mode === "type" ? "said '" + t.answer + "'" : "chose " + label(sc, Number(t.answer))) + " (route at " + t.min + "% or more)";
      } else if (t.type === "split") {
        share = pct(top); fired = share <= Number(t.max); why = "Most popular answer: " + share + "% (route when no answer is above " + t.max + "%)";
      }
      return { i: i, r: r, fired: fired, why: why, share: share };
    });
    var fired = out.filter(function (x) { return x.fired; }).sort(function (a, b) {
      return (TRIGGER_ORDER[a.r.trigger.type] - TRIGGER_ORDER[b.r.trigger.type]) || (b.share - a.share); });
    return { total: total, right: right, pct: pct(right), fired: fired, others: out.filter(function (x) { return !x.fired; }) };
  }
  function label(sc, i) { var c = choices(sc.mode)[i]; return c ? c.g + " " + ((sc.options && sc.options[i]) || c.name) : "option " + (i + 1); }

  // Typed answers grouped for the class screen (no names): from abity.board_groups
  function groupChart(groups, total) {
    total = total || (groups || []).reduce(function (a, b) { return a + b.n; }, 0);
    return '<div class="bd-chart">' + (groups || []).map(function (x) {
      var pct = total ? Math.round(100 * x.n / total) : 0, col = x.kind === "ok" ? "#15803d" : x.kind === "wrong" ? "#b91c1c" : "#64748b";
      return '<div class="bd-bar typed' + (x.kind === "ok" ? " ok" : "") + '"><span class="bd-lab">' + esc(x.kind === "wrong" ? "'" + x.label + "'" : x.label) + '</span><span class="bd-track"><i style="width:' + pct + '%;background:' + col + '"></i></span>' +
        '<b>' + x.n + '</b><small>' + pct + '%</small></div>';
    }).join("") + '</div>';
  }
  // Worked solution steps revealed so far
  function steps(list, of) {
    if (!list) return "";
    return '<ol class="bd-steps">' + list.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join("") + '</ol>' +
      (of && list.length < of ? '<p class="bd-meta bd-more">Step ' + list.length + ' of ' + of + '</p>' : "");
  }

  var SECTIONS = [["hinge", "Hinge Questions"], ["deeper", "Going Deeper"], ["modelled", "Modelled Exam Answer"], ["compare", "Compare and Contrast"], ["bridge", "Bridge Task"], ["exit", "Exit Check"]];

  // Check one question or slide (a route's check question uses the same rules, but can't have routes of its own)
  function checkScene(s, n, errs, isCheck) {
    var mode = s.mode || "display";
    if (!s.title && !isCheck) errs.push(n + "needs a title.");
    if (["display", "shapes", "tf", "draw", "type"].indexOf(mode) < 0) errs.push(n + "mode must be display, shapes, tf, draw or type.");
    if (s.media && ["svg", "image", "code", "text", "compare"].indexOf(s.media.type) < 0) errs.push(n + "media type must be svg, image, code, text or compare.");
    if (s.media && s.media.type === "compare" && !(s.media.left && s.media.right)) errs.push(n + "a compare needs left and right.");
    if (mode === "draw" && !(s.media && (s.media.type === "svg" || s.media.type === "image"))) errs.push(n + "a drawing scene needs a diagram (svg or image).");
    if (s.correct != null && !((mode === "shapes" && s.correct >= 0 && s.correct <= 3) || (mode === "tf" && (s.correct === 0 || s.correct === 1)))) errs.push(n + "correct must be 0-3 for shapes or 0 (true) / 1 (false).");
    if (s.options && (!Array.isArray(s.options) || s.options.length !== 4)) errs.push(n + "options must be a list of four labels.");
    if (s.misconceptions != null && (!Array.isArray(s.misconceptions) || s.misconceptions.length > 4)) errs.push(n + "misconceptions must be a list with one entry per option.");
    if (s.minutes != null && !(s.minutes > 0 && s.minutes <= 60)) errs.push(n + "minutes must be between 1 and 60.");
    if (s.long != null && typeof s.long !== "boolean") errs.push(n + "long must be true or false.");
    if (mode === "type") {
      if (!s.prompt) errs.push(n + "a typed question needs a prompt.");
      if (!s.long && (!Array.isArray(s.accept) || !s.accept.length)) errs.push(n + "a typed question needs a list of accepted answers (or \"long\": true for an explain answer).");
      if (s.wrong != null && !Array.isArray(s.wrong)) errs.push(n + "wrong must be a list.");
      (s.wrong || []).forEach(function (w, j) { if (!wrongAnswers(w).length) errs.push(n + "wrong answer " + (j + 1) + " needs answers."); });
    }
    if (s.info != null && typeof s.info !== "string") errs.push(n + "info must be text.");
    if (s.steps != null && (!Array.isArray(s.steps) || s.steps.some(function (x) { return typeof x !== "string"; }))) errs.push(n + "steps must be a list of text.");
    if (s.section != null && !SECTIONS.some(function (x) { return x[0] === s.section; })) errs.push(n + "section must be hinge, deeper, modelled, compare, bridge or exit.");
    if (s.routes != null) {
      if (isCheck) { errs.push(n + "a check question can't have routes."); return; }
      if (!Array.isArray(s.routes)) { errs.push(n + "routes must be a list."); return; }
      if (["shapes", "tf", "type"].indexOf(mode) < 0) errs.push(n + "routes only go on shapes, tf or type questions.");
      s.routes.forEach(function (r, j) {
        var m = n + "route " + (j + 1) + ": ", t = r.trigger || {};
        if (!r.label) errs.push(m + "needs a label.");
        if (t.type === "correct") { if (!(t.min >= 0 && t.min <= 100)) errs.push(m + "a correct trigger needs min (0-100)."); }
        else if (t.type === "wrong") {
          if (!(t.min >= 0 && t.min <= 100)) errs.push(m + "a wrong trigger needs min (0-100).");
          if (t.answer == null && t.misconception == null) errs.push(m + "a wrong trigger needs answer or misconception.");
          if (t.answer != null && mode !== "type" && !(t.answer >= 0 && t.answer <= (mode === "tf" ? 1 : 3))) errs.push(m + "answer must be an option number (0-3, or 0-1 for true/false).");
          if (t.answer != null && mode === "type" && !(s.wrong || []).some(function (w) { return wrongAnswers(w).some(function (a) { return norm(a) === norm(t.answer); }); }))
            errs.push(m + "'" + t.answer + "' isn't one of the wrong answers listed.");
          if (t.misconception != null && !((s.misconceptions || []).indexOf(t.misconception) >= 0 || (s.wrong || []).some(function (w) { return w.misconception === t.misconception; })))
            errs.push(m + "no option or wrong answer has the misconception '" + t.misconception + "'.");
        } else if (t.type === "split") { if (!(t.max >= 0 && t.max <= 100)) errs.push(m + "a split trigger needs max (0-100)."); }
        else errs.push(m + "trigger type must be correct, wrong or split.");
        if (r.check != null) {
          if (typeof r.check !== "object") errs.push(m + "check must be a question.");
          else { if (["shapes", "tf", "type"].indexOf(r.check.mode) < 0) errs.push(m + "check question mode must be shapes, tf or type."); checkScene(r.check, m + "check question: ", errs, true); }
        }
      });
    }
  }
  // Check a deck file before it is uploaded
  function checkDeck(d) {
    var errs = [];
    if (!d || typeof d !== "object") return ["The file isn't a deck."];
    if (!d.title || String(d.title).length > 120) errs.push("The deck needs a title (up to 120 characters).");
    if (!Array.isArray(d.scenes) || !d.scenes.length || d.scenes.length > 60) errs.push("The deck needs 1 to 60 scenes.");
    (d.scenes || []).forEach(function (s, i) { checkScene(s || {}, "Scene " + (i + 1) + ": ", errs, false); });
    if (d.prep != null && !/^[a-z0-9-]{3,40}$/.test(d.prep)) errs.push("prep must be a prep page id, e.g. a12-t2-l11.");
    if (d.catchup != null && (typeof d.catchup !== "string" || d.catchup.length > 600)) errs.push("catchup must be text (up to 600 characters).");
    return errs;
  }
  // The lesson template's rules. A deck that breaks them still loads, but the teacher is shown each warning first.
  function lintDeck(d) {
    var w = [], sc = d.scenes || [], qs = [], all = [];
    sc.forEach(function (s, i) { all.push([s, "Slide " + (i + 1)]); (s.routes || []).forEach(function (r, j) { if (r.check) all.push([r.check, "Slide " + (i + 1) + " route " + (j + 1) + " check"]); }); });
    all.forEach(function (x) {
      var s = x[0], n = x[1] + ": ";
      if (s.mode === "shapes" && s.options && s.correct != null) {
        var len = s.options.map(function (o) { return String(o).length; }), c = len[s.correct], others = len.filter(function (_, i) { return i !== s.correct; });
        if (c > Math.max.apply(null, others) * 1.25 && c - Math.max.apply(null, others) > 8) w.push(n + "the right answer is clearly the longest option. Make the wrong options as long.");
        qs.push(Number(s.correct));
      }
      if ((s.mode === "shapes" || s.mode === "tf" || s.mode === "type") && /\b(NOT|not|except|EXCEPT|isn't)\b/.test(s.prompt || "") && s.mode !== "tf")
        w.push(n + "the question is worded negatively (not / except). Ask it positively.");
      if (s.mode === "shapes" && s.misconceptions == null && x[1].indexOf("check") < 0) w.push(n + "no misconceptions for the wrong options.");
      if (/\?/.test(s.script || "")) w.push(n + "the script has a question mark. Keep scripts as statements.");
    });
    if (qs.length >= 3 && qs.every(function (q) { return q === qs[0]; })) w.push("Every multiple choice answer is on the same shape. Spread the right answers.");
    var hinge = sc.filter(function (s) { return s.section === "hinge" && s.mode && s.mode !== "display"; });
    if (sc.some(function (s) { return s.section; })) {
      if (hinge.length && hinge.filter(function (s) { return s.mode === "type"; }).length < 2) w.push("Fewer than two typed hinge questions. Make at least two recall, not recognition.");
      hinge.forEach(function (s) { if (!(s.routes || []).length) w.push("Hinge '" + s.title + "' has no routes."); });
      if (!sc.some(function (s) { return s.section === "exit"; })) w.push("No Exit Check section.");
      if (sc.some(function (s) { return s.section === "modelled"; }) && !sc.some(function (s) { return s.section === "modelled" && s.mode === "type"; })) w.push("The Modelled Exam Answer has no 'your turn' question.");
      if (sc.some(function (s) { return !s.info; })) w.push(sc.filter(function (s) { return !s.info; }).length + " slides have no background info.");
      var mins = sc.reduce(function (a, s) { return a + (Number(s.minutes) || 0); }, 0);
      if (!mins) w.push("No minutes on the slides, so the laptop can't pace the lesson.");
      else if (mins > 60) w.push("The slides add up to " + mins + " minutes. Cut to fit the lesson.");
      if (!d.prep) w.push("No prep page linked (\"prep\"), so the laptop can't show who did the prep.");
      if (d.prep && !d.catchup) w.push("No catch-up task (\"catchup\") for students who haven't done the prep.");
    }
    return w;
  }
  window.Board = { SHAPES: SHAPES, TF: TF, PENS: PENS, SECTIONS: SECTIONS, esc: esc, choices: choices, media: media, stage: stage, fit: fit,
    drawStrokes: drawStrokes, painter: painter, chart: chart, checkDeck: checkDeck, lintDeck: lintDeck, norm: norm, match: match, typedGroups: typedGroups,
    summary: summary, routes: routes, label: label, groupChart: groupChart, steps: steps };
})();
