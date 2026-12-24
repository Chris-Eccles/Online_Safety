// The planner's working-out, with no page code: Kent term dates, Week A/B, matching lessons to timetable slots, and
// reading a typed line such as "Year 12 mocks 14-18 Jan". Tested by _tools/test_planner.js.
(function (root) {
  "use strict";
  // Kent County Council's determined term dates (first and last day of Terms 1 to 6), by the year each school year starts
  var KENT = {
    2026: [["2026-09-01", "2026-10-23"], ["2026-11-02", "2026-12-18"], ["2027-01-04", "2027-02-12"], ["2027-02-22", "2027-03-25"], ["2027-04-12", "2027-05-28"], ["2027-06-07", "2027-07-21"]],
    2027: [["2027-09-01", "2027-10-22"], ["2027-11-01", "2027-12-17"], ["2028-01-04", "2028-02-11"], ["2028-02-21", "2028-03-31"], ["2028-04-18", "2028-05-26"], ["2028-06-05", "2028-07-21"]]
  };
  var BANK = { "2027-05-03": "May Day bank holiday", "2028-05-01": "May Day bank holiday" };   // the ones inside a term
  var DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"];
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  function D(s) { return new Date(s + "T12:00:00Z"); }
  function iso(d) { return d.toISOString().slice(0, 10); }
  function add(s, n) { var d = D(s); d.setUTCDate(d.getUTCDate() + n); return iso(d); }
  function dow(s) { return D(s).getUTCDay() || 7; }              // Monday = 1
  function monday(s) { return add(s, 1 - dow(s)); }
  function schoolYear(s) { var y = +s.slice(0, 4); return +s.slice(5, 7) >= 8 ? y : y - 1; }
  function nice(s, year) { var d = D(s); return (DAYS[dow(s) - 1] || (dow(s) === 6 ? "Saturday" : "Sunday")).slice(0, 3) + " " + d.getUTCDate() + " " + MONTHS[d.getUTCMonth()].slice(0, 3) + (year ? " " + d.getUTCFullYear() : ""); }

  function termDates(P, y) { return (P.set["terms-" + y] || KENT[y] || null); }

  // Everything about the calendar for one teacher's planner. P = {tt, slot, event, todo, set}, each a map.
  function calendar(P) {
    var terms = [], weeks = [], byMon = {};
    Object.keys(KENT).map(Number).sort().forEach(function (y) {
      var i = 0;
      termDates(P, y).forEach(function (r, t) {
        var term = { y: y, t: t + 1, s: r[0], e: r[1] }; terms.push(term);
        for (var m = monday(r[0]), n = 1; m <= r[1]; m = add(m, 7)) {
          if (add(m, 4) < r[0]) continue;                          // starts at a weekend
          var w = { mon: m, y: y, t: t + 1, wk: n++, i: i++, term: term }; weeks.push(w); byMon[m] = w;
        }
      });
    });
    var events = Object.keys(P.event).map(function (k) { return Object.assign({ id: k }, P.event[k]); })
      .sort(function (a, b) { return a.d < b.d ? -1 : a.d > b.d ? 1 : 0; });
    var C = {
      terms: terms, weeks: weeks, events: events,
      week: function (s) { return byMon[monday(s)] || null; },
      term: function (s) { return terms.find(function (t) { return s >= t.s && s <= t.e; }) || null; },
      on: function (s) { return events.filter(function (e) { return e.d <= s && (e.e || e.d) >= s; }); },
      // Why there are no lessons that day (for everyone, or for one class), or null on an ordinary school day
      closed: function (s, gid) {
        if (dow(s) > 5) return "Weekend";
        if (!C.term(s)) return "School holiday";
        if (BANK[s]) return BANK[s];
        var ev = C.on(s).find(function (e) { return e.off && (!e.g || e.g === gid); });
        return ev ? ev.title : null;
      },
      abKnown: function (y) { return !!P.set["ab-" + y]; },
      ab: function (mon) {                                         // weeks alternate through the year, skipping holidays
        var w = byMon[mon]; if (!w) return null;
        var a = P.set["ab-" + w.y], base = a && byMon[a.mon] ? byMon[a.mon].i : 0, first = a ? a.w : "A";
        return Math.abs(w.i - base) % 2 ? (first === "A" ? "B" : "A") : first;
      },
      nextDay: function (s, dir) { for (var i = 0, d = s; i < 120; i++) { d = add(d, dir || 1); if (dow(d) < 6 && C.term(d)) return d; } return null; }
    };
    return C;
  }

  function hasSlots(P, gid) { return Object.keys(P.tt).some(function (k) { return P.tt[k].g === gid; }); }

  // One class's term: each timetabled lesson in date order, matched to the scheme of work in order.
  // A slot can be missed (the lesson moves to the next slot), used for something else (no lesson used up), or set to
  // start from a chosen lesson. With no timetable yet, lessons sit in their scheme-of-work week without a date.
  function plan(P, C, gid, y, t, lessons) {
    var weeks = C.weeks.filter(function (w) { return w.y === y && w.t === t; }), rows = [], i = 0;
    if (!hasSlots(P, gid)) {
      lessons.forEach(function (l, n) {
        var k = l.week || n + 1, w = weeks[k - 1];
        if (w) rows.push({ mon: w.mon, wk: w.wk, lesson: l }); else i++;
      });
      return { dated: false, rows: rows, left: lessons.filter(function (l, n) { return !weeks[(l.week || n + 1) - 1]; }) };
    }
    weeks.forEach(function (w) {
      var ab = C.ab(w.mon);
      for (var d = 1; d <= 5; d++) for (var p = 1; p <= 5; p++) {
        var cell = P.tt[ab + "-" + d + "-" + p];
        if (!cell || cell.g !== gid) continue;
        var date = add(w.mon, d - 1);
        if (date < w.term.s || date > w.term.e) continue;
        var key = date + "-" + p, s = P.slot[key] || {}, row = { mon: w.mon, wk: w.wk, date: date, p: p, key: key, slot: s, lesson: null };
        var shut = C.closed(date, gid);
        if (shut) { row.closed = shut; rows.push(row); continue; }
        if (s.l) { var at = lessons.findIndex(function (l) { return l.id === s.l; }); if (at >= 0) i = at; }
        if (s.t) row.other = s.t;
        else if (s.m) { row.missed = true; row.lesson = lessons[i] || null; }
        else if (i < lessons.length) row.lesson = lessons[i++];
        rows.push(row);
      }
    });
    return { dated: true, rows: rows, left: lessons.slice(i) };
  }

  // ---------- Reading a typed line ----------
  var MON = "jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?";
  var WD = "monday|tuesday|wednesday|thursday|friday|saturday|sunday|mon|tues?|wed|thur?s?|fri";
  function mk(d, m, y, today) {
    var Y = y ? (+y < 100 ? 2000 + +y : +y) : +today.slice(0, 4);
    var f = function (yy) { var s = yy + "-" + ("0" + m).slice(-2) + "-" + ("0" + d).slice(-2), dt = D(s); return isNaN(dt) || iso(dt) !== s ? null : s; };
    var s = f(Y); return s && !y && s < today ? f(Y + 1) : s;
  }
  function mon(s) { return MONTHS.findIndex(function (m) { return m.toLowerCase().slice(0, 3) === s.toLowerCase().slice(0, 3); }) + 1; }
  function findDates(text, today) {
    var m, a, b, th = "(?:st|nd|rd|th)?", to = "\\s*(?:-|–|—|to|until|till)\\s*", lead = "(?:\\b(?:on|by|due|from|before)\\s+)*(?:(?:" + WD + ")\\.?,?\\s+)?";
    var R = function (s) { return new RegExp(lead + s, "i"); };
    var yr = "(?:,?\\s+(20\\d\\d))?";
    // 14 Jan - 18 Jan, 14 Jan to 3 Feb
    if ((m = R("\\b(\\d{1,2})" + th + "\\s+(?:of\\s+)?(" + MON + ")\\b" + yr + to + "(?:(?:" + WD + ")\\s+)?(\\d{1,2})" + th + "\\s+(" + MON + ")\\b" + yr).exec(text))) {
      a = mk(m[1], mon(m[2]), m[3] || m[6], today); if (a && !m[3] && m[6] && mon(m[2]) > mon(m[5])) a = mk(m[1], mon(m[2]), +m[6] - 1, today);
      b = mk(m[4], mon(m[5]), m[6], a || today);
    } else if ((m = R("\\b(\\d{1,2})" + th + to + "(\\d{1,2})" + th + "\\s+(" + MON + ")\\b" + yr).exec(text))) {   // 14-18 Jan
      b = mk(m[2], mon(m[3]), m[4], today); a = b && mk(m[1], mon(m[3]), b.slice(0, 4), today);
    } else if ((m = R("\\b(\\d{1,2})[/.](\\d{1,2})(?:[/.](\\d{4}|\\d{2}))?" + to + "(\\d{1,2})[/.](\\d{1,2})(?:[/.](\\d{4}|\\d{2}))?(?!\\d)").exec(text))) {
      a = mk(m[1], m[2], m[3], today); b = mk(m[4], m[5], m[6], a || today);
    } else if ((m = R("\\b(\\d{1,2})" + th + "\\s+(?:of\\s+)?(" + MON + ")\\b" + yr).exec(text))) a = mk(m[1], mon(m[2]), m[3], today);
    else if ((m = R("\\b(" + MON + ")\\s+(\\d{1,2})" + th + "\\b(?!:)" + yr).exec(text))) a = mk(m[2], mon(m[1]), m[3], today);
    else if ((m = R("\\b(\\d{1,2})/(\\d{1,2})(?:/(\\d{4}|\\d{2}))?(?!\\d)").exec(text))) a = mk(m[1], m[2], m[3], today);
    else if ((m = /(?:\b(?:on|by|due|for)\s+)*\b(today|tomorrow)\b/i.exec(text))) a = m[1].toLowerCase() === "today" ? today : add(today, 1);
    else if ((m = new RegExp("(?:\\b(?:on|by|due)\\s+)*\\b(next\\s+|this\\s+)?(" + WD + ")\\b", "i").exec(text))) {
      var want = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"].indexOf(m[2].toLowerCase().slice(0, 3)) + 1;
      a = /next/i.test(m[1] || "") ? add(monday(today), 6 + want) : add(today, (want - dow(today) + 7) % 7);
    }
    if (!a) return null;
    return { d: a, e: b && b > a ? b : null, i: m.index, len: m[0].length };
  }
  var KINDS = [
    ["inset", /\b(inset|staff (?:development|training) day|school closed|closure)\b/i],
    ["exam", /\b(mocks?|exams?|assessments?|tests?|paper [12] exam)\b/i],
    ["trip", /\b(trip|visit|residential)\b/i],
    ["meeting", /\b(parents'?’?s? evening|open (?:evening|day|morning)|meeting|briefing|cpd|twilight)\b/i],
    ["deadline", /\b(reports? due|reports|data drop|deadline|grades? due|predicted grades)\b/i]
  ];
  // Returns { kind: "todo" or an event type, title, d, e, g, off } from a typed line. groups = [{id, label, alt}]
  function parse(text, today, groups) {
    text = String(text || "").replace(/\s+/g, " ").trim(); if (!text) return null;
    var f = findDates(text, today), title = text;
    if (f) title = (text.slice(0, f.i) + " " + text.slice(f.i + f.len));
    title = title.replace(/\s+/g, " ").replace(/^[\s:,;–—-]+|[\s:,;–—-]+$/g, "").replace(/\s+(on|by|due|from|for)$/i, "") || text;
    title = title.charAt(0).toUpperCase() + title.slice(1);
    var k = f && KINDS.find(function (x) { return x[1].test(text); });
    // "Mark the mocks by Friday" is a job, not an exam
    if (/^(mark|print|email|send|write|plan|make|book|check|finish|chase|call|ring|order|set|prepare|prep|upload|enter|sort|photocopy|buy|ask|give|hand|collect|update|do|complete|submit|remind|create|review|arrange)\b/i.test(text)) k = null;
    var g = (groups || []).find(function (x) { return x.alt.some(function (a) { return new RegExp("(^|[^A-Za-z0-9])" + a + "(?![A-Za-z0-9])", "i").test(text); }); });
    return { kind: k ? k[0] : "todo", title: title.slice(0, 200), d: f ? f.d : null, e: f && k ? f.e : null, g: g ? g.id : null, off: !!k && (k[0] === "inset") };
  }

  var api = { KENT: KENT, BANK: BANK, DAYS: DAYS, MONTHS: MONTHS, add: add, dow: dow, monday: monday, nice: nice, schoolYear: schoolYear, termDates: termDates, calendar: calendar, plan: plan, hasSlots: hasSlots, parse: parse };
  if (typeof module !== "undefined") module.exports = api; else root.Plan = api;
})(this);
