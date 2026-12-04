// CSharp runner for worksheets: compiles and runs real C# in the browser.
// window.CSharp.run(code, inputText) -> Promise<{ ok, output, errors[], runtimeError, timedOut, ms }>
(function () {
  "use strict";
  var BASE = "/cs/";
  var TIME_LIMIT = 8000;      // ms before a run is treated as an infinite loop
  var OUT_LIMIT = 40000;      // characters of output kept

  var worker = null, readyP = null, readyResolve = null, readyReject = null;
  var pending = {}, compiledCb = {}, nextId = 1, listeners = [];
  var COMPILE_LIMIT = 60000;  // generous: a slow laptop can take a while to compile the first time
  var state = "idle";         // idle | loading | ready | failed

  function setState(s, extra) { state = s; listeners.forEach(function (f) { try { f(s, extra); } catch (e) {} }); }

  function boot() {
    if (worker) return readyP;
    setState("loading", { loaded: 0, total: 0 });
    readyP = new Promise(function (res, rej) { readyResolve = res; readyReject = rej; });
    try {
      worker = new Worker(BASE + "csworker.js", { type: "module" });
    } catch (e) { setState("failed"); readyReject(e); return readyP; }
    worker.onmessage = function (e) {
      var m = e.data || {};
      if (m.type === "progress") setState("loading", { loaded: m.loaded, total: m.total });
      else if (m.type === "ready") { setState("ready"); readyResolve(); }
      else if (m.type === "fatal") { setState("failed"); readyReject(new Error(m.message)); }
      else if (m.type === "compiled" && compiledCb[m.id]) { compiledCb[m.id](); }
      else if (m.type === "result" && pending[m.id]) { var p = pending[m.id]; delete pending[m.id]; delete compiledCb[m.id]; p(m); }
    };
    worker.onerror = function () { if (state === "loading") { setState("failed"); readyReject(new Error("Could not start the C# runtime")); } };
    return readyP;
  }

  function restart() {
    if (worker) { try { worker.terminate(); } catch (e) {} }
    worker = null;
    Object.keys(pending).forEach(function (k) { pending[k]({ stopped: true }); delete pending[k]; });
    return boot();
  }

  // ---- source rewriting: route Console.* through a small compatibility class ----
  // Only rewrites outside strings, chars and comments, and never changes line numbers.
  function rewrite(src) {
    var out = "", i = 0, n = src.length;
    while (i < n) {
      var c = src[i], d = src[i + 1];
      if (c === "/" && d === "/") { var e = src.indexOf("\n", i); if (e < 0) e = n; out += src.slice(i, e); i = e; continue; }
      if (c === "/" && d === "*") { var e2 = src.indexOf("*/", i + 2); e2 = e2 < 0 ? n : e2 + 2; out += src.slice(i, e2); i = e2; continue; }
      if (c === '"' || ((c === "@" || c === "$") && (d === '"' || ((d === "@" || d === "$") && src[i + 2] === '"')))) {
        var j = i, verbatim = false;
        while (src[j] !== '"') { if (src[j] === "@") verbatim = true; j++; }
        j++;
        while (j < n) {
          if (verbatim) { if (src[j] === '"') { if (src[j + 1] === '"') { j += 2; continue; } j++; break; } j++; }
          else { if (src[j] === "\\") { j += 2; continue; } if (src[j] === '"' || src[j] === "\n") { j++; break; } j++; }
        }
        out += src.slice(i, j); i = j; continue;
      }
      if (c === "'") { var k = i + 1; while (k < n && src[k] !== "'" && src[k] !== "\n") { if (src[k] === "\\") k++; k++; } k++; out += src.slice(i, k); i = k; continue; }
      if (/[A-Za-z_]/.test(c) && (i === 0 || !/[A-Za-z0-9_.]/.test(src[i - 1]))) {
        var m = /^(?:System\s*\.\s*)?Console\b/.exec(src.slice(i, i + 40));
        if (m && !/[A-Za-z0-9_]/.test(src[i + m[0].length] || "")) { out += "__Con"; i += m[0].length; continue; }
        var w = /^[A-Za-z_][A-Za-z0-9_]*/.exec(src.slice(i))[0]; out += w; i += w.length; continue;
      }
      out += c; i++;
    }
    return out;
  }

  var IMPLICIT = "global using System; global using System.Collections.Generic; global using System.Linq; global using System.Text; ";

  function csString(s) { return '@"' + String(s).replace(/"/g, '""') + '"'; }

  function shim(inputLines, echo) {
    return "\n#line hidden\n" +
      "static class __Con {\n" +
      " static readonly string[] __in = new string[] {" + inputLines.map(csString).join(",") + "};\n" +
      " static int __i, __n;\n" +
      " static void __W(string s) { if (s == null) return; __n += s.Length; if (__n > " + OUT_LIMIT + ") throw new System.Exception(\"__TOOMUCH__\"); System.Console.Out.Write(s); }\n" +
      " static string __S(object v) { return v == null ? \"\" : (v is bool b ? (b ? \"True\" : \"False\") : v.ToString()); }\n" +
      " public static void Write(object v) { __W(__S(v)); }\n" +
      " public static void Write(string f, params object[] a) { __W(a == null || a.Length == 0 ? f : string.Format(f, a)); }\n" +
      " public static void WriteLine() { __W(\"\\n\"); }\n" +
      " public static void WriteLine(object v) { __W(__S(v) + \"\\n\"); }\n" +
      " public static void WriteLine(string f, params object[] a) { __W((a == null || a.Length == 0 ? f : string.Format(f, a)) + \"\\n\"); }\n" +
      " public static string ReadLine() { if (__i >= __in.Length) throw new System.Exception(\"__NOINPUT__\"); var s = __in[__i++]; " + (echo ? "__W(s + \"\\n\"); " : "") + "return s; }\n" +
      " public static int Read() { var s = ReadLine(); return s.Length > 0 ? s[0] : 10; }\n" +
      " public static __Key ReadKey(bool intercept = false) { return new __Key(); }\n" +
      " public static void Clear() {} public static void ResetColor() {} public static void Beep() {}\n" +
      " public static void SetCursorPosition(int l, int t) {}\n" +
      " public static ConsoleColor ForegroundColor { get; set; }\n" +
      " public static ConsoleColor BackgroundColor { get; set; }\n" +
      " public static string Title { get; set; }\n" +
      " public static bool CursorVisible { get; set; }\n" +
      " public static System.IO.TextWriter Out { get { return System.Console.Out; } }\n" +
      "}\n" +
      "struct __Key { public char KeyChar { get { return '\\n'; } } }\n" +
      "enum ConsoleColor { Black, DarkBlue, DarkGreen, DarkCyan, DarkRed, DarkMagenta, DarkYellow, Gray, DarkGray, Blue, Green, Cyan, Red, Magenta, Yellow, White }\n" +
      "static class __LinqExtra {\n" +
      " public static int Sum(this System.Collections.Generic.IEnumerable<int> s) { int t = 0; foreach (var x in s) t += x; return t; }\n" +
      " public static long Sum(this System.Collections.Generic.IEnumerable<long> s) { long t = 0; foreach (var x in s) t += x; return t; }\n" +
      " public static double Sum(this System.Collections.Generic.IEnumerable<double> s) { double t = 0; foreach (var x in s) t += x; return t; }\n" +
      " public static decimal Sum(this System.Collections.Generic.IEnumerable<decimal> s) { decimal t = 0; foreach (var x in s) t += x; return t; }\n" +
      " public static double Average(this System.Collections.Generic.IEnumerable<int> s) { long t = 0; int c = 0; foreach (var x in s) { t += x; c++; } if (c == 0) throw new System.InvalidOperationException(\"Sequence contains no elements\"); return (double)t / c; }\n" +
      " public static double Average(this System.Collections.Generic.IEnumerable<double> s) { double t = 0; int c = 0; foreach (var x in s) { t += x; c++; } if (c == 0) throw new System.InvalidOperationException(\"Sequence contains no elements\"); return t / c; }\n" +
      "}\n";
  }

  // Trimmed runtime gives resource keys instead of messages; translate the common ones.
  var EXC = {
    DivideByZeroException: "Attempted to divide by zero.",
    IndexOutOfRangeException: "Index was outside the bounds of the array.",
    ArgumentOutOfRangeException: "Index was out of range. It must be non-negative and less than the size of the collection.",
    NullReferenceException: "Object reference not set to an instance of an object (something is null).",
    FormatException: "The input string was not in a correct format (e.g. letters given where a number was expected).",
    OverflowException: "The value was too large or too small for that type.",
    InvalidCastException: "That conversion is not allowed.",
    KeyNotFoundException: "The given key was not present in the dictionary.",
    InvalidOperationException: "Operation is not valid (e.g. the collection was empty or was changed while looping).",
    StackOverflowException: "Stack overflow (probably recursion that never stops).",
    ArgumentNullException: "A value that cannot be null was null.",
    ArgumentException: "An argument was not valid."
  };

  function explainRuntime(err) {
    if (!err) return null;
    if (/__NOINPUT__/.test(err)) return "Your program asked for more input than you gave. Add another line in the Input box (one line per ReadLine).";
    if (/__TOOMUCH__/.test(err)) return "Your program printed too much output and was stopped. Check your loops.";
    var re = /^(?:\s*--->\s*)?System\.(?:[A-Za-z]+\.)*([A-Za-z]*Exception)(?::[ \t]*([^\n]*))?$/gm, mm, last = null;
    while ((mm = re.exec(err))) { if (mm[1] !== "TargetInvocationException") last = mm; }
    if (!last) { var ue = /^System\.Exception: (.*)$/m.exec(err); if (ue) return "Runtime error: " + ue[1]; }
    if (!last) return "Runtime error: " + err.split("\n")[0];
    var msg = last[2] && !/^[A-Z][A-Za-z]+_[A-Za-z_]+(,|$)/.test(last[2].trim()) ? last[2].trim() : (EXC[last[1]] || "");
    return "Runtime error: " + (last[1] === "Exception" ? "" : last[1] + (msg ? " - " : "")) + msg;
  }

  function lineOf(d, code) {
    var loc = d.location || {};
    var start = typeof loc.start === "number" ? loc.start : null;
    if (start == null) return null;
    var before = code.slice(0, start);
    return { line: before.split("\n").length, col: start - before.lastIndexOf("\n") };
  }

  function run(code, inputText, opts) {
    opts = opts || {};
    code = String(code || "");
    var inputs = String(inputText || "").replace(/\r/g, "").split("\n");
    if (inputs.length && inputs[inputs.length - 1] === "") inputs.pop();
    var userCode = rewrite(code)
      .replace(/\b(static\s+(?:async\s+)?(?:void|int|Task(?:\s*<\s*int\s*>)?)\s+Main\s*)\(\s*\)/, "$1(string[] __args)");
    // Implicit usings like a Visual Studio console app; kept on line 1 so line numbers don't move.
    var full = IMPLICIT + userCode + shim(inputs, opts.echo !== false);
    var t0 = performance.now();
    return boot().then(function () {
      return new Promise(function (resolve) {
        var id = nextId++;
        // The infinite-loop timer starts once the code has compiled
        var timer = setTimeout(function () {
          if (pending[id]) { delete pending[id]; delete compiledCb[id]; restart(); resolve({ timedOut: true, slowCompile: true }); }
        }, COMPILE_LIMIT);
        compiledCb[id] = function () {
          clearTimeout(timer);
          timer = setTimeout(function () {
            if (pending[id]) { delete pending[id]; delete compiledCb[id]; restart(); resolve({ timedOut: true }); }
          }, TIME_LIMIT);
        };
        pending[id] = function (m) { clearTimeout(timer); resolve(m); };
        worker.postMessage({ type: "run", id: id, code: full });
      });
    }).then(function (m) {
      var ms = Math.round(performance.now() - t0);
      if (m.timedOut && m.slowCompile) return { ok: false, timedOut: true, output: "", errors: [], runtimeError: "C# took too long to compile on this device. Press Run again (it is quicker the second time).", ms: ms };
      if (m.timedOut) return { ok: false, timedOut: true, output: "", errors: [], runtimeError: "Your program ran for more than " + (TIME_LIMIT / 1000) + " seconds and was stopped. Check for a loop that never ends.", ms: ms };
      if (m.stopped) return { ok: false, stopped: true, output: "", errors: [], runtimeError: "Stopped.", ms: ms };
      if (m.error) return { ok: false, output: "", errors: [], runtimeError: "Something went wrong running the code: " + m.error, ms: ms };
      var r = m.result || {};
      var diags = (r.diagnostics || []).filter(function (d) { var s = String(d.severity || d.Severity || "Error"); return /error|3/i.test(s); });
      var userLines = code.split("\n").length;
      var errors = diags.map(function (d) {
        var p = lineOf(d, full);
        return { id: d.id || d.Id || "", message: String(d.message || d.Message || "").replace(/__Con\b/g, "Console").replace(/__LinqExtra\b/g, "Enumerable"), line: p && p.line <= userLines ? p.line : null, col: p ? p.col : null };
      }).sort(function (x, y) { return (x.line || 1e9) - (y.line || 1e9) || (x.col || 0) - (y.col || 0); });
      if (!r.success || errors.length) return { ok: false, output: "", errors: errors, runtimeError: null, ms: ms };
      var rt = explainRuntime(r.stdErr);
      return { ok: !r.stdErr, output: r.stdOut || "", errors: [], runtimeError: rt ? rt.replace(/__Con\b/g, "Console") : rt, ms: ms };
    });
  }

  window.CSharp = {
    boot: boot,
    run: run,
    stop: function () { if (Object.keys(pending).length) restart(); },
    onState: function (f) { listeners.push(f); f(state); },
    get state() { return state; },
    _rewrite: rewrite
  };
})();
