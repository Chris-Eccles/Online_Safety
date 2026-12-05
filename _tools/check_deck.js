// Check board decks the way /board/teach does before upload: node _tools/check_deck.js <deck.json> ...
// Fails on any checker error (the deck would not load) or lesson-template warning (the teacher would be shown it).
const fs = require("fs"), path = require("path"), vm = require("vm");
const ctx = { window: {}, document: { createElement: () => ({ getContext: () => null, style: {} }) }, console };
vm.createContext(ctx); vm.runInContext(fs.readFileSync(path.join(__dirname, "..", "board", "board.js"), "utf8"), ctx);
const B = ctx.window.Board; let bad = 0;
for (const f of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(f, "utf8")), errs = B.checkDeck(d), warns = B.lintDeck(d);
  errs.forEach(e => console.log("ERROR", path.basename(f), e)); warns.forEach(w => console.log("WARN ", path.basename(f), w));
  if (errs.length || warns.length) bad++;
  else console.log("OK   ", path.basename(f), d.scenes.length, "slides,", d.scenes.reduce((a, s) => a + (s.minutes || 0), 0), "minutes");
}
process.exit(bad ? 1 : 0);
