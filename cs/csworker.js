// Runs the C# compiler (Roslyn on .NET WebAssembly) off the main thread,
// so a student's infinite loop can be stopped by terminating this worker.
import { initializeWasmSharpModule } from "./initializeWasmSharpModule.js";
import { Compilation } from "./Compilation.js";

const WARM_UP = "using System;\nclass Program\n{\n    static void Main(string[] args)\n    {\n        int total = 0;\n        for (int i = 0; i < 3; i++) total += i;\n        Console.WriteLine(\"ready \" + total);\n    }\n}";

let interop = null;
const ready = initializeWasmSharpModule({}, {
  onDownloadResourceProgress: (loaded, total) => postMessage({ type: "progress", loaded, total })
}).then(async i => {
  interop = i;
  // Compile and run a tiny program once, so the student's first Run is quick
  try { await Compilation.create(WARM_UP, interop).run(); } catch (e) { /* not fatal */ }
  postMessage({ type: "ready" });
}).catch(e => postMessage({ type: "fatal", message: String((e && e.message) || e) }));

self.onmessage = async e => {
  const m = e.data || {};
  if (m.type !== "run" || typeof m.code !== "string") return;
  try {
    await ready;
    if (!interop) throw new Error("C# runtime failed to load");
    const c = Compilation.create(m.code, interop);
    // Compile first: errors come back straight away, and the infinite-loop timer only covers running
    const diags = (await c.getDiagnosticsAsync()) || [];
    if (diags.some(d => String(d.severity) === "Error" || d.severity === 3)) {
      postMessage({ type: "result", id: m.id, result: { success: false, diagnostics: diags } });
      return;
    }
    postMessage({ type: "compiled", id: m.id });
    const r = await c.run();
    postMessage({ type: "result", id: m.id, result: r });
  } catch (err) {
    postMessage({ type: "result", id: m.id, error: String((err && err.message) || err) });
  }
};
