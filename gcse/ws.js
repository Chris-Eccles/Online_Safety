/* GCSE worksheet engine for abity.co.uk (/gcse/ws/<lesson id>). Ported from the Env Sci worksheets (env.abity.co.uk/w/).
   Reads window.WS (the worksheet data) and builds the page. Stages follow the MGS Check / Challenge / Apply framework,
   with a Create task at the end. Quick questions (true/false/not sure, matching, multiple choice, numbers, binary) are
   checked in the page. Written and code answers get ONE check each from the ai-mark function (POST /gcse/mark): a mark,
   feedback and "To improve" points. Code questions use the CodeBox editor (real Python or C# in the browser) and the marker
   is told how many of the code checks passed. Copy and paste are off unless assistive tools are on (accessibility panel).
   Answers save in this browser only. Nothing is sent anywhere except the answer being marked, with no name. */
(function () {
  "use strict";
  // The worksheet opens only when the teacher has opened it for the student's group in admin (This week → Open worksheet).
  // Demo groups see everything; a teacher signed in to admin in this tab can always preview.
  function preview() {
    var n = document.createElement("p"); n.setAttribute("role", "note");
    n.style.cssText = "margin:0;padding:8px 16px;text-align:center;background:#FEF3C7;color:#1F2937;font-weight:700";
    n.textContent = "Teacher preview: you are signed in to admin, so locks are off. To test as a student, open your class link first.";
    document.body.prepend(n);
  }
  function gate() {
    var admin = false; try { admin = !sessionStorage.getItem("abity-as-student") && !!(sessionStorage.getItem("abity-admin") || localStorage.getItem("abity-staff")); } catch (e) {}
    if (admin) { preview(); return Promise.resolve(true); }
    var tok = window.Abity && Abity.token();
    if (!tok) return Promise.resolve("signin");
    return Abity.rpc("site_course", { p_token: tok }).then(function (r) {
      if (!r || !r.ok) return "signin";
      var op = (r.opened || []).filter(function (o) { return o.kind === "ws" && o.ref === window.WS.slug; })[0];
      if (op && op.at && !r.demo) window.WS_OPENED_AT = Date.parse(op.at);
      return r.demo || op ? true : "closed";
    }).catch(function () { return "offline"; });
  }
  var main = document.querySelector("main"); main.style.visibility = "hidden";
  gate().then(function (ok) {
    main.style.visibility = "";
    if (ok === true) return start();
    var msg = { signin: ["Sign in first", 'Sign in on the <a href="/">front page</a> with your group, then come back to this worksheet.'],
      closed: ["This worksheet isn't open yet", "Your teacher opens it at the start of the lesson. Come back then, or ask your teacher."],
      offline: ["Can't connect", "Check your internet connection, then refresh the page."] }[ok];
    main.innerHTML = '<div class="intro" style="text-align:center;padding:40px 22px"><h2 style="margin-bottom:8px">🔒 ' + msg[0] + '</h2><p>' + msg[1] + '</p><p><a href="/group">Back to my work</a></p></div>';
    var pg = document.querySelector(".prog"); if (pg) pg.style.display = "none";
    if (ok === "closed") setInterval(function () { if (!document.hidden) gate().then(function (x) { if (x === true) location.reload(); }); }, 15000);
  });
  function start() {
  var D = window.WS, KEY = "abity-gcse-ws-" + D.slug;
  var API = (window.GCSE_API || "https://gnxgefgjsgtqgclyvblh.supabase.co/functions/v1/ai-mark") + "/gcse/mark";
  var S; try { S = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { S = {}; }
  S.a = S.a || {}; S.r = S.r || {};
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); };
  var STAGES = { check: ["Check", "Retrieve what you learnt in the prep. Quick, low stakes."], challenge: ["Challenge", "Use the prep to reason and explain."],
    apply: ["Apply", "Use what you know in a new situation."], create: ["Create", "Make something new with what you have learnt."], essay: ["Essay", "Bring the whole course together in an extended answer."] };
  var TAGS = { link: "↺ Links back", calc: "🧮 Calculate", exam: "📝 Exam question", examiner: "🔍 Be the examiner", create: "✏️ Create", spot: "🕵️ Beat the teacher",
    fix: "🔧 Diagnose and fix", teach: "🧑‍🏫 Teach it", analogy: "💡 Make an analogy", dump: "🧠 Brain dump", choose: "⚖️ Choose the best", debate: "🗣️ Both sides",
    odd: "🧩 Odd one out", sort: "🗂️ Sort it", order: "🔢 Put in order", cloze: "🔤 Fill the gaps", multi: "☑️ Select all that apply", graph: "📈 Read the graph", essay: "🖋️ 25-mark essay", code: "💻 Code it", binary: "🔢 Convert" };
  var AI = { code: 1, written: 1, spot: 1, fix: 1, rank: 1, examiner: 1, create: 1, odd: 1, choose: 1, debate: 1, essay: 1 };
  // A written or code answer can be changed and checked again, up to CHECKS times; the server keeps the same count
  var CHECKS = 3;
  function locked(q, r) { return !!(r && r.final && !(q.type in AI && (r.tries || 0) < CHECKS)); }
  var OBJ = { rank: 1, examiner: 1, odd: 1, choose: 1, debate: 1, essay: 1 };   // answers kept as an object of fields

  // ---------- differentiation (Dec 2026): objectives, core and stretch, points, help ladders, ask the teacher ----------
  var DIFF = !!(D.objectives && D.objectives.length);
  S.help = S.help || {};
  function steps(q) { return S.help[q.id] || 0; }
  function mkText(q) {
    return q.marks + (q.marks === 1 ? " mark" : " marks");
  }
  // Each objective: 2 met, 1 met with support (the last help step was needed on one of its core questions), 0 not yet
  function objStatus() {
    return D.objectives.map(function (_, k) {
      var qs = all.filter(function (q) { return q.core === k + 1; }), got = 0, max = 0, full = false;
      for (var i = 0; i < qs.length; i++) { var r = S.r[qs[i].id]; if (!r || !r.final) return 0; got += r.marks; max += qs[i].marks;
        if (qs[i].help && steps(qs[i]) >= qs[i].help.length) full = true; }
      return got >= max / 2 ? (full ? 1 : 2) : 0;
    });
  }
  function extraBtns(q) {
    if (!DIFF) return "";
    return (q.help ? '<button type="button" class="btn ghost hbtn" data-help="' + q.id + '"' + (steps(q) >= q.help.length ? " hidden" : "") + '>' + helpLabel(q) + '</button>' : "");
  }
  function helpLabel(q) { var k = steps(q), L = q.help.length === 3 ? ["This is too hard", "I need a hint", "Show me the start"] : ["This is too hard", "Show me the start"]; return L[Math.min(k, L.length - 1)]; }
  var HELP_NAMES = ["Think about it", "Hint", "Start like this"];
  function helpHTML(q) {
    var k = steps(q); if (!k) return "";
    var names = q.help.length === 3 ? HELP_NAMES : [HELP_NAMES[0], HELP_NAMES[2]];
    return q.help.slice(0, k).map(function (h, i) { return '<div class="hstep"><b>' + names[i] + ':</b> ' + h + '</div>'; }).join("");
  }

  // ---------- build ----------
  var all = [], html = "", n = 0;
  if (DIFF) html += '<div class="objs"><b>By the end of this lesson you can:</b><ol>' + D.objectives.map(function (o, k) {
    return '<li id="ob-' + (k + 1) + '"><span class="ob-t">' + esc(o.replace(/^Students can /, "")) + '</span><span class="ob-s" id="obs-' + (k + 1) + '"></span></li>'; }).join("") + '</ol></div>';
  D.sections.forEach(function (sec) {
    var st = STAGES[sec.stage] || [sec.stage, ""];
    html += '<div class="stage st-' + sec.stage + '"><span class="badge">' + esc(st[0]) + '</span><h2>' + esc(sec.title || "") + '</h2><p>' + esc(sec.intro || st[1]) + '</p></div>';
    sec.qs.forEach(function (q) {
      n++; q.num = n; q.id = "q" + n; q.stage = sec.stage; q.marks = marksOf(q); all.push(q);
      if (!q.tag && TAGS[q.type] && q.type !== "written") q.tag = q.type;
      html += '<div class="q' + (DIFF && q.stretch ? " stretch" : "") + '" id="box-' + q.id + '"' + (q.tag ? ' data-t="' + q.tag + '"' : "") + '>' +
        (DIFF ? '<div class="dchips">' + (q.core ? '<span class="chip core">Core · Objective ' + q.core + '</span>' : '<span class="chip str">Stretch</span>') +
          (q.tag ? '<span class="qtag">' + esc(q.tagText || TAGS[q.tag]) + '</span>' : "") + '</div>'
          : (q.tag ? '<span class="qtag">' + esc(q.tagText || TAGS[q.tag]) + '</span>' : "")) +
        '<div class="qh"><span>' + n + '. ' + q.q + '</span><span class="mk" id="mk-' + q.id + '">' + mkText(q) + '</span></div>' +
        (q.stem ? '<div class="stem">' + q.stem + '</div>' : "") + (q.timer ? timerHTML(q) : "") + body(q) +
        (DIFF ? '<div class="helps" id="hl-' + q.id + '"></div>' + (q.type === "match" ? '<div class="row-btns">' + extraBtns(q) + '</div>' : "") : "") +
        '<div id="fb-' + q.id + '"></div></div>';
    });
  });
  if (D.exemplars) html = exemplarsHTML(D.exemplars) + html;
  $("ws").innerHTML = html;
  // Four pages, one per stage, with a "show all on one page" choice (progressive disclosure)
  var pager = (function () {
    var box = $("ws"), heads = box.querySelectorAll(":scope > .stage");
    if (heads.length < 2) return null;
    var pages = [], lead = [], now = 0, one = false;
    [].slice.call(box.children).forEach(function (el) {
      if (el.classList.contains("stage")) { var p = document.createElement("section"); p.className = "page"; box.appendChild(p); pages.push(p); if (pages.length === 1) lead.forEach(function (x) { p.appendChild(x); }); }
      if (el.classList.contains("page")) return;
      if (pages.length) pages[pages.length - 1].appendChild(el); else lead.push(el);
    });
    var names = [].map.call(heads, function (h) { return h.querySelector(".badge").textContent; });
    var qsOn = pages.map(function (p) { return all.filter(function (q) { return p.querySelector("#box-" + q.id); }); });
    var finished = function (i) { return qsOn[i].every(function (q) { return S.r[q.id] && S.r[q.id].final; }); };
    try { one = localStorage.getItem("abity-ws-onepage") === "1"; now = Math.min(+localStorage.getItem(KEY + "-page") || 0, pages.length - 1); } catch (e) {}
    var nav = document.createElement("nav"); nav.className = "pager"; nav.setAttribute("aria-label", "Worksheet pages");
    nav.innerHTML = '<ol>' + names.map(function (n, i) { return '<li><button type="button" data-page="' + i + '"><span aria-hidden="true">' + (i + 1) + '</span>' + esc(n) + '</button></li>'; }).join("") + '</ol><button type="button" class="onepage"></button>';
    box.before(nav);
    pages.forEach(function (p, i) {
      var foot = document.createElement("div"); foot.className = "page-foot";
      foot.innerHTML = (i ? '<button type="button" class="btn ghost" data-page="' + (i - 1) + '">← Back</button>' : '<span></span>') +
        (i < pages.length - 1 ? '<button type="button" class="btn" data-page="' + (i + 1) + '">Next: ' + esc(names[i + 1]) + ' →</button>' : '');
      p.appendChild(foot);
    });
    var todo = document.createElement("div"); todo.className = "todo"; box.after(todo);
    function ticks() {
      nav.querySelectorAll("li button").forEach(function (b, i) {
        var d = finished(i); b.classList.toggle("done", d); b.querySelector("span").textContent = d ? "✓" : i + 1;
        b.setAttribute("aria-label", names[i] + (d ? ", finished" : ""));
      });
      // on the last page, say what is still unanswered on the earlier ones
      var left = pages.slice(0, -1).map(function (p, i) { var n = qsOn[i].filter(function (q) { return !(S.r[q.id] && S.r[q.id].final); }).length;
        return n ? '<button type="button" class="btn ghost" data-page="' + i + '">' + esc(names[i]) + ': ' + n + ' to do</button>' : ""; }).join("");
      todo.innerHTML = !one && now === pages.length - 1 && left ? '<p><b>Still to finish before you can hand in</b></p>' + left : "";
    }
    function show(i, scroll) {
      now = i; try { localStorage.setItem(KEY + "-page", String(i)); localStorage.setItem("abity-ws-onepage", one ? "1" : "0"); } catch (e) {}
      pages.forEach(function (p, j) { p.hidden = !one && j !== i; });
      nav.querySelectorAll("li button").forEach(function (b, j) { if (!one && j === i) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current"); });
      box.parentNode.classList.toggle("paged", !one); box.parentNode.classList.toggle("notlast", !one && i < pages.length - 1);
      nav.querySelector(".onepage").textContent = one ? "Show one page at a time" : "Show all on one page";
      ticks(); window.dispatchEvent(new Event("resize"));
      if (scroll) nav.scrollIntoView({ behavior: "smooth", block: "start" });
    }
    document.addEventListener("click", function (e) {
      var b = e.target.closest("[data-page]"); if (b) { if (one) pages[+b.dataset.page].scrollIntoView({ behavior: "smooth" }); else show(+b.dataset.page, true); }
    });
    nav.querySelector(".onepage").onclick = function () { one = !one; show(now, false); };
    show(now, false);
    return { ticks: ticks, open: function (id) { var i = pages.indexOf($("box-" + id).closest(".page")); if (i >= 0 && !one) show(i, false); } };
  })();
  // Zeigarnik: coming back to a part-done sheet, one tap goes to the first unfinished question
  (function () {
    var next = all.filter(function (q) { return !(S.r[q.id] && S.r[q.id].final); })[0];
    if (!next || !all.some(function (q) { return S.r[q.id]; })) return;
    var b = document.createElement("button"); b.type = "button"; b.className = "btn carryon"; b.textContent = "Carry on at question " + next.num + " ↓";
    b.onclick = function () { if (pager) pager.open(next.id); $("box-" + next.id).scrollIntoView({ behavior: "smooth", block: "center" }); b.remove(); };
    $("ws").before(b);
  })();
  function exemplarsHTML(ex) {
    var KIND = { k: ["Knowledge and explanation", "hk"], e: ["Evaluation", "he"], l: ["Link to another topic", "hl"], w: ["Loses marks", "hw"] };
    var key = '<div class="exkey">' + Object.keys(KIND).map(function (k) { return '<span class="' + KIND[k][1] + '">' + KIND[k][0] + '</span>'; }).join("") + '</div>';
    return '<div class="exm"><h2>What 10, 15 and 25 marks look like</h2><p class="note">Three answers to the same title. The highlights show exactly where each answer earns or loses marks; ' +
      'the numbers match the examiner\'s notes underneath. Notice how the higher answers explain, evaluate and link topics instead of just describing.</p><p><b>Title:</b> ' + esc(ex.title) + '</p>' +
      ex.items.map(function (e) {
        var notes = e.notes || [], body = e.text.map(function (p) {
          var h = esc(p);
          notes.forEach(function (n, i) { var ph = esc(n[0]); h = h.replace(ph, '<mark class="' + KIND[n[1]][1] + '"><sup>' + (i + 1) + '</sup>' + ph + '</mark>'); });
          return '<p>' + h + '</p>'; }).join("");
        return '<details class="exd"><summary><span class="exmk">' + e.mark + '/25</span> ' + esc(e.level) + '</summary>' + key + '<div class="extext">' + body + '</div>' +
          '<div class="exnotes"><b>Where the marks come from</b><ol>' + notes.map(function (n) { return '<li class="' + KIND[n[1]][1] + '"><b>' + KIND[n[1]][0] + ':</b> ' + esc(n[2]) + '</li>'; }).join("") + '</ol></div>' +
          '<div class="exwhy"><b>Why it got ' + e.mark + ' overall:</b><ul>' + e.why.map(function (w) { return '<li>' + esc(w) + '</li>'; }).join("") + '</ul></div></details>';
      }).join("") + '</div>';
  }
  function marksOf(q) {
    if (q.type === "tfn") return q.statements.length;
    if (q.type === "match") return q.pairs.length;
    if (q.type === "sort") return q.items.length;
    if (q.type === "cloze") return (q.text.match(/\{\{/g) || []).length;
    if (q.type === "order") return q.items.length - 1;
    if (q.type === "multi") return q.correct.length;
    if (q.type === "odd") return q.marks || 2;
    return q.marks || 1;
  }
  function body(q) {
    var id = q.id, a = S.a[id];
    if (q.type === "mcq") return '<div class="opts" role="radiogroup">' + shuffle(q.options.map(function (_, i) { return i; }), q.id + "-mcq").map(function (i) {
      var o = q.options[i];   // shown in a mixed order (fixed per question) so the answer isn't always first; values keep the original index
      return '<label class="opt" data-i="' + i + '"><input type="radio" name="' + id + '" value="' + i + '"' + (a == i ? " checked" : "") + '>' + o + '</label>'; }).join("") + '</div>' + btn(q, "Check");
    if (q.type === "tfn") return '<div class="tfn">' + q.statements.map(function (s, i) {
      var v = (a || {})[i];
      return '<div class="row" data-i="' + i + '"><span>' + s[0] + '</span><span class="btns" role="group" aria-label="True, false or not sure">' +
        ["True", "False", "Not sure"].map(function (l, k) { return '<button type="button" data-v="' + k + '" aria-pressed="' + (v === k) + '">' + l + '</button>'; }).join("") + '</span></div>'; }).join("") + '</div>' + btn(q, "Check");
    if (q.type === "match") {
      var rights = q.pairs.map(function (p, i) { return { t: p[1], i: i }; });
      rights = shuffle(rights, q.id);
      return '<p class="note" style="margin:8px 0 0">Tap a term, then the description that matches it.</p><div class="match"><div class="col">' +
        q.pairs.map(function (p, i) { return '<button type="button" data-l="' + i + '">' + p[0] + '</button>'; }).join("") + '</div><div class="col">' +
        rights.map(function (r) { return '<button type="button" data-r="' + r.i + '">' + r.t + '</button>'; }).join("") + '</div></div>';
    }
    if (q.type === "quick") return '<input type="text" data-ans="' + id + '" autocomplete="off" spellcheck="false" inputmode="' + (q.numeric ? "decimal" : "text") + '" placeholder="' + esc(q.unit ? "Answer (" + q.unit + ")" : "Answer") + '" value="' + esc(a || "") + '">' + btn(q, "Check");
    if (q.type === "rank") {
      var order = a && a.order ? a.order : shuffle(q.items.map(function (_, i) { return i; }), q.id);
      if (!(a && a.order)) { S.a[id] = Object.assign(a || {}, { order: order }); }
      return '<ol class="rank" data-rank="' + id + '">' + order.map(function (i, k) { return rankLi(q, i, k); }).join("") + '</ol>' +
        '<textarea data-ans="' + id + '" placeholder="' + esc(q.prompt || "Explain your order") + '">' + esc((a && a.why) || "") + '</textarea>' + btn(q, "Mark my answer");
    }
    if (q.type === "examiner") return '<p style="margin:10px 0 0"><b>Exam question:</b> ' + q.original + ' <span class="mk">[' + q.origMarks + ']</span></p><p style="margin:8px 0 0"><b>The student\'s answer:</b></p><div class="cand">' + esc(q.candidate) + '</div><div class="ms"><b>Mark scheme:</b> ' + q.shown + '</div>' +
      '<label style="display:block;margin-top:12px;font-weight:700">Your mark for this answer: <select data-exm="' + id + '"><option value="">–</option>' +
      Array.from({ length: q.origMarks + 1 }, function (_, i) { return '<option' + (a && a.mark === String(i) ? " selected" : "") + '>' + i + '</option>'; }).join("") + '</select> / ' + q.origMarks + '</label>' +
      '<textarea data-ans="' + id + '" placeholder="Explain your mark, point by point, using the mark scheme">' + esc((a && a.why) || "") + '</textarea>' + btn(q, "Mark my answer");
    if (q.type === "sort") return '<div class="tfn sortq">' + q.items.map(function (s, i) {
      var v = (a || {})[i];
      return '<div class="row" data-i="' + i + '"><span>' + s[0] + '</span><span class="btns" role="group" aria-label="Choose a group">' +
        q.bins.map(function (l, k) { return '<button type="button" data-bin="' + k + '" aria-pressed="' + (v === k) + '">' + l + '</button>'; }).join("") + '</span></div>'; }).join("") + '</div>' + btn(q, "Check");
    if (q.type === "cloze") {
      var gaps = [], bank, gi = 0;
      q.text.replace(/\{\{(.*?)\}\}/g, function (_, w) { gaps.push(w); return ""; });
      bank = shuffle(gaps.concat(q.bank || []).filter(function (w, i, arr) { return arr.indexOf(w) === i; }), q.id);
      return '<p class="note" style="margin:8px 0 0">Choose the right word for each gap.</p><div class="cloze">' + q.text.replace(/\{\{(.*?)\}\}/g, function () {
        var k = gi++, v = (a || {})[k];
        return '<select data-gap="' + k + '" aria-label="Gap ' + (k + 1) + '"><option value="">…</option>' + bank.map(function (w) { return '<option' + (v === w ? " selected" : "") + '>' + esc(w) + '</option>'; }).join("") + '</select>';
      }) + '</div>' + btn(q, "Check");
    }
    if (q.type === "order") {
      var ord = a && a.order ? a.order : shuffle(q.items.map(function (_, i) { return i; }), q.id);
      if (ord.every(function (x, k) { return x === k; })) ord = ord.slice(1).concat(ord[0]);
      if (!(a && a.order)) S.a[id] = { order: ord };
      return '<p class="note" style="margin:8px 0 0">Use the arrows to put these in order' + (q.first ? ", " + esc(q.first) + " first" : "") + '.</p><ol class="rank">' + ord.map(function (i, k) { return rankLi(q, i, k); }).join("") + '</ol>' + btn(q, "Check");
    }
    if (q.type === "multi") return '<p class="note" style="margin:8px 0 0">More than one answer is right. A wrong tick cancels a right one.</p><div class="opts">' + q.options.map(function (o, i) {
      return '<label class="opt" data-i="' + i + '"><input type="checkbox" data-multi="' + id + '" value="' + i + '"' + ((a || []).indexOf(i) >= 0 ? " checked" : "") + '>' + o + '</label>'; }).join("") + '</div>' + btn(q, "Check");
    if (q.type === "odd" || q.type === "choose") {
      var opts = q.type === "odd" ? q.items.map(function (x) { return [x]; }) : q.options, pick = (a || {}).pick;
      return '<div class="opts' + (q.type === "odd" ? " oddg" : "") + '" role="radiogroup">' + opts.map(function (o, i) {
        return '<label class="opt" data-i="' + i + '"><input type="radio" name="' + id + '" value="' + i + '"' + (pick === i ? " checked" : "") + '><span>' + (o[1] ? "<b>" + o[0] + "</b><br><small>" + o[1] + "</small>" : o[0]) + '</span></label>'; }).join("") + '</div>' +
        ta(q, "why", q.prompt || (q.type === "odd" ? "Explain why it is the odd one out" : "Justify your choice, and say why you rejected the others")) + btn(q, "Mark my answer");
    }
    if (q.type === "debate") return '<div class="two"><div><b>' + esc(q.sideA || "For") + '</b>' + ta(q, "a", "Arguments and evidence") + '</div><div><b>' + esc(q.sideB || "Against") + '</b>' + ta(q, "b", "Arguments and evidence") + '</div></div>' +
      '<b style="display:block;margin-top:10px">Your judgement</b>' + ta(q, "j", "Weigh up both sides and reach a conclusion") + btn(q, "Mark my answer");
    if (q.type === "essay") {
      var ch = (a || {}).pick, hist = (a || {}).history || [];
      return (hist.length ? '<div class="hist"><b>Your marked essays</b>' + hist.map(function (h) {
          return '<details><summary>' + esc(h.title) + ' · <b>' + h.marks + '/25</b>' + (h.first != null && h.first !== h.marks ? ' (first try ' + h.first + ')' : '') + '</summary>' +
            '<p class="note">' + esc(h.feedback || "") + '</p>' + (h.improve && h.improve.length ? '<ul>' + h.improve.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join("") + '</ul>' : "") +
            '<div class="cand" style="font-style:normal">' + esc(h.text) + '</div></details>'; }).join("") + '</div>' : "") +
        '<p style="margin:10px 0 0;font-weight:700">Choose one essay title:</p><div class="opts" role="radiogroup">' + q.options.map(function (o, i) {
        return '<label class="opt" data-i="' + i + '"><input type="radio" name="' + id + '" value="' + i + '"' + (ch === i ? " checked" : "") + '><span><b>' + String.fromCharCode(65 + i) + '.</b> ' + o.title + '</span></label>'; }).join("") + '</div>' +
        '<details class="plan"><summary>Planning space (not marked)</summary>' + ta(q, "plan", "Plan your paragraphs: key processes, examples, evaluation, conclusion", 150) + '</details>' +
        '<div class="modes" role="group" aria-label="How to write"><button type="button" data-mode="frame" aria-pressed="' + (essayMode(q) === "frame") + '">🧱 Use the writing frame</button>' +
        '<button type="button" data-mode="free" aria-pressed="' + (essayMode(q) === "free") + '">✍️ Write freely</button></div>' +
        '<div class="frame"' + (essayMode(q) === "frame" ? "" : " hidden") + '>' + q.frame.map(function (f) {
          return '<div class="fpart"><div class="fhead"><b>' + esc(f.head) + '</b><span class="note">' + esc(f.words) + '</span></div>' +
            '<ul class="fdo">' + f.do.map(function (d) { return '<li>' + esc(d) + '</li>'; }).join("") + '</ul>' +
            '<p class="fhint" data-hint="' + f.key + '">' + hintFor(q, f.key) + '</p>' + ta(q, "f_" + f.key, f.head, f.key.charAt(0) === "p" ? 170 : 110) + '</div>'; }).join("") + '</div>' +
        '<div class="freew"' + (essayMode(q) === "free" ? "" : " hidden") + '><b style="display:block;margin-top:12px">Your essay</b>' + ta(q, "text", "Write your essay here", 520) + '</div>' + btn(q, "Mark my essay");
    }
    if (q.type === "code") return '<label class="sr" for="code-' + id + '">Your code</label><textarea id="code-' + id + '" name="' + id + '" data-code="' + id + '" data-ans="' + id + '" data-tests="' + esc(JSON.stringify((q.tests || []).map(function (t, i) { return Array.isArray(t) ? { name: "Check " + (i + 1), input: t[0], expect: t[1], contains: true, ignoreCase: true } : Object.assign({ name: "Check " + (i + 1), contains: true, ignoreCase: true }, t); }))) + '">' + esc(a != null ? a : (q.starter || "")) + '</textarea>' +
      '<p class="note" style="margin:8px 0 0">Press Run to try your program, and Check my code to test it. Then mark it: the marker reads your code and sees how many checks passed.</p>' + btn(q, "Mark my code");
    if (q.type === "spot" || q.type === "fix") return '<div class="spotp">' + q.text + '</div><textarea data-ans="' + id + '" placeholder="List each mistake and write the correct version">' + esc(a || "") + '</textarea>' + btn(q, "Mark my answer");
    if (q.type === "create") return (q.criteria ? '<p style="margin:10px 0 0;font-weight:700">Your work should:</p><ul class="crit">' + q.criteria.map(function (c) { return '<li>' + c + '</li>'; }).join("") + '</ul>' : "") +
      '<textarea data-ans="' + id + '" style="min-height:' + (q.rows || 8) * 26 + 'px" placeholder="' + esc(q.placeholder || "") + '">' + esc(a || "") + '</textarea>' + btn(q, "Mark my answer");
    return '<textarea data-ans="' + id + '" style="min-height:' + Math.max(100, q.marks * 34) + 'px" placeholder="' + esc(q.placeholder || "") + '">' + esc(a || "") + '</textarea>' + btn(q, "Mark my answer");
  }
  function essayMode(q) { return (S.a[q.id] || {}).mode || "frame"; }
  function hintFor(q, key) {
    var p = (S.a[q.id] || {}).pick; if (p == null) return "<i>Choose a title above to see ideas and a model opening for this part.</i>";
    var o = q.options[p];
    return "<b>Ideas for this title:</b> " + esc(o.hints[key]) + (o.examples && o.examples[key] ?
      '<span class="fex"><b>Example of a strong ' + (key === "intro" ? "introduction" : key === "concl" ? "conclusion" : "start to this part") + ':</b> <i>' + esc(o.examples[key]) + '</i>' +
      '<small>Use it as a model of the style and level of detail. Write your own version in your own words, with your own examples: that is the practice that helps in the exam.</small></span>' : "");
  }
  function essayText(q) {   // the frame's parts joined into one essay, or the free-written text
    var a = S.a[q.id] || {};
    if (essayMode(q) === "free") return String(a.text || "");
    return q.frame.map(function (f) { return String(a["f_" + f.key] || "").trim(); }).filter(Boolean).join("\n\n");
  }
  function ta(q, f, ph, h) { var v = (S.a[q.id] || {})[f] || ""; return '<textarea data-ans="' + q.id + '" data-f="' + f + '" placeholder="' + esc(ph) + '"' + (h ? ' style="min-height:' + h + 'px"' : "") + '>' + esc(v) + '</textarea>'; }
  function timerHTML(q) { return '<div class="timer"><button type="button" class="btn ghost" data-timer="' + q.id + '">⏱ Start the ' + Math.round(q.timer / 60) + '-minute timer</button><span class="tleft" id="tl-' + q.id + '"></span></div>'; }
  function rankLi(q, i, k) { return '<li data-i="' + i + '"><b>' + (k + 1) + '</b><span>' + q.items[i] + '</span><button type="button" data-up aria-label="Move up">↑</button><button type="button" data-down aria-label="Move down">↓</button></li>'; }
  function btn(q, label) { return '<div class="row-btns"><button class="btn" type="button" data-go="' + q.id + '">' + label + '</button>' + extraBtns(q) + (q.words || q.type === "essay" ? '<span class="wc" id="wc-' + q.id + '"></span>' : "") + '<span class="note" id="nt-' + q.id + '"></span></div>'; }
  function shuffle(arr, seed) {   // the same order every visit, so the page doesn't reshuffle on reload
    var a = arr.slice(), h = 0; for (var c = 0; c < seed.length + D.slug.length; c++) h = (h * 31 + (seed + D.slug).charCodeAt(c)) >>> 0;
    for (var i = a.length - 1; i > 0; i--) { h = (h * 1103515245 + 12345) >>> 0; var j = h % (i + 1), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  // ---------- answers ----------
  document.addEventListener("input", function (e) {
    var id = e.target.dataset.ans; if (!id) return;
    var q = byId(id), f = e.target.dataset.f || "why";
    if (q.type in OBJ) { S.a[id] = S.a[id] || {}; S.a[id][f] = e.target.value; } else S.a[id] = e.target.value;
    wordCount(q); save(); progress();
  });
  document.addEventListener("change", function (e) {
    if (e.target.type === "radio") { var rq = byId(e.target.name);
      if (rq && rq.type in OBJ) { S.a[rq.id] = S.a[rq.id] || {}; S.a[rq.id].pick = Number(e.target.value);
        if (rq.type === "essay") document.querySelectorAll("#box-" + rq.id + " [data-hint]").forEach(function (x) { x.innerHTML = hintFor(rq, x.dataset.hint); }); }
      else S.a[e.target.name] = Number(e.target.value); save(); progress(); }
    var mu = e.target.dataset.multi; if (mu) { S.a[mu] = [].map.call(document.querySelectorAll('[data-multi="' + mu + '"]:checked'), function (x) { return Number(x.value); }); save(); }
    if (e.target.dataset.gap !== undefined) { var gq = e.target.closest(".q").id.slice(4); S.a[gq] = S.a[gq] || {}; S.a[gq][e.target.dataset.gap] = e.target.value; save(); }
    var ex = e.target.dataset.exm; if (ex) { S.a[ex] = S.a[ex] || {}; S.a[ex].mark = e.target.value; save(); progress(); }
  });
  document.addEventListener("click", function (e) {
    var t = e.target.closest("button"); if (!t) return;
    var box = t.closest(".q"); if (!box) return;
    var id = box.id.slice(4), q = byId(id);
    if (t.dataset.help) { helpStep(q); return; }
    if (t.closest(".tfn") && t.dataset.v !== undefined) {
      if (S.r[id]) return;
      var row = t.closest(".row"), i = Number(row.dataset.i);
      S.a[id] = S.a[id] || {}; S.a[id][i] = Number(t.dataset.v); save(); progress();
      row.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b === t)); });
      return;
    }
    if (t.closest(".match")) { matchClick(q, t); return; }
    if (t.dataset.bin !== undefined) {
      if (S.r[id]) return;
      var srow = t.closest(".row"); S.a[id] = S.a[id] || {}; S.a[id][Number(srow.dataset.i)] = Number(t.dataset.bin); save();
      srow.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b === t)); });
      return;
    }
    if (t.dataset.timer) { startTimer(q, t); return; }
    if (t.dataset.mode) {
      if (locked(q, S.r[id])) return;
      var ma = S.a[id] = S.a[id] || {}, was = essayMode(q), to = t.dataset.mode;
      if (was === to) return;
      if (to === "free" && !String(ma.text || "").trim()) ma.text = essayText(q);   // carry the frame's writing across
      ma.mode = to; save();
      $("box-" + id).querySelector('textarea[data-f="text"]').value = ma.text || "";
      t.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === t)); });
      $("box-" + id).querySelector(".frame").hidden = to !== "frame"; $("box-" + id).querySelector(".freew").hidden = to !== "free";
      wordCount(q); return;
    }
    if (t.dataset.another !== undefined) {   // file this essay with its mark and start a fresh one
      var ea = S.a[id] || {}, er = S.r[id] || {};
      ea.history = (ea.history || []).concat([{ title: q.options[ea.pick].title, marks: er.marks, first: er.first, feedback: er.feedback, improve: er.improve, text: ea.text }]);
      ea.history[ea.history.length - 1].text = essayText(q);
      S.a[id] = { history: ea.history, mode: ea.mode }; delete S.r[id]; save(); location.reload(); return;
    }
    if (t.dataset.up !== undefined || t.dataset.down !== undefined) {
      if (locked(q, S.r[id])) return;
      var li = t.closest("li"), ol = li.parentNode;
      if (t.dataset.up !== undefined && li.previousElementSibling) ol.insertBefore(li, li.previousElementSibling);
      if (t.dataset.down !== undefined && li.nextElementSibling) ol.insertBefore(li.nextElementSibling, li);
      [].forEach.call(ol.children, function (x, k) { x.querySelector("b").textContent = k + 1; });
      S.a[id] = S.a[id] || {}; S.a[id].order = [].map.call(ol.children, function (x) { return Number(x.dataset.i); }); save();
      return;
    }
    if (t.dataset.go) check(q, t);
  });
  // dragging an item (fx.js) saves the new order, the same as the arrows
  document.addEventListener("abity:reorder", function (e) {
    var ol = e.target, box = ol.closest('[id^="box-"]'); if (!box) return;
    var id = box.id.slice(4), q = byId(id); if (!q || locked(q, S.r[id])) return;
    [].forEach.call(ol.children, function (x, k) { x.querySelector("b").textContent = k + 1; });
    S.a[id] = S.a[id] || {}; S.a[id].order = [].map.call(ol.children, function (x) { return Number(x.dataset.i); }); save();
  });
  function byId(id) { for (var i = 0; i < all.length; i++) if (all[i].id === id) return all[i]; }

  // Matching: tap a term then a description; a right pair locks in, a wrong one costs a mark
  var sel = {};
  function matchClick(q, b) {
    var id = q.id, st = S.r[id] || { done: [], wrong: 0 };
    if (b.classList.contains("done")) return;
    if (b.dataset.l !== undefined) { document.querySelectorAll("#box-" + id + " [data-l]").forEach(function (x) { x.classList.toggle("sel", x === b); }); sel[id] = Number(b.dataset.l); return; }
    if (sel[id] === undefined) { setNote(id, "Tap a term on the left first."); return; }
    var L = document.querySelector("#box-" + id + ' [data-l="' + sel[id] + '"]');
    if (Number(b.dataset.r) === sel[id]) { L.classList.remove("sel"); L.classList.add("done"); b.classList.add("done"); st.done.push(sel[id]); delete sel[id]; setNote(id, ""); }
    else { st.wrong++; b.classList.add("no"); setTimeout(function () { b.classList.remove("no"); }, 350); setNote(id, "Not that one."); }
    S.r[id] = st;
    if (st.done.length === q.pairs.length) { st.marks = Math.max(0, q.pairs.length - st.wrong); st.final = true; showFb(q); }
    save(); progress();
  }
  function setNote(id, t) { var x = $("nt-" + id); if (x) x.textContent = t; else { var b = $("fb-" + id); if (b) b.innerHTML = t ? '<p class="note">' + esc(t) + '</p>' : ""; } }

  // ---------- checking and marking ----------
  function numOk(given, q) {
    var g = parseFloat(String(given).replace(/,/g, "").replace(/[^\d.\-eE]/g, ""));
    return (q.accept || []).some(function (a) {
      if (typeof a === "number") return isFinite(g) && Math.abs(g - a) <= (q.tol != null ? q.tol : Math.abs(a) * 0.01 + 1e-9);
      return String(given).replace(/\s+/g, "").toLowerCase() === String(a).replace(/\s+/g, "").toLowerCase();
    });
  }
  function check(q, b) {
    var id = q.id, a = S.a[id];
    if (q.type === "mcq") {
      if (a == null) return setNote(id, "Choose an answer first.");
      S.r[id] = { marks: a === q.answer ? 1 : 0, final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "tfn") {
      var done = q.statements.filter(function (_, i) { return a && a[i] != null; }).length;
      if (done < q.statements.length) return setNote(id, "Answer every statement (Not sure is fine).");
      var m = q.statements.filter(function (s, i) { return (s[1] ? 0 : 1) === a[i]; }).length;
      S.r[id] = { marks: m, final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "sort") {
      if (q.items.some(function (_, i) { return !a || a[i] == null; })) return setNote(id, "Put every item in a group first.");
      S.r[id] = { marks: q.items.filter(function (s, i) { return s[1] === a[i]; }).length, final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "cloze") {
      var ans = clozeAns(q);
      if (ans.some(function (_, i) { return !a || !a[i]; })) return setNote(id, "Fill every gap first.");
      S.r[id] = { marks: ans.filter(function (w, i) { return a[i] === w; }).length, final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "order") {
      var o = (a && a.order) || [], pm = 0; for (var k = 0; k + 1 < o.length; k++) if (o[k + 1] === o[k] + 1) pm++;
      S.r[id] = { marks: pm, final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "multi") {
      if (!a || !a.length) return setNote(id, "Tick at least one answer.");
      var good = a.filter(function (i) { return q.correct.indexOf(i) >= 0; }).length, bad = a.length - good;
      S.r[id] = { marks: Math.max(0, good - bad), final: true }; save(); showFb(q); progress(); return;
    }
    if (q.type === "quick") {
      if (!String(a || "").trim()) return setNote(id, "Type an answer first.");
      S.r[id] = { marks: numOk(a, q) ? q.marks : 0, final: true }; save(); showFb(q); progress(); return;
    }
    aiMark(q, b);
  }
  function clozeAns(q) { var g = []; q.text.replace(/\{\{(.*?)\}\}/g, function (_, w) { g.push(w); return ""; }); return g; }
  function answerText(q) {
    var a = S.a[q.id];
    if (q.type === "odd") return "Odd one out chosen: " + (a && a.pick != null ? strip(q.items[a.pick]) : "none") + "\nReason: " + ((a && a.why) || "");
    if (q.type === "choose") return "Option chosen: " + (a && a.pick != null ? strip(q.options[a.pick][0]) : "none") + "\nJustification: " + ((a && a.why) || "");
    if (q.type === "debate") return (q.sideA || "For") + ": " + ((a && a.a) || "") + "\n" + (q.sideB || "Against") + ": " + ((a && a.b) || "") + "\nJudgement: " + ((a && a.j) || "");
    if (q.type === "essay") return essayText(q);
    if (q.type === "rank") { var o = (a && a.order) || []; return "Order chosen: " + o.map(function (i, k) { return (k + 1) + ") " + strip(q.items[i]); }).join("; ") + "\nReasons: " + ((a && a.why) || ""); }
    if (q.type === "examiner") return "Mark given: " + ((a && a.mark) || "none") + "/" + q.origMarks + "\nReason: " + ((a && a.why) || "");
    return String(a || "");
  }
  function strip(h) { return String(h).replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(); }
  function aiMark(q, b) {
    var id = q.id, r = S.r[id] || { tries: 0 }, text = answerText(q);
    var words = (q.type === "examiner" || q.type === "rank" || q.type === "odd" || q.type === "choose" ? ((S.a[id] || {}).why || "") : text).trim().split(/\s+/).filter(Boolean).length;
    if (q.type === "examiner" && !(S.a[id] || {}).mark) return setNote(id, "Choose your mark for the answer first.");
    if ((q.type === "odd" || q.type === "choose" || q.type === "essay") && (S.a[id] || {}).pick == null) return setNote(id, q.type === "essay" ? "Choose an essay title first." : "Choose an option first.");
    if (q.type === "essay" && words < 120) return setNote(id, "Write your full essay first. Most 25-mark answers are 700 to 1,000 words.");
    if (words < 4) return setNote(id, "Write a full answer first.");
    if (r.tries >= CHECKS) return;
    var sent = JSON.stringify(q.type === "essay" ? { text: text, pick: (S.a[id] || {}).pick } : S.a[id]);
    if (r.tries && r.sent === sent) return setNote(id, "Change your answer before checking it again.");
    // Only the answer is sent: the question, marks and mark scheme are looked up on the server
    var raw = q.type === "essay" ? { text: text, pick: (S.a[id] || {}).pick } : S.a[id];
    var me = (window.Abity && Abity.me()) || {};
    b.disabled = true; var old = b.textContent; b.textContent = "Marking…"; var stop = waiting(id, q.type === "essay");
    fetch(API, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ page: D.slug, id: id, token: me.token || "", answer: raw, checks: q.type === "code" && window.CodeBox ? (CodeBox.status(id) || "") : "" }) })
      .then(function (res) { return res.json().then(function (j) { if (!res.ok || !j.results) throw new Error(j.error || "Marking failed"); return j.results[0]; }); })
      .then(function (x) {
        stop();
        var m = Math.max(0, Math.min(q.marks, Number(x.marks) || 0));   // the server's total, including the choice or examiner's-mark point
        r.tries = x.tries || (r.tries || 0) + 1; if (r.first == null) r.first = m; r.marks = m; r.feedback = x.feedback; r.improve = x.improve || [];
        r.sent = sent; r.final = true; S.r[id] = r; save(); showFb(q); progress();
      })
      .catch(function (err) { stop(); setNote(id, err && err.message && !/fetch/i.test(err.message) ? err.message : "The marker couldn't be reached. Check your connection and try again."); b.textContent = old; b.disabled = false; });
  }

  // While the AI examiner works (10 to 30 seconds, longer for an essay), show that something is happening
  function waiting(id, long) {
    var el = $("nt-" + id), s = 0, msgs = ["Sending your answer to the AI examiner", "Reading your answer", "Checking it against the mark scheme", "Writing your feedback", "Nearly there"];
    if (!el) return function () {};
    el.innerHTML = '<span class="mk-wait" role="status"><i></i><span></span></span>'; var sp = el.querySelector(".mk-wait span");
    function tick() { sp.textContent = msgs[Math.min(msgs.length - 1, Math.floor(s / (long ? 12 : 6)))] + "… " + s + "s. " + (long ? "An essay can take up to a minute." : "This usually takes 10 to 30 seconds."); s++; }
    tick(); var t = setInterval(tick, 1000);
    return function () { clearInterval(t); el.textContent = ""; };
  }
  function wordCount(q) {
    var el = $("wc-" + q.id); if (!el) return;
    var t = q.type === "essay" ? essayText(q) : String(S.a[q.id] || ""), n = t.trim() ? t.trim().split(/\s+/).length : 0;
    el.textContent = n + " words" + (q.words ? " (aim for " + q.words + ")" : q.type === "essay" ? " (aim for 700 to 1,000)" : "");
  }
  // Timer: start, pause and resume (time left is kept while paused)
  var timers = {};
  function startTimer(q, b) {
    var T = timers[q.id] = timers[q.id] || { left: q.timer, run: null }, el = $("tl-" + q.id);
    function show() { el.textContent = T.left ? Math.floor(T.left / 60) + ":" + String(T.left % 60).padStart(2, "0") + " left" + (T.run ? "" : " (paused)") : "Time's up. Finish your sentence, then mark it."; el.classList.toggle("low", T.left <= 30); }
    if (T.run) { clearInterval(T.run); T.run = null; b.textContent = "▶ Resume"; show(); return; }   // pause
    if (!T.left) return;
    var end = Date.now() + T.left * 1000;
    T.run = setInterval(function () {
      T.left = Math.max(0, Math.round((end - Date.now()) / 1000)); show();
      if (!T.left) { clearInterval(T.run); T.run = null; b.textContent = "⏱ Timer finished"; b.disabled = true; }
    }, 250);
    b.textContent = "⏸ Pause"; show();
  }

  // ---------- feedback ----------
  function showFb(q) {
    var id = q.id, r = S.r[id], el = $("fb-" + id); if (!r || !el) return;
    var cls = r.marks >= q.marks ? "" : r.marks > 0 ? "part" : "no", h = '<div class="fb ' + cls + '"><span class="score">' + r.marks + ' / ' + q.marks + '</span> ';
    if (q.type === "mcq") {
      h += r.marks ? "Correct. " : "Not quite. The answer is <b>" + strip(q.options[q.answer]) + "</b>. ";
      h += q.why || "";
      document.querySelectorAll("#box-" + id + " .opt").forEach(function (o) { var i = Number(o.dataset.i); o.classList.toggle("right", i === q.answer); o.classList.toggle("wrong", i === S.a[id] && i !== q.answer); o.querySelector("input").disabled = true; });
    } else if (q.type === "tfn") {
      h += "Check the explanations under each statement.";
      document.querySelectorAll("#box-" + id + " .row").forEach(function (row) {
        var i = Number(row.dataset.i), s = q.statements[i], ok = (s[1] ? 0 : 1) === S.a[id][i];
        row.classList.add(ok ? "right" : "wrong");
        if (!row.querySelector(".why")) row.insertAdjacentHTML("beforeend", '<span class="why"><b>' + (s[1] ? "True" : "False") + ".</b> " + s[2] + '</span>');
        row.querySelectorAll("button").forEach(function (b) { b.disabled = true; });
      });
    } else if (q.type === "quick") {
      h += (r.marks ? "Correct. " : "Not quite. ") + (q.why || "");
    } else if (q.type === "sort") {
      h += "Each wrong item shows the group it belongs in.";
      document.querySelectorAll("#box-" + id + " .row").forEach(function (row) {
        var i = Number(row.dataset.i), it = q.items[i], ok = it[1] === S.a[id][i];
        row.classList.add(ok ? "right" : "wrong");
        if (!row.querySelector(".why")) row.insertAdjacentHTML("beforeend", '<span class="why"><b>' + esc(q.bins[it[1]]) + ".</b> " + (it[2] || "") + '</span>');
        row.querySelectorAll("button").forEach(function (b) { b.disabled = true; });
      });
    } else if (q.type === "cloze") {
      var ca = clozeAns(q);
      h += r.marks === q.marks ? "Every gap is right." : "The right words are shown in green under each wrong gap.";
      document.querySelectorAll("#box-" + id + " select").forEach(function (x, i) {
        x.disabled = true; x.classList.add(x.value === ca[i] ? "right" : "wrong");
        if (x.value !== ca[i] && !(x.nextElementSibling && x.nextElementSibling.classList.contains("fix"))) x.insertAdjacentHTML("afterend", '<span class="fix">' + esc(ca[i]) + '</span>');
      });
      if (q.why) h += " " + q.why;
    } else if (q.type === "order") {
      h += r.marks === q.marks ? "All in the right order. " : "The right order is: " + q.items.map(function (x, k) { return (k + 1) + ") " + strip(x); }).join("; ") + ". ";
      h += q.why || "";
      document.querySelectorAll("#box-" + id + " .rank button").forEach(function (x) { x.disabled = true; });
    } else if (q.type === "multi") {
      h += (r.marks === q.marks ? "All correct. " : "The right answers are highlighted. ") + (q.why || "");
      document.querySelectorAll("#box-" + id + " .opt").forEach(function (o) { var i = Number(o.dataset.i), c = q.correct.indexOf(i) >= 0, t = (S.a[id] || []).indexOf(i) >= 0;
        o.classList.toggle("right", c); o.classList.toggle("wrong", t && !c); o.querySelector("input").disabled = true; });
    } else if (q.type === "match") {
      h += r.marks === q.marks ? "All matched first time." : "All matched, with " + (q.marks - r.marks) + " wrong " + (q.marks - r.marks === 1 ? "try" : "tries") + ".";
    } else {
      h += esc(r.feedback || "");
      if (r.improve && r.improve.length) h += '<p style="margin:8px 0 2px"><b>To improve:</b></p><ul>' + r.improve.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
      if (q.type === "examiner") h += '<p style="margin:8px 0 0"><b>The examiner gave ' + q.exMark + '/' + q.origMarks + '.</b> ' + esc(q.comment) + '</p>';
      if (q.type === "odd") h += '<p style="margin:8px 0 0"><b>The odd one out is ' + strip(q.items[q.answer]) + '.</b> ' + esc(q.why || "") + '</p>';
      h += '<div class="tries">' + (r.marks >= q.marks ? "Full marks." : "Use the points above to improve your answer before you hand the worksheet in.") + "</div>";
      if (q.type === "essay") h += '<div class="row-btns"><button type="button" class="btn ghost" data-another>🖋️ Write another essay</button><span class="note">' +
        (r.final ? "Try a different title." : "Or keep this mark and try a different title.") + '</span></div>';
    }
    el.innerHTML = h + "</div>";
    if (r.final && !locked(q, r)) {   // marked, with checks left: the answer stays open to improve
      var left = CHECKS - (r.tries || 0), gb = document.querySelector('[data-go="' + id + '"]');
      if (gb) { gb.disabled = false; gb.textContent = "Check again (" + left + " left)"; }
    }
    if (locked(q, r)) {
      var b = document.querySelector('[data-go="' + id + '"]'); if (b) { b.disabled = true; b.textContent = q.type in AI ? "Marked" : "Checked"; }
      if (!(q.type in AI)) document.querySelectorAll("#box-" + id + " input[type=text], #box-" + id + " textarea").forEach(function (x) { x.readOnly = true; });
      document.querySelectorAll("#box-" + id + " select, #box-" + id + " .rank button, #box-" + id + " input[type=radio], #box-" + id + " input[type=checkbox]").forEach(function (x) { x.disabled = true; });
    }
  }
  all.forEach(function (q) {
    wordCount(q);
    if (S.r[q.id]) showFb(q);
    if (q.type === "match" && S.r[q.id]) S.r[q.id].done.forEach(function (i) {
      document.querySelectorAll("#box-" + q.id + ' [data-l="' + i + '"], #box-' + q.id + ' [data-r="' + i + '"]').forEach(function (x) { x.classList.add("done"); }); });
  });

  // ---------- help ladders, ask the teacher and the teacher's live window (no points: help steps are recorded only) ----------
  if (DIFF) {
    all.forEach(function (q) { if (steps(q)) $("hl-" + q.id).innerHTML = helpHTML(q); });
  }
  function helpStep(q) {
    if (!q.help || steps(q) >= q.help.length || locked(q, S.r[q.id])) return;
    S.help[q.id] = steps(q) + 1; save();
    $("hl-" + q.id).innerHTML = helpHTML(q); $("mk-" + q.id).textContent = mkText(q);
    var hb = document.querySelector('[data-help="' + q.id + '"]'); if (hb) { hb.textContent = helpLabel(q); hb.hidden = steps(q) >= q.help.length; }
    cur = q.num; progress();
  }
  // Live notes for the teacher's window: no answers, only where the student is and how they are getting on
  var me0 = (window.Abity && Abity.me()) || {}, LIVE = DIFF && !!(me0.token && me0.name), dirty = false, lastSent = 0, cur = 0, ASKS = [], liveT = null;
  document.addEventListener("input", function (e) { var b = e.target.closest && e.target.closest(".q"); if (b) cur = byId(b.id.slice(4)).num; dirty = true; }, true);
  document.addEventListener("click", function (e) { var b = e.target.closest && e.target.closest(".q"); if (b) cur = byId(b.id.slice(4)).num; dirty = true; }, true);
  function liveState() {
    var first = all.filter(function (q) { return !(S.r[q.id] && S.r[q.id].final); })[0], help = {};
    all.forEach(function (q) { if (steps(q)) help[q.num] = [steps(q), q.help.length]; });
    return { q: cur || (first ? first.num : all.length), n: all.length, done: all.filter(function (q) { return S.r[q.id] && S.r[q.id].final; }).length,
      help: help, obj: objStatus(), handed: !!(S.h && S.h.stage === "done") };
  }
  function live(active, ask) {
    if (!LIVE) return;
    if (active) dirty = true;
    if (!ask && Date.now() - lastSent < 4000) return;   // at most one note every few seconds
    lastSent = Date.now(); var was = dirty; dirty = false;
    Abity.rpc("site_ws_live", { p_token: me0.token, p_page: D.slug, p_name: me0.name, p_state: liveState(), p_active: was || !!ask, p_ask: ask || null })
      .then(function (r) { if (r && r.ok) { ASKS = r.asks || []; showAsks(); } else if (r && r.reason === "signin") LIVE = false; })
      .catch(function () { dirty = dirty || was; });
  }
  if (LIVE) {
    liveT = setInterval(function () {
      var waiting = ASKS.some(function (a) { return a.status === "waiting"; });
      if (dirty || Date.now() - lastSent > (waiting ? 8000 : 45000)) { if (!document.hidden || dirty) live(false); }
    }, 5000);
    setTimeout(function () { live(true); }, 500);
  }
  function askSend(b) {
    var ta = $("ask-t"), note = $("ask-n"), t = ta.value.trim();
    if (!LIVE) return (note.textContent = "Open this worksheet from your class link to ask your teacher.");
    if (t.length < 3) return (note.textContent = "Type your question first.");
    b.disabled = true; lastSent = 0; note.textContent = "";
    Abity.rpc("site_ws_live", { p_token: me0.token, p_page: D.slug, p_name: me0.name, p_state: liveState(), p_active: true, p_ask: { q: Number($("ask-q").value) || 1, text: t } })
      .then(function (r) { b.disabled = false; if (!r || !r.ok) throw new Error(); lastSent = Date.now(); ASKS = r.asks || []; ta.value = ""; note.textContent = "Sent. Only your teacher can see this."; showAsks(); })
      .catch(function () { b.disabled = false; note.textContent = "That didn't send. Check your connection and try again."; });
  }
  function showAsks() {
    var el = $("ask-list"), btn = $("ask-btn"); if (!btn) return;
    btn.classList.toggle("has", ASKS.some(function (a) { return a.status === "coming" || a.reply; }));
    if (el) el.innerHTML = ASKS.map(function (a) {
      return '<div class="ask s-' + a.status + '"><div><b>Q' + a.q + ':</b> ' + esc(a.text) + '</div><div class="ans">' +
        (a.status === "waiting" ? "Sent. Only your teacher can see this." : a.status === "coming" ? "🙋 Your teacher is coming over." :
         a.reply ? "<b>Your teacher:</b> " + esc(a.reply) : "Your teacher has seen this.") + '</div></div>';
    }).join("");
  }
  // One "Ask the teacher" button, next to Finish later. The question it is about defaults to the one the student is on.
  function askButton() {
    var css = document.createElement("style");
    css.textContent = "#ask-btn{position:fixed;bottom:22px;z-index:9997;border:2px solid var(--navy,#6A4AF0);border-radius:999px;padding:10px 18px;background:#fff;color:var(--navy,#6A4AF0);font:700 .95rem system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.2)}" +
      "#ask-btn.has::after{content:'';display:inline-block;width:9px;height:9px;border-radius:50%;background:#DC2626;margin-left:8px;vertical-align:middle}" +
      "#ask-btn:focus-visible,#ask-box button:focus-visible{outline:3px solid #FBBF24;outline-offset:3px}" +
      "#ask-box{position:fixed;right:18px;bottom:84px;z-index:9999;width:380px;max-width:calc(100vw - 32px);max-height:70vh;overflow:auto;background:#fff;color:#1F2937;border-radius:14px;padding:18px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:1rem system-ui,sans-serif}" +
      "#ask-box h2{font-size:1.15rem;margin:0 0 8px}#ask-box label{font-weight:700;font-size:.95rem}#ask-box select{margin:0 0 10px 6px;font:inherit;padding:4px 6px;border-radius:8px}" +
      "#ask-box textarea{width:100%;box-sizing:border-box;min-height:70px}#ask-box .row{display:flex;gap:8px;margin-top:10px}" +
      "#ask-box .row button{flex:1;padding:10px;border-radius:10px;border:2px solid var(--navy,#6A4AF0);font-weight:700;cursor:pointer;background:#fff;color:var(--navy,#6A4AF0)}" +
      "#ask-box .row button.go{background:var(--navy,#6A4AF0);color:#fff}#ask-n{min-height:1.2em;font-size:.9rem;margin-top:8px;color:#475569}#ask-list{display:grid;gap:6px;margin-top:10px}";
    document.head.appendChild(css);
    var btn = document.createElement("button"); btn.id = "ask-btn"; btn.type = "button"; btn.textContent = "✋ Ask the teacher";
    document.body.appendChild(btn);
    function place() { var fl = $("fl-btn"); btn.style.right = (fl ? 84 + fl.offsetWidth + 10 : 84) + "px"; }
    place(); window.addEventListener("resize", place);
    function close() { var b = $("ask-box"); if (b) b.remove(); btn.focus(); }
    btn.onclick = function () {
      if ($("ask-box")) return close();
      var on = cur || (all.filter(function (q) { return !(S.r[q.id] && S.r[q.id].final); })[0] || all[all.length - 1]).num;
      var box = document.createElement("div"); box.id = "ask-box"; box.setAttribute("role", "dialog"); box.setAttribute("aria-labelledby", "ask-h");
      box.innerHTML = '<h2 id="ask-h">Ask the teacher</h2><label for="ask-q">About question</label><select id="ask-q">' +
        all.map(function (q) { return '<option value="' + q.num + '"' + (q.num === on ? " selected" : "") + '>' + q.num + '</option>'; }).join("") + '</select>' +
        '<textarea id="ask-t" maxlength="400" placeholder="What are you stuck on? Only your teacher sees this."></textarea>' +
        '<div class="row"><button type="button" id="ask-x">Close</button><button type="button" class="go" id="ask-go">Send</button></div><div id="ask-n" role="status"></div><div id="ask-list"></div>';
      document.body.appendChild(box);
      $("ask-x").onclick = close; $("ask-go").onclick = function () { askSend(this); };
      box.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
      showAsks(); $("ask-t").focus();
    };
  }

  // ---------- progress and summary ----------
  // After the lesson (70 minutes after the worksheet was opened for the group) the live window has closed and keeps
  // nothing, so each lesson objective a student meets at home is emailed to the teacher instead, once per objective
  // per device. Nothing is stored on the website: the email is the record.
  var OBJ_API = (window.GCSE_API || "https://gnxgefgjsgtqgclyvblh.supabase.co/functions/v1/ai-mark").replace(/ai-mark$/, "prep-done"), objBusy = false;
  function objMail() {
    if (!DIFF || objBusy || !window.WS_OPENED_AT || Date.now() < window.WS_OPENED_AT + 70 * 60000) return;
    var me = (window.Abity && Abity.me()) || {}; if (!me.token || !me.name) return;
    S.om = S.om || {}; var st = objStatus(), k = st.findIndex(function (v, i) { return v && !S.om[i]; }); if (k < 0) return;
    var done = all.filter(function (q) { return S.r[q.id] && S.r[q.id].final; }).length;
    objBusy = true;
    fetch(OBJ_API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ kind: "ws", token: me.token, name: me.name,
      page: D.slug, title: D.title, obj: k + 1, objectives: D.objectives.map(function (o, i) { return { t: o, s: ["not yet", "met with help", "met"][st[i]] }; }),
      done: done, of: all.length }) })
      .then(function (r) { return r.json(); }).then(function (j) { objBusy = false; if (j.ok) { S.om[k] = 1; save(); objMail(); } })
      .catch(function () { objBusy = false; });
  }
  function progress() {
    objMail();
    var done = all.filter(function (q) { return S.r[q.id] && S.r[q.id].final; }).length;
    var left = all.length - done;   // goal gradient: count down near the finish
    $("pg-t").textContent = done && left && left <= 3 ? "Only " + left + " to go" : done + " of " + all.length + " done";
    if (DIFF) {
      objStatus().forEach(function (st, k) { var el = $("obs-" + (k + 1)); if (el) { el.textContent = st === 2 ? "✓ Done" : st === 1 ? "✓ With help" : ""; el.className = "ob-s s" + st; } });
      live(true);
    }
    $("pg").style.width = (100 * done / all.length) + "%";
    $("pg").parentNode.classList.toggle("full", done === all.length);
    if (pager) pager.ticks();
    summary();
  }
  function summary() {
    var el = $("summary"), got = 0, first = 0, tot = 0, by = {};
    all.forEach(function (q) { var r = S.r[q.id]; tot += q.marks; by[q.stage] = by[q.stage] || [0, 0]; by[q.stage][1] += q.marks;
      if (r && r.final) { got += r.marks; first += r.first != null ? r.first : r.marks; by[q.stage][0] += r.marks; } });
    var done = all.every(function (q) { return S.r[q.id] && S.r[q.id].final; });
    if (!done) { el.innerHTML = '<p class="note" style="margin:0">Your score appears here when every question is checked. You can improve a written or code answer and check it again, up to ' + CHECKS + ' times.</p>'; return; }
    try { localStorage.setItem("abity-gcse-done-" + D.slug, String(got) + "/" + tot); } catch (e) {}
    var best = Object.keys(by).sort(function (a, b) { return by[b][0] / by[b][1] - by[a][0] / by[a][1]; })[0];   // peak-end: finish on a strength
    el.innerHTML = '<h2 style="margin-bottom:8px">Worksheet complete</h2><div class="big">' + got + ' / ' + tot + '</div>' +
      '<div class="grid">' + Object.keys(by).map(function (k) { return '<div><small>' + esc((STAGES[k] || [k])[0]) + '</small><b>' + by[k][0] + ' / ' + by[k][1] + '</b></div>'; }).join("") + '</div>' +
      (by[best][0] * 2 >= by[best][1] ? '<p><b>Your strongest section: ' + esc((STAGES[best] || [best])[0]) + '.</b></p>' : "") +
      '<p class="note">Your teacher sees your work when you hand it in.</p>';
    handin();
  }

  // ---------- hand in ----------
  // The answers go to hw-submit, which marks them again on the server from its own copy of the questions and mark
  // schemes (three AI markers for written answers), may set one follow-up or stretch task, then emails the teacher.
  var HAND = (window.GCSE_API || "https://gnxgefgjsgtqgclyvblh.supabase.co/functions/v1/ai-mark").replace(/ai-mark$/, "hw-submit");
  S.meta = S.meta || { started: new Date().toISOString(), away: 0, pastes: {} };
  if (S.h) S.h.busy = false;   // a hand-in cut off by a reload can be tried again
  document.addEventListener("visibilitychange", function () { if (document.hidden) { S.meta.away++; save(); } });
  function handin() {
    var box = $("handin");
    if (!box) { box = document.createElement("div"); box.id = "handin"; box.className = "summary"; $("summary").after(box); }
    var me = (window.Abity && Abity.me()) || {}, h = S.h || {};
    if (box.dataset.state === (h.stage || "ready") + (h.busy ? "b" : "")) return;
    box.dataset.state = (h.stage || "ready") + (h.busy ? "b" : "");
    if (!me.token || !me.name) { box.innerHTML = '<p class="note" style="margin:0">To hand in, open this worksheet from your class link so the site knows who you are.</p>'; return; }
    if (h.stage === "followup") {
      box.innerHTML = '<h2 style="margin-bottom:6px">' + (h.fu.kind === "stretch" ? "Stretch question" : "One more task") + ' <span class="mk">[' + h.fu.marks + ']</span></h2>' +
        '<p>' + esc(h.fu.prompt) + '</p><textarea id="fu-ans" rows="6" placeholder="Your answer">' + esc(h.fuAns || "") + '</textarea>' +
        '<p><button class="btn" id="fu-go"' + (h.busy ? " disabled" : "") + '>' + (h.busy ? "Sending…" : "Send it and hand in") + '</button></p><p class="note" id="hi-note">Your work is handed in when you send this.</p>';
      $("fu-ans").oninput = function () { h.fuAns = this.value; save(); };
      $("fu-go").onclick = function () { if (!String(h.fuAns || "").trim()) return ($("hi-note").textContent = "Answer the task first.");
        send({ action: "followup", pending: h.pending, secret: h.secret, answer: h.fuAns, meta: { pastes: 0, seconds: 0, reflection: window.abityReflect && abityReflect() } }); };
      return;
    }
    var again = h.stage === "done";
    box.innerHTML = (again ? '<h2 style="margin-bottom:6px">Handed in ✓</h2><p>Your teacher has your work' + (h.score != null ? ' (' + h.score + ' / ' + h.total + ')' : '') + '.' +
        (h.fuMark != null ? ' Your ' + (h.fuKind === "stretch" ? "stretch" : "follow-up") + ' task: ' + h.fuMark + ' / ' + h.fuMarks + '.' : '') + ' You can improve your answers and hand in again.</p>'
      : '<h2 style="margin-bottom:6px">Hand in</h2><p>Handing in as <b>' + esc(me.name) + '</b>. Your answers are marked again by the AI examiner and sent to your teacher.</p>') +
      '<p><button class="btn" id="hi-go"' + (h.busy ? " disabled" : "") + '>' + (h.busy ? "Handing in… (up to a minute)" : again ? "Hand in again" : "Hand in to my teacher") + '</button></p><p class="note" id="hi-note"></p>';
    $("hi-go").onclick = function () {
      var answers = {}, code = {}, matches = {};
      all.forEach(function (q) { if (S.a[q.id] != null) answers[q.id] = S.a[q.id];
        if (q.type === "code" && window.CodeBox) code[q.id] = CodeBox.status(q.id) || "";
        if (q.type === "match" && S.r[q.id]) matches[q.id] = S.r[q.id].marks; });
      var diff = DIFF ? { help: liveState().help,
        obj: D.objectives.map(function (o, k) { return { t: o, qs: all.filter(function (q) { return q.core === k + 1; }).map(function (q) { return q.num; }) }; }),
        asks: ASKS.map(function (a) { return { q: a.q, text: a.text, reply: a.reply || (a.status === "coming" ? "(came over)" : "") }; }) } : null;
      send({ answers: answers, matches: matches, meta: { started: S.meta.started, away: S.meta.away, pastes: S.meta.pastes || {}, assist: document.documentElement.classList.contains("a11y-assist"), code: code, diff: diff, reflection: window.abityReflect && abityReflect() } });
    };
  }
  function send(extra) {
    var me = Abity.me() || {}, h = S.h = S.h || {}; h.busy = true; save(); handin();
    fetch(HAND, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.assign({ page: D.slug, token: me.token, name: me.name }, extra)) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.ok) throw new Error(j.error || "Hand-in failed"); return j; }); })
      .then(function (j) {
        h.busy = false;
        if (j.stage === "followup") { h.stage = "followup"; h.pending = j.pending; h.secret = j.secret; h.fu = j.followup; h.fuAns = ""; }
        else { h.stage = "done"; h.score = j.score; h.total = j.total; h.fuMark = j.followup ? j.followup.awarded : null; h.fuMarks = j.followup ? j.followup.marks : null; h.fuKind = j.followup ? j.followup.kind : null; delete h.pending; delete h.secret; }
        save(); handin();
      })
      .catch(function (err) { h.busy = false; save(); handin(); var n = $("hi-note"); if (n) n.textContent = err && err.message && !/fetch/i.test(err.message) ? err.message : "Couldn't reach the server. Nothing was lost: try again in a minute."; });
  }
  // Code questions use the CodeBox editor (real Python or C#, run in this browser)
  var codeTas = document.querySelectorAll("textarea[data-code]");
  if (codeTas.length) {
    var sc = document.createElement("script"); sc.src = "/codebox.js";
    sc.onload = function () {
      codeTas.forEach(function (ta) {
        var q = byId(ta.dataset.code);
        window.CodeBox.build(ta, q.starter || "", { key: "abity-gcse-ws-" + D.slug, lang: D.lang || "py" });
        ta.addEventListener("input", function () { S.a[q.id] = ta.value; save(); });
      });
    };
    document.head.appendChild(sc);
  }
  // Copy and paste are switched off (the accessibility panel's assistive tools mode allows them)
  var nocpT;
  function noCP(e, msg) {
    if (document.documentElement.classList.contains("a11y-assist")) return;
    e.preventDefault();
    var t = $("nocp"); if (!t) { t = document.createElement("div"); t.id = "nocp"; t.setAttribute("role", "status"); document.body.appendChild(t); }
    t.textContent = msg; t.classList.add("on"); clearTimeout(nocpT); nocpT = setTimeout(function () { t.classList.remove("on"); }, 2200);
  }
  var inField = function (e) { return e.target.closest && e.target.closest("textarea, input"); };
  ["copy", "cut"].forEach(function (ev) { document.addEventListener(ev, function (e) { noCP(e, "Copying is switched off for this work."); }, true); });
  // Every paste attempt is counted per question (sent with the hand-in for the teacher's JSON), even when assistive tools allow it
  document.addEventListener("paste", function (e) {
    var id = e.target && (e.target.name || (e.target.id || "").replace(/^code-/, ""));
    if (id) { S.meta.pastes = S.meta.pastes || {}; S.meta.pastes[id] = (S.meta.pastes[id] || 0) + 1; save(); }
    noCP(e, "Pasting is switched off: type your answer.");
  }, true);
  document.addEventListener("drop", function (e) { if (inField(e)) noCP(e, "Pasting is switched off: type your answer."); }, true);
  document.addEventListener("dragstart", function (e) { if (!inField(e)) noCP(e, "Copying is switched off for this work."); }, true);
  document.addEventListener("beforeinput", function (e) { if (/^insertFrom(Paste|Drop|PasteAsQuotation)$/.test(e.inputType)) noCP(e, "Pasting is switched off: type your answer."); }, true);
  document.addEventListener("contextmenu", function (e) { if (!inField(e)) noCP(e, "Copying is switched off for this work."); }, true);
  progress();
  $("reset").onclick = function (e) {
    if (e.target.dataset.arm !== "1") { e.target.dataset.arm = "1"; e.target.textContent = "Click again to clear every answer"; setTimeout(function () { e.target.dataset.arm = ""; e.target.textContent = "Start again"; }, 3000); return; }
    try { localStorage.removeItem(KEY); localStorage.removeItem("abity-gcse-done-" + D.slug); } catch (err) {} location.reload();
  };
  finishLater();
  resumeHere();
  backToWeek();
  if (DIFF) askButton();
  // the sidebar goes in once its styles have arrived; if either fails, the old tabs and buttons stay as they were
  var rcss = document.createElement("link"); rcss.rel = "stylesheet"; rcss.href = "/gcse/rail.css";
  rcss.onload = function () { var r = document.createElement("script"); r.src = "/gcse/rail.js"; document.body.appendChild(r); };
  document.head.appendChild(rcss);

  // Carry on from a code saved with Finish later, on any device signed in to the same class
  function resumeHere() {
    var at = document.querySelector("main .intro");
    if (!at || !window.Abity || !Abity.token()) return;
    var box = document.createElement("div"); box.style.margin = "10px 0 0";
    box.innerHTML = '<button type="button" id="rs-btn" style="border:2px solid #0B7566;background:#fff;color:#0B7566;border-radius:999px;padding:8px 16px;font-weight:700;cursor:pointer">↩ Resume with my code</button>' +
      '<div id="rs-form" hidden style="margin-top:8px"><label for="rs-code"><b>Type the code you picked</b></label> <input id="rs-code" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="20" style="padding:8px;border:2px solid #CFCAEA;border-radius:10px"> <button type="button" id="rs-go" style="border:0;background:#0B7566;color:#fff;border-radius:10px;padding:9px 16px;font-weight:700;cursor:pointer">Resume</button>' +
      '<p style="margin:6px 0 0;font-size:.9rem">This replaces the answers saved on this device for this worksheet.</p><p id="rs-msg" role="status" style="color:#B91C1C;margin:4px 0 0"></p></div>';
    at.appendChild(box);
    $("rs-btn").onclick = function () { var f = $("rs-form"); f.hidden = !f.hidden; if (!f.hidden) $("rs-code").focus(); };
    $("rs-code").onkeydown = function (e) { if (e.key === "Enter") $("rs-go").click(); };
    $("rs-go").onclick = function () {
      var code = $("rs-code").value.replace(/\s+/g, "").toLowerCase(), msg = $("rs-msg"), go = $("rs-go");
      if (!/^[a-z0-9]{6,20}$/.test(code)) { msg.textContent = "Codes are at least 6 letters or numbers."; return; }
      go.disabled = true; msg.textContent = "Looking…";
      Abity.rpc("site_ws_load", { p_token: Abity.token(), p_page: D.slug, p_code: code }).then(function (r) {
        go.disabled = false;
        if (r && r.ok && r.data) {
          S.a = r.data.a || {}; S.r = r.data.r || {};
          try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { msg.textContent = "This browser can't save work. Try another browser."; return; }
          location.reload(); return;
        }
        msg.textContent = { notfound: "No work saved with that code for this worksheet in your class. Check the code (it lasts 14 days).",
          slow: "Too many tries. Wait ten minutes and try again.", signin: "Sign in with your class link first." }[r && r.reason] || "That didn't work. Try again.";
      }).catch(function () { go.disabled = false; msg.textContent = "Can't connect. Check your internet and try again."; });
    };
  }
  function backToWeek() {
    var d = document.createElement("p"); d.style.cssText = "text-align:center;margin:28px 16px";
    d.innerHTML = '<a href="/group" style="display:inline-block;color:var(--muted,#64748b);font-weight:700;text-decoration:underline;text-underline-offset:3px;padding:10px 14px">← Back to this week</a>';
    (document.querySelector("main") || document.body).appendChild(d);
  }

  // Finish later: the student picks a code and this worksheet's answers and checks are saved under it (no name) for
  // 14 days. On another device signed in to the same group, Resume on the class page loads them back.
  function finishLater() {
    var css = document.createElement("style");
    css.textContent = "#fl-btn{position:fixed;right:84px;bottom:22px;z-index:9997;border:0;border-radius:999px;padding:12px 18px;background:var(--navy,#6A4AF0);color:#fff;font:700 .95rem system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.2)}" +
      "#fl-btn:focus-visible,#fl-box button:focus-visible{outline:3px solid #FBBF24;outline-offset:3px}" +
      "#fl-back{position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:9998}" +
      "#fl-box{position:fixed;right:18px;bottom:84px;z-index:9999;width:360px;max-width:calc(100vw - 32px);background:#fff;color:#1F2937;border-radius:14px;padding:18px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:1rem system-ui,sans-serif}" +
      "#fl-box h2{font-size:1.15rem;margin:0 0 6px}#fl-box p{margin:0 0 10px}#fl-box input{width:100%;box-sizing:border-box;padding:10px;border:2px solid #CFCAEA;border-radius:10px;font:1.1rem ui-monospace,monospace;letter-spacing:.08em}" +
      "#fl-box .row{display:flex;gap:8px;margin-top:12px}#fl-box .row button{flex:1;padding:10px;border-radius:10px;border:2px solid var(--navy,#6A4AF0);font-weight:700;cursor:pointer;background:#fff;color:var(--navy,#6A4AF0)}" +
      "#fl-box .row button.go{background:var(--navy,#6A4AF0);color:#fff}#fl-box .msg{min-height:1.2em;color:#B91C1C;font-size:.9rem;margin-top:8px}";
    document.head.appendChild(css);
    var btn = document.createElement("button");
    btn.id = "fl-btn"; btn.type = "button"; btn.textContent = "💾 Finish later";
    document.body.appendChild(btn);
    function close() { var a = $("fl-back"), b = $("fl-box"); if (a) a.remove(); if (b) b.remove(); btn.focus(); }
    btn.onclick = function () {
      if ($("fl-box")) return close();
      var back = document.createElement("div"); back.id = "fl-back"; back.onclick = close;
      var box = document.createElement("div"); box.id = "fl-box"; box.setAttribute("role", "dialog"); box.setAttribute("aria-labelledby", "fl-h");
      box.innerHTML = '<h2 id="fl-h">Finish later</h2><p>Make up a code you will remember: at least 6 letters or numbers, no spaces. ' +
        'To carry on, sign in on any device with your class link, open this worksheet, press <b>Resume with my code</b> and type the code. It keeps for 14 days.</p>' +
        '<label for="fl-code" style="font-weight:700">Your code</label><input id="fl-code" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="20">' +
        '<div class="msg" id="fl-msg" role="status"></div><div class="row"><button type="button" id="fl-no">Cancel</button><button type="button" class="go" id="fl-go">Save my work</button></div>';
      document.body.appendChild(back); document.body.appendChild(box);
      var inp = $("fl-code"); inp.focus();
      $("fl-no").onclick = close;
      box.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); if (e.key === "Enter") $("fl-go").click(); });
      $("fl-go").onclick = function () {
        var code = inp.value.replace(/\s+/g, "").toLowerCase(), msg = $("fl-msg"), go = $("fl-go");
        if (!/^[a-z0-9]{6,20}$/.test(code)) { msg.textContent = "Use at least 6 letters or numbers, with no spaces or symbols."; return; }
        var tok = window.Abity && Abity.token();
        if (!tok) { msg.textContent = "Open this worksheet from your class link first, then try again."; return; }
        go.disabled = true; go.textContent = "Saving…"; msg.textContent = "";
        Abity.rpc("site_ws_save", { p_token: tok, p_page: D.slug, p_code: code, p_data: { a: S.a, r: S.r } }).then(function (r) {
          go.disabled = false; go.textContent = "Save my work";
          if (r && r.ok) {
            box.innerHTML = '<h2 id="fl-h">Saved ✓</h2><p>Your code is <b style="font-family:ui-monospace,monospace;font-size:1.15rem">' + esc(code) + '</b>. Write it down.</p>' +
              '<p>To carry on: sign in with your class link, open this worksheet, press <b>Resume with my code</b> and type the code.</p><div class="row"><button type="button" class="go" id="fl-ok">Done</button></div>';
            $("fl-ok").onclick = close; $("fl-ok").focus(); return;
          }
          msg.textContent = { taken: "Someone in your group already uses that code. Pick a different one.", code: "Use at least 6 letters or numbers, with no spaces or symbols.",
            signin: "Open this worksheet from your class link first, then try again.", big: "Your work is too big to save. Ask your teacher." }[r && r.reason] || "It couldn't be saved. Try again.";
        }).catch(function () { go.disabled = false; go.textContent = "Save my work"; msg.textContent = "Can't connect. Check your internet and try again."; });
      };
    };
  }
  }
})();
