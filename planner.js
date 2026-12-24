// The planner page. Reads the same groups, lessons, switches and homework as admin, and saves the teacher's own
// timetable, dates, notes and jobs through site_planner. The working-out is in planner-core.js.
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); };
  var K = window.Plan, SITE = location.origin;
  var TYPES = { inset: "INSET or closed", exam: "Exam or mock", meeting: "Meeting or event", deadline: "Deadline", trip: "Trip", other: "Other date" };
  var VIEWS = [["day", "Day"], ["week", "Week"], ["classes", "Classes"], ["todo", "To do"], ["dates", "Dates"], ["tt", "Timetable"]];
  var PW = null, D = null, HW = [], DECKS = {}, SOW = {}, TID = "", P = null, C = null, PLANS = {};
  var VIEW = "day", DAY = null, WEEK = null, CLS = null, TERM = null, ADD = null, PAINT = null, OTHERS = false, MAKEALL = false;
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function today() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function uid() { var a = new Uint8Array(8); crypto.getRandomValues(a); return Array.prototype.map.call(a, function (x) { return ("0" + x.toString(16)).slice(-2); }).join(""); }

  function toast(t, undo) {
    document.querySelectorAll(".toast").forEach(function (x) { x.remove(); });
    var d = document.createElement("div"); d.className = "toast"; d.setAttribute("role", "status"); d.textContent = t;
    if (undo) { var b = document.createElement("button"); b.type = "button"; b.textContent = "Undo"; b.onclick = function () { d.remove(); undo(); }; d.appendChild(b); }
    document.body.appendChild(d); setTimeout(function () { d.remove(); }, undo ? 7000 : 2600);
  }
  function rpc(fn, action, args) {
    return Abity.rpc(fn, { p_pw: PW, p_action: action, p_args: args || {} }).then(function (r) {
      if (r && r.auth === false) { out("Your session has ended. Log in again."); throw new Error("auth"); }
      if (r && r.wait) { toast("Too many wrong tries. Wait 15 minutes."); throw new Error("auth"); }
      if (!r || !r.ok) throw new Error((r && r.error) || "failed");
      return r;
    });
  }
  function admin(a, x) { return rpc("site_admin", a, x); }

  // ---------- Saving ----------
  function recalc() { C = K.calendar(P); PLANS = {}; }
  function apply(ch) { ch.forEach(function (c) { if (c.val == null) delete P[c.kind][c.key]; else P[c.kind][c.key] = c.val; }); recalc(); }
  // Shown at once, then saved. If saving fails the page goes back to what the server has. Every change can be undone.
  function save(ch, msg, noUndo) {
    var back = ch.map(function (c) { var o = P[c.kind][c.key]; return { kind: c.kind, key: c.key, val: o === undefined ? null : o }; });
    apply(ch); draw();
    return rpc("site_planner", "set", { teacher_id: TID, changes: ch }).then(function () {
      if (msg) toast(msg, noUndo ? null : function () { save(back, "Undone", true); });
    }).catch(function (e) {
      if (e.message === "auth") return;
      toast("Couldn't save that. Check your connection and try again.");
      apply(back); draw();
    });
  }
  function loadPlan() {
    return rpc("site_planner", "get", { teacher_id: TID }).then(function (r) {
      P = { tt: {}, slot: {}, event: {}, todo: {}, set: {} };
      r.rows.forEach(function (x) { P[x[0]][x[1]] = x[2]; }); recalc();
    });
  }

  // ---------- Classes and lessons ----------
  function gById(id) { return D.groups.find(function (g) { return g.id === id; }); }
  function paper(g) { return g.course === "alevel" && /^[A-Z][12]$/.test(g.name) ? +g.name[1] : null; }
  function gName(g) { var p = paper(g); return p ? g.year + g.name[0] + " Paper " + p : g.year + g.name; }
  function tName(id) { var t = D.teachers.find(function (x) { return x.id === id; }); return t ? t.name : ""; }
  function mine() { return D.groups.filter(function (g) { return g.teacher_id === TID; }); }
  // The classes this planner is about: those on the timetable, or until there is one, the A Level classes being trialled
  function active() {
    var on = D.groups.filter(function (g) { return K.hasSlots(P, g.id); });
    return on.length ? on : mine().filter(function (g) { return g.course === "alevel"; });
  }
  function lessonsFor(g, t) {
    if (g.course === "ks3") {
      var out = [];
      D.items.filter(function (i) { return i.year === g.year && i.term === t; }).forEach(function (i) {
        (i.lessons || []).forEach(function (l) { if (/^L\d+$/.test(l.lesson)) out.push({ id: i.item + "|" + l.lesson, focus: i.title + " " + l.lesson.slice(1) + ": " + l.title, term: t, kind: "ks3", item: i.item, lesson: l.lesson, href: i.href }); });
      });
      return out;
    }
    var s = SOW[g.course], Y = s && s.years[g.year], p = paper(g);
    return Y ? Y.lessons.filter(function (l) { return l.term === t && (!l.paper || !p || l.paper === p); }) : [];
  }
  function planOf(g, y, t) {
    var k = g.id + "|" + y + "|" + t;
    return PLANS[k] = PLANS[k] || K.plan(P, C, g.id, y, t, lessonsFor(g, t));
  }
  function rowAt(date, p, gid) { var w = C.week(date), g = gById(gid); return w && g ? planOf(g, w.y, w.t).rows.find(function (r) { return r.date === date && r.p === p; }) : null; }
  function built(g, l, kind) { var s = SOW[g.course]; return !!(l && s && s.built && s.built[kind] && s.built[kind].indexOf(l.id) >= 0); }
  function deck(l) { var m = /(\d+)-t(\d+)-l(\d+)$/.exec(l.id); return m ? DECKS[+m[1] + "-" + +m[2] + "-" + +m[3]] : null; }
  function sent(gid, kind, ref) { return D.sent.some(function (s) { return s.group_id === gid && s.kind === kind && s.ref === ref; }); }
  function k3on(gid, l) { return D.switches.some(function (s) { return s.group_id === gid && s.item === l.item && s.lesson === l.lesson; }); }
  function sw(on, data, text) { return '<span class="swl">' + esc(text) + '<button type="button" class="sw" role="switch" aria-checked="' + !!on + '" aria-label="' + esc(text) + '" ' + data + '></button></span>'; }
  function lname(l) { return (l.lesson && l.kind !== "ks3" ? "Lesson " + l.lesson + ": " : "") + l.focus; }

  function lessonActs(g, l) {
    var h = "", id = esc(l.id);
    if (l.kind === "ks3") return '<a class="sb" href="' + esc(l.href) + '" target="_blank" rel="noopener">Workbook</a>' + sw(k3on(g.id, l), 'data-k3="' + esc(g.id + "|" + l.item + "|" + l.lesson) + '"', "Open for class");
    if (built(g, l, "prep")) h += '<a class="sb" href="/gcse/' + id + '" target="_blank" rel="opener">Prep</a>';
    if (built(g, l, "pw")) h += '<a class="sb" href="/gcse/pw/' + id + '" target="_blank" rel="noopener" title="Prep work notes sheet, to print">PW</a>';
    if (deck(l)) h += '<a class="sb main" href="/board/teach?g=' + esc(g.id) + '&lesson=' + id + '" target="_blank" rel="noopener">Start board</a>';
    if (built(g, l, "ws")) h += '<a class="sb" href="/gcse/ws/' + id + '" target="_blank" rel="opener">Worksheet</a>' + sw(sent(g.id, "ws", l.id), 'data-mark="' + esc(g.id + "|ws|" + l.id) + '"', "Worksheet open");
    if (built(g, l, "ws") && sent(g.id, "ws", l.id)) h += '<a class="sb" href="/gcse/live?g=' + esc(g.id) + '&p=' + id + '" target="_blank" rel="noopener">Live</a>';
    return h || (l.kind === "lesson" ? '<span class="tag">Nothing built yet</span>' : "");
  }

  // ---------- Jobs ----------
  // The weekly routine: preps shared by the last school day of the week before, homework set on the Monday
  function routine(now) {
    var out = [], wNow = C.week(now) || C.week(C.nextDay(now) || now); if (!wNow) return out;
    var ix = C.weeks.indexOf(wNow), ws = C.weeks.slice(ix, ix + 3);
    active().forEach(function (g) {
      ws.forEach(function (w) {
        var due = C.nextDay(w.mon, -1) || w.mon;
        planOf(g, w.y, w.t).rows.forEach(function (r) {
          if (r.mon !== w.mon || !r.lesson || r.missed || !built(g, r.lesson, "prep") || (r.date || K.add(w.mon, 4)) < now) return;
          out.push({ auto: "prep", d: due, g: g, ref: r.lesson.id, title: "Share prep with " + gName(g) + ": " + r.lesson.focus, sub: r.date ? "For the lesson on " + K.nice(r.date) : "For the week of " + K.nice(w.mon), link: SITE + "/c/" + g.link, on: sent(g.id, "prep", r.lesson.id) });
        });
        var s = SOW[g.course], Y = s && s.years[g.year], p = paper(g);
        ((Y && Y.homework) || []).filter(function (h) { return h.term === w.t && h.week === w.wk; }).forEach(function (h) {
          var x = HW.find(function (q) { return q.course === g.course && q.sow_id === h.id && (!q.paper || !p || q.paper === p); });
          if (x && K.add(w.mon, 4) >= now) out.push({ auto: "hw", d: w.mon < w.term.s ? w.term.s : w.mon, g: g, ref: x.id, title: "Set homework for " + gName(g) + ": " + x.title, sub: "Due " + K.nice(K.add(w.mon, 4)), link: SITE + "/hw/" + x.code, on: sent(g.id, "hw", x.id) });
        });
      });
    });
    return out;
  }
  function own() { return Object.keys(P.todo).map(function (k) { return Object.assign({ id: k }, P.todo[k]); }); }
  function byDate(a, b) { return (a.d || "9") < (b.d || "9") ? -1 : (a.d || "9") > (b.d || "9") ? 1 : 0; }
  function jobRow(j, now) {
    var late = j.d && j.d < now && !(j.auto ? j.on : j.done);
    var when = j.d ? '<span class="' + (late ? "late" : "") + '">' + (late ? "Was due " : j.d === now ? "Today" : "") + (j.d === now ? "" : K.nice(j.d)) + '</span>' : "";
    if (j.auto) return '<div class="td' + (j.on ? " done" : "") + '"><input type="checkbox" data-auto="' + esc(j.g.id + "|" + j.auto + "|" + j.ref) + '" aria-label="' + esc(j.title) + '"' + (j.on ? " checked" : "") + '><div class="x"><b>' + esc(j.title) + '</b>' + when + '<span> · ' + esc(j.sub) + '</span></div><button type="button" class="sb" data-copy="' + esc(j.link) + '">Copy link</button></div>';
    return '<div class="td' + (j.done ? " done" : "") + '"><input type="checkbox" data-tick="' + j.id + '" aria-label="' + esc(j.title) + '"' + (j.done ? " checked" : "") + '><div class="x"><b>' + esc(j.title) + '</b>' + when + '</div><button type="button" class="sb" data-job="' + j.id + '">Edit</button></div>';
  }
  function evRow(e) {
    var g = e.g && gById(e.g);
    return '<button type="button" class="ev" data-ev="' + e.id + '"><span class="when">' + K.nice(e.d) + (e.e ? " to " + K.nice(e.e) : "") + '</span><span><b>' + esc(e.title) + '</b> <span class="tag">' + TYPES[e.type] + '</span>' + (g ? ' <span class="tag">' + esc(gName(g)) + '</span>' : "") + (e.off ? ' <span class="tag miss">No lessons</span>' : "") + (e.note ? '<span class="note" style="display:block">' + esc(e.note) + '</span>' : "") + '</span></button>';
  }

  // ---------- Views ----------
  function blankAsk() { return Object.keys(P.tt).length ? "" : '<div class="ask"><span><b>Your timetable is blank.</b> Until you fill it in, A Level lessons are shown by scheme-of-work week, without days.</span><button type="button" class="sb main" data-go="tt">Fill in timetable</button></div>'; }
  function abAsk(w) {
    if (!w || C.abKnown(w.y)) return "";
    return '<div class="ask"><span><b>Is the week of ' + K.nice(w.mon) + ' Week A or Week B?</b> Set it once and the rest of the school year follows, skipping holidays.</span><button type="button" class="sb main" data-ab="' + w.mon + '|A">Week A</button><button type="button" class="sb main" data-ab="' + w.mon + '|B">Week B</button></div>';
  }
  function weekLine(w) { return w ? "Term " + w.t + ", week " + w.wk + " · Week " + C.ab(w.mon) + (C.abKnown(w.y) ? "" : " (not confirmed)") : "School holiday"; }

  function vDay() {
    var now = today(), w = C.week(DAY), shut = C.closed(DAY), ab = w && C.ab(w.mon), dn = K.dow(DAY), times = P.set.times || [];
    var h = '<div class="head"><div><h1>' + (DAY === now ? "Today, " : "") + K.nice(DAY, true) + '</h1><p>' + weekLine(shut === "School holiday" ? null : w) + '</p></div><div class="acts"><button type="button" class="sb" data-day="-1" aria-label="Previous school day">‹</button><button type="button" class="sb" data-day="0">Today</button><button type="button" class="sb" data-day="1" aria-label="Next school day">›</button></div></div>';
    if (DAY !== now && C.closed(now) && DAY === C.nextDay(now)) h += '<p class="none" style="margin:0 0 12px">No school today. This is the next school day.</p>';
    h += blankAsk() + abAsk(w);
    var ev = C.on(DAY); if (ev.length) h += '<div class="box"><h2>On this day</h2>' + ev.map(evRow).join("") + '</div>';
    if (shut) h += '<div class="box"><p class="none">No lessons: ' + esc(shut) + '.</p></div>';
    else if (Object.keys(P.tt).length) {
      h += '<div class="box">';
      for (var p = 1; p <= 5; p++) {
        var cell = P.tt[ab + "-" + dn + "-" + p], g = cell && cell.g && gById(cell.g), key = DAY + "-" + p, s = P.slot[key] || {}, body;
        if (g) {
          var r = rowAt(DAY, p, g.id) || {}, l = r.lesson;
          body = '<span class="cls">' + esc(gName(g)) + '</span><h3>' + (r.closed ? "No lesson: " + esc(r.closed) : r.other ? esc(r.other) : l ? esc(lname(l)) : "Spare lesson, nothing left in this term's plan") + '</h3>' + (r.missed ? '<span class="tag miss">Not taught, moved to the next lesson</span>' : "") +
            (s.n ? '<div class="note">' + esc(s.n) + '</div>' : "") + '<div class="acts">' + (l && !r.missed ? lessonActs(g, l) : "") + '<button type="button" class="sb" data-slot="' + key + '">' + (s.n ? "Edit" : "Add note or change") + '</button></div>';
        } else body = '<h3>' + (cell ? esc(cell.t) : "Free") + '</h3>' + (s.n ? '<div class="note">' + esc(s.n) + '</div>' : "") + '<div class="acts"><button type="button" class="sb" data-slot="' + key + '">' + (s.n ? "Edit note" : "Add note") + '</button></div>';
        h += '<div class="per' + (cell ? "" : " free") + '"><div class="n">' + p + (times[p - 1] ? '<small>' + esc(times[p - 1]) + '</small>' : "") + '</div><div>' + body + '</div></div>';
      }
      h += '</div>';
    } else if (w) {
      h += '<div class="box"><h2>Lessons this week</h2>' + (active().map(function (g) {
        return planOf(g, w.y, w.t).rows.filter(function (r) { return r.mon === w.mon && r.lesson; }).map(function (r) { return '<div class="td"><div class="x"><span class="cls">' + esc(gName(g)) + '</span><b>' + esc(lname(r.lesson)) + '</b><div class="acts" style="margin-top:6px">' + lessonActs(g, r.lesson) + '</div></div></div>'; }).join("");
      }).join("") || '<p class="none">Nothing planned.</p>') + '</div>';
    }
    var js = routine(now).filter(function (j) { return !j.on && j.d <= DAY; }).concat(own().filter(function (t) { return !t.done && t.d && t.d <= DAY; })).sort(byDate);
    return h + '<div class="box"><h2>To do by this day</h2>' + (js.map(function (j) { return jobRow(j, now); }).join("") || '<p class="none">Nothing due.</p>') + '</div>';
  }

  function vWeek() {
    var w = C.week(WEEK), i = C.weeks.indexOf(w), now = today(), ab = C.ab(w.mon), h, has = Object.keys(P.tt).length;
    h = '<div class="head"><div><h1>Week of ' + K.nice(w.mon, true) + '</h1><p>' + weekLine(w) + '</p></div><div class="acts">' +
      (C.abKnown(w.y) ? '<button type="button" class="sb" data-ab="' + w.mon + '|' + (ab === "A" ? "B" : "A") + '">Change to Week ' + (ab === "A" ? "B" : "A") + '</button>' : "") +
      '<button type="button" class="sb" data-wk="-1" aria-label="Previous week"' + (i < 1 ? " disabled" : "") + '>‹</button><button type="button" class="sb" data-wk="0">This week</button><button type="button" class="sb" data-wk="1" aria-label="Next week"' + (i >= C.weeks.length - 1 ? " disabled" : "") + '>›</button></div></div>' + abAsk(w) + blankAsk();
    if (!has) h += '<div class="box"><h2>Lessons this week</h2>' + (active().map(function (g) {
      return planOf(g, w.y, w.t).rows.filter(function (r) { return r.mon === w.mon && r.lesson; }).map(function (r) { return '<div class="td"><div class="x"><b>' + esc(lname(r.lesson)) + '</b><span>' + esc(gName(g)) + '</span></div></div>'; }).join("");
    }).join("") || '<p class="none">Nothing planned.</p>') + '</div>';
    var col = [], d, p;
    for (d = 1; d <= 5; d++) {
      var date = K.add(w.mon, d - 1), shut = C.closed(date);
      col.push({ date: date, head: '<div class="h' + (shut ? " off" : "") + '" style="grid-column:' + (d + 1) + ';grid-row:1">' + K.nice(date) + '<small>' + esc(shut || C.on(date).map(function (e) { return e.title; }).join(", ")) + '</small></div>', shut: shut });
    }
    h += '<div class="wk"><div class="grid"><div class="corner"></div>';
    for (p = 1; p <= 5; p++) h += '<div class="h pn" style="grid-column:1;grid-row:' + (p + 1) + '">' + p + '</div>';
    col.forEach(function (c, x) {
      h += c.head;
      for (p = 1; p <= 5; p++) {
        var cell = P.tt[ab + "-" + (x + 1) + "-" + p], g = cell && cell.g && gById(cell.g), key = c.date + "-" + p, s = P.slot[key] || {}, r = g && rowAt(c.date, p, g.id), pos = ' style="grid-column:' + (x + 2) + ';grid-row:' + (p + 1) + '"', pp = '<span class="pday">P' + p + ' </span>', cls = "cell" + (c.date === now ? " today" : ""), b;
        if (c.shut) { h += '<div class="cell off"' + pos + '>' + pp + (g ? esc(gName(g)) : cell ? esc(cell.t) : "") + '</div>'; continue; }
        if (g) { r = r || {}; cls += r.closed ? " off" : " cl"; b = '<b>' + pp + esc(gName(g)) + '</b>' + esc(r.closed || r.other || (r.lesson ? lname(r.lesson) : "Spare")) + (r.missed ? ' <span class="tag miss">Not taught</span>' : ""); }
        else if (cell) b = '<b>' + pp + esc(cell.t) + '</b>'; else { cls += " mt"; b = pp + "Free"; }
        h += '<button type="button" class="' + cls + '"' + pos + ' data-slot="' + key + '">' + b + (s.n ? '<small>✎ ' + esc(s.n.length > 60 ? s.n.slice(0, 60) + "…" : s.n) + '</small>' : "") + '</button>';
      }
    });
    return h + '</div></div><p class="tiny">Tap any period to add a note, mark a lesson as not taught or change what it covers.</p>';
  }

  function vClasses() {
    var gs = active().slice(); mine().forEach(function (g) { if (gs.indexOf(g) < 0 && lessonsAny(g)) gs.push(g); });
    if (!gs.length) return '<div class="box"><p class="none">No classes with a scheme of work yet.</p></div>';
    var g = gs.find(function (x) { return x.id === CLS; }) || gs[0], ref = C.week(WEEK), y = ref.y, t = TERM || ref.t, now = today();
    var ls0 = lessonsFor(g, t), pl = planOf(g, y, t), h = '<div class="pal" aria-label="Class">' + gs.map(function (x) { return '<button type="button" data-cls="' + x.id + '" aria-pressed="' + (x === g) + '">' + esc(gName(x)) + '</button>'; }).join("") + '</div><div class="pal" aria-label="Term">';
    for (var n = 1; n <= 6; n++) h += '<button type="button" data-term="' + n + '" aria-pressed="' + (n === t) + '">Term ' + n + '</button>';
    h += '</div><div class="head"><div><h1>' + esc(gName(g)) + ', Term ' + t + '</h1><p>' + y + ' to ' + (y + 1) + ' · ' + ls0.length + ' lessons planned' + (pl.dated ? ', ' + pl.rows.filter(function (r) { return !r.closed; }).length + ' on your timetable' : "") + '</p></div></div>';
    if (!ls0.length) return h + '<div class="box"><p class="none">The scheme of work has nothing for this class in Term ' + t + ' yet.</p></div>';
    if (!pl.dated) h += '<div class="ask"><span>This class isn\'t on your timetable yet, so lessons are shown by week only.</span><button type="button" class="sb main" data-go="tt">Fill in timetable</button></div>';
    if (pl.left.length) h += '<div class="ask"><span><b>' + pl.left.length + (pl.left.length === 1 ? " lesson doesn't" : " lessons don't") + ' fit in Term ' + t + ':</b> ' + pl.left.map(function (l) { return esc(l.focus); }).join("; ") + '.</span></div>';
    h += '<div class="box scroll"><table><thead><tr><th>Week</th><th>Date</th><th>Lesson</th><th><span class="sr">Change</span></th></tr></thead><tbody>' + pl.rows.map(function (r) {
      var l = r.lesson, miss = l && l.kind === "lesson" && !r.missed ? parts(g, l) : [];
      return '<tr class="' + ((r.date || K.add(r.mon, 4)) < now ? "past" : "") + '"><td>' + r.wk + '</td><td style="white-space:nowrap">' + (r.date ? K.nice(r.date) + ", P" + r.p : "Week of " + K.nice(r.mon)) + '</td><td><b>' + (r.closed ? "No lesson: " + esc(r.closed) : r.other ? esc(r.other) : l ? esc(lname(l)) : "Spare") + '</b>' + (r.missed ? ' <span class="tag miss">Not taught</span>' : "") + (miss.length ? ' <span class="tag">To make: ' + miss.join(", ") + '</span>' : "") + (r.slot && r.slot.n ? '<div class="note">' + esc(r.slot.n) + '</div>' : "") + '</td><td>' + (r.key && !r.closed ? '<button type="button" class="sb" data-slot="' + r.key + '">Edit</button>' : "") + '</td></tr>';
    }).join("") + '</tbody></table></div>';
    return h;
  }
  function lessonsAny(g) { for (var t = 1; t <= 6; t++) if (lessonsFor(g, t).length) return true; return false; }
  function parts(g, l) { return [["prep", "prep"], ["ws", "worksheet"], ["pw", "PW"]].filter(function (x) { return !built(g, l, x[0]); }).map(function (x) { return x[1]; }).concat(deck(l) ? [] : ["board"]); }

  function vTodo() {
    var now = today(), auto = routine(now), mineJ = own(), open = auto.filter(function (j) { return !j.on; }).concat(mineJ.filter(function (t) { return !t.done; })).sort(byDate);
    var done = auto.filter(function (j) { return j.on; }).concat(mineJ.filter(function (t) { return t.done; })), h = '<div class="head"><div><h1>To do</h1><p>Your own jobs, plus preps to share and homework to set over the next three school weeks. Ticking a prep or homework also switches it on for that class.</p></div></div>';
    h += '<div class="box">' + (open.map(function (j) { return jobRow(j, now); }).join("") || '<p class="none">Nothing to do.</p>') + '</div>';
    // Lessons still to make, from now to the end of next term, soonest first. Classes doing the same lesson share a line
    var make = {}, wk = C.week(now) || C.week(C.nextDay(now) || now);
    if (wk) {
      var ti = C.terms.indexOf(wk.term);
      active().filter(function (g) { return g.course !== "ks3"; }).forEach(function (g) {
        C.terms.slice(ti, ti + 2).forEach(function (T) {
          if (T.y !== wk.y) return;
          planOf(g, T.y, T.t).rows.forEach(function (r) {
            var l = r.lesson, d = r.date || r.mon; if (!l || r.missed || l.kind !== "lesson" || (r.date || K.add(r.mon, 4)) < now) return;
            var m = parts(g, l); if (!m.length) return;
            var x = make[l.id] = make[l.id] || { d: d, l: l, m: m, g: [] }; x.g.push(gName(g)); if (d < x.d) x.d = d;
          });
        });
      });
    }
    var ms = Object.keys(make).map(function (k) { return make[k]; }).sort(byDate), some = MAKEALL ? ms : ms.slice(0, 6);
    h += '<div class="box"><h2>Lessons still to make</h2>' + (some.map(function (x) { return '<div class="td"><div class="x"><b>' + esc(x.l.focus) + '</b><span>' + K.nice(x.d) + ' · ' + esc(x.g.join(", ")) + ' · needs ' + x.m.join(", ") + '</span></div></div>'; }).join("") || '<p class="none">Everything up to the end of next term is made.</p>') + (ms.length > some.length ? '<button type="button" class="sb" data-makeall>Show all ' + ms.length + '</button>' : "") + '</div>';
    if (done.length) h += '<details class="box"><summary><b>Done (' + done.length + ')</b></summary>' + done.map(function (j) { return jobRow(j, now); }).join("") + '</details>';
    return h;
  }

  function vDates() {
    var now = today(), up = C.events.filter(function (e) { return (e.e || e.d) >= now; }), old = C.events.filter(function (e) { return (e.e || e.d) < now; }), m = "";
    var h = '<div class="head"><div><h1>Dates</h1><p>Type a date in the box at the top, or paste a whole list.</p></div><div class="acts"><button type="button" class="sb" data-paste>Paste a list</button><button type="button" class="sb main" data-newev>Add a date</button></div></div><div class="box">' +
      (up.map(function (e) { var k = K.MONTHS[+e.d.slice(5, 7) - 1] + " " + e.d.slice(0, 4), x = k !== m ? '<h2 style="margin-top:12px">' + k + '</h2>' : ""; m = k; return x + evRow(e); }).join("") || '<p class="none">No dates added yet.</p>') + '</div>';
    if (old.length) h += '<details class="box"><summary><b>Past dates (' + old.length + ')</b></summary>' + old.map(evRow).join("") + '</details>';
    Object.keys(K.KENT).forEach(function (y) {
      var ed = !!P.set["terms-" + y];
      h += '<details class="box"' + (+y === K.schoolYear(now) ? " open" : "") + '><summary><b>Term dates ' + y + ' to ' + (+y + 1) + '</b></summary><p class="tiny">' + (ed ? "You have changed these." : "Kent County Council's dates.") + ' If the school differs, change a date here and every lesson moves to match. Kent leaves INSET days to each school, so add those above.</p><div class="scroll"><table><thead><tr><th>Term</th><th>First day</th><th>Last day</th></tr></thead><tbody>' +
        K.termDates(P, y).map(function (r, i) { return '<tr><td>' + (i + 1) + '</td><td><input type="date" data-td="' + y + '|' + i + '|0" aria-label="Term ' + (i + 1) + ' first day" value="' + r[0] + '"></td><td><input type="date" data-td="' + y + '|' + i + '|1" aria-label="Term ' + (i + 1) + ' last day" value="' + r[1] + '"></td></tr>'; }).join("") + '</tbody></table></div>' + (ed ? '<button type="button" class="sb" style="margin-top:10px" data-kent="' + y + '">Go back to Kent\'s dates</button>' : "") + '</details>';
    });
    return h;
  }

  function vTT() {
    var h = '<div class="head"><div><h1>Timetable</h1><p>Pick a class or a label, then tap each period it goes in. Tap again to clear it.</p></div></div>' + abAsk(C.week(WEEK));
    var opts = mine().map(function (g) { return ["g", g.id, gName(g)]; });
    if (OTHERS) D.groups.forEach(function (g) { if (g.teacher_id !== TID) opts.push(["g", g.id, gName(g)]); });
    var labels = ["Form", "PPA", "Duty", "CCF", "Meeting"];
    Object.keys(P.tt).forEach(function (k) { var t = P.tt[k].t; if (t && labels.indexOf(t) < 0) labels.push(t); });
    if (PAINT && PAINT[0] === "t" && labels.indexOf(PAINT[1]) < 0) labels.push(PAINT[1]);
    var btn = function (o) { return '<button type="button" data-paint="' + esc(o[0] + "|" + o[1]) + '" aria-pressed="' + !!(PAINT && PAINT[0] === o[0] && PAINT[1] === o[1]) + '">' + esc(o[2]) + '</button>'; };
    h += '<div class="pal" aria-label="Classes">' + opts.map(btn).join("") + (OTHERS ? "" : '<button type="button" data-others style="border-style:dashed">Other teachers\' classes</button>') + '</div><div class="pal" aria-label="Labels">' + labels.map(function (l) { return btn(["t", l, l]); }).join("") + '<button type="button" data-label style="border-style:dashed">+ New label</button>' + btn(["x", "", "Clear"]) + '</div>';
    ["A", "B"].forEach(function (w) {
      h += '<div class="box ttg"><div class="head" style="margin-bottom:8px"><h2 style="margin:0">Week ' + w + '</h2><button type="button" class="sb" data-copyweek="' + w + '">Copy to Week ' + (w === "A" ? "B" : "A") + '</button></div><div class="grid"><div></div>' + K.DAYS.map(function (d) { return '<div class="h">' + d.slice(0, 3) + '</div>'; }).join("");
      for (var p = 1; p <= 5; p++) { h += '<div class="h">' + p + '</div>'; for (var d = 1; d <= 5; d++) { var k = w + "-" + d + "-" + p, c = P.tt[k], g = c && c.g && gById(c.g); h += '<button type="button" class="cell ' + (g ? "cl" : c ? "" : "mt") + '" data-tt="' + k + '" aria-label="Week ' + w + ' ' + K.DAYS[d - 1] + ' period ' + p + ': ' + esc(g ? gName(g) : c ? c.t : "empty") + '">' + (g ? "<b>" + esc(gName(g)) + "</b>" : c ? "<b>" + esc(c.t || "?") + "</b>" : "") + '</button>'; } }
      h += '</div></div>';
    });
    var t = P.set.times || [];
    return h + '<div class="box"><h2>Period start times</h2><p class="tiny" style="margin:0 0 8px">Optional. They show beside each period in the Day view.</p><div class="acts">' + [1, 2, 3, 4, 5].map(function (n) { return '<label>P' + n + ' <input type="time" data-time="' + n + '" value="' + esc(t[n - 1] || "") + '" style="font-size:15px;padding:6px;border:1px solid var(--field);border-radius:8px"></label>'; }).join("") + '</div></div>';
  }

  function draw() {
    if (!P) return;
    $("views").innerHTML = VIEWS.map(function (v) { return '<button type="button" role="tab" data-go="' + v[0] + '" aria-selected="' + (VIEW === v[0]) + '">' + v[1] + '</button>'; }).join("");
    $("view").innerHTML = { day: vDay, week: vWeek, classes: vClasses, todo: vTodo, dates: vDates, tt: vTT }[VIEW]();
  }

  // ---------- Quick add ----------
  function pGroups() { return D.groups.map(function (g) { var p = paper(g); return { id: g.id, alt: p ? [g.year + g.name[0] + " ?(?:paper |p)" + p, g.year + g.name] : [g.year + g.name], mine: g.teacher_id === TID }; }); }
  function read(t) {
    var r = K.parse(t, today(), pGroups());
    // "12A" on its own means this teacher's 12A paper
    if (r && !r.g) { var m = /(^|[^A-Za-z0-9])(1[23][A-Z])(?![A-Za-z0-9])/i.exec(t), g = m && mine().find(function (x) { return paper(x) && (x.year + x.name[0]).toLowerCase() === m[2].toLowerCase(); }); if (g) r.g = g.id; }
    return r;
  }
  function kindOpts(k) { return '<option value="todo"' + (k === "todo" ? " selected" : "") + '>Job to do</option>' + typeOpts(k); }
  function typeOpts(k) { return Object.keys(TYPES).map(function (x) { return '<option value="' + x + '"' + (x === k ? " selected" : "") + '>' + TYPES[x] + '</option>'; }).join(""); }
  function groupOpts(id, all) {
    var gs = mine().concat(D.groups.filter(function (g) { return g.teacher_id !== TID; }));
    return '<option value="">' + all + '</option>' + gs.map(function (g) { return '<option value="' + g.id + '"' + (g.id === id ? " selected" : "") + '>' + esc(gName(g)) + '</option>'; }).join("");
  }
  function preview() {
    if (!ADD) { $("pv").innerHTML = ""; return; }
    var a = ADD, bad = a.kind !== "todo" && !a.d;
    $("pv").innerHTML = '<div class="pv"><b>' + esc(a.title) + (a.d ? " · " + K.nice(a.d, true) + (a.e ? " to " + K.nice(a.e, true) : "") : " · no date") + '</b><select id="a-kind" aria-label="What it is">' + kindOpts(a.kind) + '</select><input type="date" id="a-d" aria-label="Date" value="' + (a.d || "") + '">' +
      (a.kind !== "todo" ? '<select id="a-g" aria-label="Class">' + groupOpts(a.g, "Everyone") + '</select><label class="swl"><input type="checkbox" id="a-off"' + (a.off ? " checked" : "") + '> No lessons</label>' : "") + (bad ? '<span class="late" style="color:var(--bad);font-weight:700">Choose a date</span>' : "") + '</div>';
  }
  function change(a) {
    if (a.kind === "todo") return { kind: "todo", key: uid(), val: { title: a.title, d: a.d || null } };
    var v = { type: a.kind, title: a.title, d: a.d }; if (a.e && a.e > a.d) v.e = a.e; if (a.g) v.g = a.g; if (a.off) v.off = true;
    return { kind: "event", key: uid(), val: v };
  }
  $("q").addEventListener("input", function () { ADD = read(this.value); preview(); });
  $("q").addEventListener("paste", function (e) {
    var t = (e.clipboardData || window.clipboardData).getData("text"); if (!/\S[\s\S]*\n\s*\S/.test(t)) return;
    e.preventDefault(); pasteBox(t);
  });
  $("pv").addEventListener("change", function (e) {
    if (e.target.id === "a-kind") { ADD.kind = e.target.value; ADD.off = ADD.kind === "inset"; } else if (e.target.id === "a-d") { ADD.d = e.target.value || null; ADD.e = null; } else if (e.target.id === "a-g") ADD.g = e.target.value || null; else if (e.target.id === "a-off") ADD.off = e.target.checked;
    preview();
  });
  $("f-add").addEventListener("submit", function (e) {
    e.preventDefault(); if (!ADD) { $("q").focus(); return; }
    if (ADD.kind !== "todo" && !ADD.d) { $("a-d").focus(); return; }
    var a = ADD; ADD = null; $("q").value = ""; preview();
    save([change(a)], (a.kind === "todo" ? "Job added" : "Date added") + (a.d ? " for " + K.nice(a.d) : ""));
  });

  // ---------- Dialogs ----------
  var dlg = $("dlg"), onSave = null;
  function open(html, fn) { dlg.innerHTML = '<form method="dialog">' + html + '</form>'; onSave = fn; dlg.showModal(); }
  function foot(del) { return '<p class="err" id="d-err" role="alert"></p><div class="foot"><button type="submit" class="sb main" value="ok">Save</button><button type="button" class="sb" data-x>Cancel</button>' + (del ? '<button type="button" class="sb bad" data-del>Delete</button>' : "") + '</div>'; }
  dlg.addEventListener("submit", function (e) { e.preventDefault(); var err = onSave && onSave(); if (err) $("d-err").textContent = err; else dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.closest("[data-x]")) dlg.close(); });

  function slotBox(key) {
    var date = key.slice(0, 10), p = +key.slice(11), w = C.week(date), cell = P.tt[C.ab(w.mon) + "-" + K.dow(date) + "-" + p], g = cell && cell.g && gById(cell.g), s = P.slot[key] || {}, h;
    h = '<h2>' + esc(g ? gName(g) : cell ? cell.t : "Free period") + '</h2><p class="tiny" style="margin:0">' + K.nice(date, true) + ', period ' + p + '</p>';
    if (g) {
      var ls1 = lessonsFor(g, w.t), r = rowAt(date, p, g.id) || {};
      h += '<label for="s-l">What this lesson covers</label><select id="s-l"><option value="">Next in the plan' + (!s.l && !s.t && r.lesson ? ": " + esc(r.lesson.focus) : "") + '</option><option value="*"' + (s.t ? " selected" : "") + '>Something else</option>' + (ls1.length ? '<optgroup label="Go to a lesson and carry on from there">' + ls1.map(function (l) { return '<option value="' + esc(l.id) + '"' + (s.l === l.id ? " selected" : "") + '>' + esc(lname(l)) + '</option>'; }).join("") + '</optgroup>' : "") + '</select>' +
        '<div id="s-tw"' + (s.t ? "" : ' class="hidden"') + '><label for="s-t">Instead of the planned lesson</label><input type="text" id="s-t" maxlength="120" value="' + esc(s.t || "") + '" placeholder="e.g. Test, revision, cover work"><p class="tiny">The planned lesson moves to the next slot.</p></div>' +
        '<label class="ck"><input type="checkbox" id="s-m"' + (s.m ? " checked" : "") + '> Not taught. Move this lesson and the rest along by one</label>';
    }
    h += '<label for="s-n">Note</label><textarea id="s-n" rows="4" maxlength="2000">' + esc(s.n || "") + '</textarea><p class="tiny">Keep student names out of notes.</p>' + foot();
    open(h, function () {
      var v = {}, n = $("s-n").value.trim(); if (n) v.n = n;
      if (g) {
        var l = $("s-l").value, t = $("s-t").value.trim();
        if (l === "*") { if (!t) return "Say what the lesson covers instead."; v.t = t; } else if (l) v.l = l;
        if ($("s-m").checked && !v.t) v.m = 1;
      }
      save([{ kind: "slot", key: key, val: Object.keys(v).length ? v : null }], v.m ? "Lessons moved along" : "Saved");
    });
    if (g) $("s-l").addEventListener("change", function () { $("s-tw").classList.toggle("hidden", this.value !== "*"); if (this.value === "*") $("s-t").focus(); });
  }
  function evBox(id) {
    var e = id ? P.event[id] : { type: "other", title: "", d: "" };
    open('<h2>' + (id ? "Edit date" : "Add a date") + '</h2><label for="e-t">Title</label><input type="text" id="e-t" maxlength="200" value="' + esc(e.title) + '"><label for="e-k">Type</label><select id="e-k">' + typeOpts(e.type) + '</select><div class="two"><div><label for="e-d">First day</label><input type="date" id="e-d" value="' + (e.d || "") + '"></div><div><label for="e-e">Last day (optional)</label><input type="date" id="e-e" value="' + (e.e || "") + '"></div></div><label for="e-g">Who it affects</label><select id="e-g">' + groupOpts(e.g, "Everyone") + '</select><label class="ck"><input type="checkbox" id="e-o"' + (e.off ? " checked" : "") + '> No lessons. Planned lessons move to the next slot</label><label for="e-n">Note</label><textarea id="e-n" rows="3" maxlength="2000">' + esc(e.note || "") + '</textarea>' + foot(id), function () {
      var v = { type: $("e-k").value, title: $("e-t").value.trim(), d: $("e-d").value }, x = $("e-e").value;
      if (!v.title) return "Add a title."; if (!v.d) return "Choose the first day."; if (x && x < v.d) return "The last day is before the first day.";
      if (x && x > v.d) v.e = x; if ($("e-g").value) v.g = $("e-g").value; if ($("e-o").checked) v.off = true; if ($("e-n").value.trim()) v.note = $("e-n").value.trim();
      save([{ kind: "event", key: id || uid(), val: v }], "Saved");
    });
    if (id) dlg.querySelector("[data-del]").onclick = function () { dlg.close(); save([{ kind: "event", key: id, val: null }], "Date deleted"); };
  }
  function jobBox(id) {
    var t = P.todo[id];
    open('<h2>Edit job</h2><label for="j-t">Job</label><input type="text" id="j-t" maxlength="200" value="' + esc(t.title) + '"><label for="j-d">Do it by (optional)</label><input type="date" id="j-d" value="' + (t.d || "") + '">' + foot(true), function () {
      var x = $("j-t").value.trim(); if (!x) return "Say what the job is.";
      save([{ kind: "todo", key: id, val: Object.assign({}, t, { title: x, d: $("j-d").value || null }) }], "Saved");
    });
    dlg.querySelector("[data-del]").onclick = function () { dlg.close(); save([{ kind: "todo", key: id, val: null }], "Job deleted"); };
  }
  function pasteBox(text) {
    var list = [];
    open('<h2>Paste a list</h2><p class="tiny" style="margin:0">One date or job on each line, such as lines copied from the school calendar.</p><label for="p-t">Your list</label><textarea id="p-t" rows="7">' + esc(text || "") + '</textarea><div id="p-v" style="margin-top:12px"></div>' + foot(), function () {
      var good = list.filter(function (x) { return x.use; }); if (!good.length) return "Nothing to add yet."; if (good.length > 300) return "Paste 300 lines or fewer at a time.";
      save(good.map(function (x) { return change(x.a); }), good.length + " added"); $("q").value = ""; ADD = null; preview();
    });
    dlg.querySelector("[value=ok]").textContent = "Add these";
    var show = function () {
      list = $("p-t").value.split(/\n/).map(read).filter(Boolean).map(function (a) { return { a: a, use: true }; });
      $("p-v").innerHTML = list.map(function (x, i) { return '<div class="td"><input type="checkbox" data-pi="' + i + '" checked aria-label="Add ' + esc(x.a.title) + '"><div class="x"><b>' + esc(x.a.title) + '</b><span>' + (x.a.d ? K.nice(x.a.d, true) + (x.a.e ? " to " + K.nice(x.a.e, true) : "") : "No date") + '</span></div><select data-pk="' + i + '" aria-label="Type" style="width:auto;max-width:150px;font-size:14px;padding:6px">' + kindOpts(x.a.kind) + '</select></div>'; }).join("");
    };
    $("p-t").addEventListener("input", show); show();
    $("p-v").addEventListener("change", function (e) {
      if (e.target.dataset.pi) list[+e.target.dataset.pi].use = e.target.checked;
      if (e.target.dataset.pk) { var x = list[+e.target.dataset.pk], k = e.target.value; if (k !== "todo" && !x.a.d) { toast("That line needs a date first"); e.target.value = "todo"; return; } x.a.kind = k; x.a.off = k === "inset"; }
    });
  }

  // ---------- Clicks ----------
  function mark(gid, kind, ref, on) {
    var has = sent(gid, kind, ref); if (has === on) return;
    var set = function (v) { D.sent = D.sent.filter(function (s) { return !(s.group_id === gid && s.kind === kind && s.ref === ref); }); if (v) D.sent.push({ group_id: gid, kind: kind, ref: ref, at: new Date().toISOString() }); draw(); };
    set(on);
    admin("mark", { group_id: gid, kind: kind, ref: ref, on: on }).then(function () { toast({ prep: on ? "Prep showing for " : "Prep hidden from ", ws: on ? "Worksheet open for " : "Worksheet closed for ", hw: on ? "Homework set for " : "Homework unset for " }[kind] + gName(gById(gid))); })
      .catch(function (e) { set(!on); if (e.message !== "auth") toast("Couldn't save that. Check your connection and try again."); });
  }
  document.addEventListener("click", function (e) {
    var el, v, hit = function (a) { return (el = e.target.closest("[data-" + a + "]")) && (v = el.getAttribute("data-" + a), true); };
    if (hit("go")) { VIEW = v; if (v === "day") DAY = DAY || C.nextDay(today()); try { history.replaceState(null, "", "#" + v); } catch (x) {} draw(); return; }
    if (hit("day")) { DAY = v === "0" ? start0() : C.nextDay(DAY, +v) || DAY; if (C.week(DAY)) WEEK = C.week(DAY).mon; draw(); return; }
    if (hit("wk")) { WEEK = v === "0" ? C.week(start0()).mon : C.weeks[C.weeks.indexOf(C.week(WEEK)) + +v].mon; draw(); return; }
    if (hit("ab")) { v = v.split("|"); save([{ kind: "set", key: "ab-" + C.week(v[0]).y, val: { mon: v[0], w: v[1] } }], "Week of " + K.nice(v[0]) + " is Week " + v[1]); return; }
    if (hit("cls")) { CLS = v; draw(); return; }
    if (hit("term")) { TERM = +v; draw(); return; }
    if (hit("slot")) { slotBox(v); return; }
    if (hit("ev")) { evBox(v); return; }
    if (hit("newev")) { evBox(null); return; }
    if (hit("paste")) { pasteBox(""); return; }
    if (hit("job")) { jobBox(v); return; }
    if (hit("makeall")) { MAKEALL = true; draw(); return; }
    if (hit("copy")) { var done = function () { toast("Link copied"); }; if (navigator.clipboard) navigator.clipboard.writeText(v).then(done, function () { prompt("Copy this:", v); }); else prompt("Copy this:", v); return; }
    if (hit("kent")) { save([{ kind: "set", key: "terms-" + v, val: null }], "Back to Kent's dates"); return; }
    if (hit("mark")) { v = v.split("|"); mark(v[0], v[1], v[2], el.getAttribute("aria-checked") !== "true"); return; }
    if (hit("k3")) {
      v = v.split("|"); var on = el.getAttribute("aria-checked") !== "true", flip = function (o) { D.switches = D.switches.filter(function (s) { return !(s.group_id === v[0] && s.item === v[1] && s.lesson === v[2]); }); if (o) D.switches.push({ group_id: v[0], item: v[1], lesson: v[2] }); draw(); };
      flip(on); admin("switch", { group_id: v[0], item: v[1], lesson: v[2], on: on }).then(function () { toast((on ? "Opened for " : "Closed for ") + gName(gById(v[0]))); }).catch(function (x) { flip(!on); if (x.message !== "auth") toast("Couldn't save that. Check your connection and try again."); }); return;
    }
    // Timetable
    if (hit("others")) { OTHERS = true; draw(); return; }
    if (hit("label")) { var t = (prompt("New label, e.g. Reading Mondays") || "").trim().slice(0, 40); if (t) { PAINT = ["t", t]; draw(); } return; }
    if (hit("paint")) { v = [v.slice(0, 1), v.slice(2)]; PAINT = PAINT && PAINT[0] === v[0] && PAINT[1] === v[1] ? null : v; draw(); return; }
    if (hit("tt")) {
      if (!PAINT) { toast("Pick a class or label first"); return; }
      var c = P.tt[v], same = c && (PAINT[0] === "g" ? c.g === PAINT[1] : c.t === PAINT[1]);
      if (PAINT[0] === "x" && !c) return;
      save([{ kind: "tt", key: v, val: same || PAINT[0] === "x" ? null : PAINT[0] === "g" ? { g: PAINT[1] } : { t: PAINT[1] } }]); var f = document.querySelector('[data-tt="' + v + '"]'); if (f) f.focus(); return;
    }
    if (hit("copyweek")) {
      var to = v === "A" ? "B" : "A", ch = [];
      if (Object.keys(P.tt).some(function (k) { return k[0] === to; }) && !confirm("Replace everything in Week " + to + "?")) return;
      for (var d = 1; d <= 5; d++) for (var p = 1; p <= 5; p++) { var k = "-" + d + "-" + p; if (P.tt[v + k] || P.tt[to + k]) ch.push({ kind: "tt", key: to + k, val: P.tt[v + k] || null }); }
      if (ch.length) save(ch, "Copied to Week " + to); return;
    }
  });
  document.addEventListener("change", function (e) {
    var x = e.target.dataset || {}, v;
    if (x.tick) { var t = Object.assign({}, P.todo[x.tick]); if (e.target.checked) t.done = today(); else delete t.done; save([{ kind: "todo", key: x.tick, val: t }], e.target.checked ? "Done" : "Back on the list"); }
    else if (x.auto) { v = x.auto.split("|"); mark(v[0], v[1], v[2], e.target.checked); }
    else if (x.time) { var ts = (P.set.times || ["", "", "", "", ""]).slice(); ts[+x.time - 1] = e.target.value; save([{ kind: "set", key: "times", val: ts }]); }
    else if (x.td) {
      v = x.td.split("|"); var all = JSON.parse(JSON.stringify(K.termDates(P, v[0]))); if (all[+v[1]][+v[2]] === e.target.value) return; all[+v[1]][+v[2]] = e.target.value;
      var bad = all.some(function (r, i) { return !r[0] || !r[1] || r[1] < r[0] || (i && r[0] <= all[i - 1][1]) || K.schoolYear(r[0]) !== +v[0]; });
      if (bad) { toast("Those term dates overlap or run backwards, so they weren't saved."); draw(); return; }
      save([{ kind: "set", key: "terms-" + v[0], val: JSON.stringify(all) === JSON.stringify(K.KENT[v[0]]) ? null : all }], "Term dates saved");
    }
  });
  $("who").addEventListener("change", function () { TID = this.value; ls("abity-planner-who", TID); PAINT = CLS = null; loadPlan().then(reset).catch(function () { toast("Couldn't load that planner."); }); });

  // ---------- Start ----------
  function start0() { var n = today(); return C.closed(n) === null || (K.dow(n) < 6 && C.term(n)) ? n : C.nextDay(n) || C.weeks[C.weeks.length - 1].mon; }
  function reset() { DAY = start0(); WEEK = C.week(DAY).mon; draw(); }
  function out(msg) { PW = null; try { sessionStorage.removeItem("abity-admin"); localStorage.removeItem("abity-staff"); } catch (e) {} $("app").classList.add("hidden"); $("who").classList.add("hidden"); $("login").classList.remove("hidden"); $("login-err").textContent = msg || ""; }
  function json(u) { return fetch(u).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); }
  function begin(r) {
    D = r; var h = (location.hash || "").slice(1); if (VIEWS.some(function (v) { return v[0] === h; })) VIEW = h;
    var ids = D.teachers.map(function (t) { return t.id; }), want = [ls("abity-planner-who"), ls("abity-admin-who")].find(function (x) { return x && ids.indexOf(x) >= 0; });
    TID = want || ids[0];
    $("who").innerHTML = D.teachers.map(function (t) { return '<option value="' + t.id + '"' + (t.id === TID ? " selected" : "") + '>' + esc(t.name) + "'s planner</option>"; }).join("");
    $("login").classList.add("hidden");
    return Promise.all([loadPlan(), admin("hw_list").then(function (x) { HW = x.homeworks || []; }).catch(function () {}),
      admin("board_list").then(function (b) { b.decks.forEach(function (d) { var m = /\(Y(\d+)(?: P\d)? T(\d+) L(\d+)\)\s*$/.exec(d.title || ""); if (m) DECKS[+m[1] + "-" + +m[2] + "-" + +m[3]] = d.title; }); }).catch(function () {})]
      .concat(["alevel", "gcse3", "gcse2"].map(function (c) { return json("/sow/" + c + ".json").then(function (j) { SOW[c] = j; }); }))).then(function () { $("app").classList.remove("hidden"); $("who").classList.remove("hidden"); reset(); });
  }
  $("f-login").addEventListener("submit", function (e) {
    e.preventDefault(); var b = this.querySelector("button"); b.disabled = true; PW = $("pw").value;
    Abity.rpc("site_admin", { p_pw: PW, p_action: "list" }).then(function (r) {
      if (!r.ok) { $("login-err").textContent = r.wait ? "Too many wrong tries. Wait 15 minutes." : "That password isn't right."; PW = null; return; }
      $("pw").value = "";
      return admin("remember").then(function (k) { PW = k.key; ls("abity-staff", PW); }).catch(function () {}).then(function () { return begin(r); });
    }).catch(function () { $("login-err").textContent = "Can't reach the server."; }).then(function () { b.disabled = false; });
  });
  try { PW = localStorage.getItem("abity-staff") || sessionStorage.getItem("abity-admin"); } catch (e) {}
  if (PW) Abity.rpc("site_admin", { p_pw: PW, p_action: "list" }).then(function (r) { if (r.ok) return begin(r); out(); }).catch(function (e) { if (e.message !== "auth") { $("login").classList.remove("hidden"); $("login-err").textContent = "Can't reach the server. Refresh to try again."; } });
  else out();
})();
