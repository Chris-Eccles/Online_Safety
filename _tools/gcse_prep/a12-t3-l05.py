# A Level prep: De Morgan's laws (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 5.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l05
# Misconceptions from AQA 7517/2: applying De Morgan to a whole expression and dropping the brackets that keep AND before
# OR, e.g. ¬(A·B + ¬A·C) written as ¬A + ¬B·A + ¬C (June 2025 13 report: the commonest first-step error); cancelling NOTs
# that cover different parts of an expression, e.g. ¬(¬A + ¬B·C) to A + B·¬C (June 2023 9.3 report); negating the letters
# but not swapping the operator; missing a last De Morgan step at the end, ¬A·¬C to ¬(A + C) (June 2025 13 report).
# Interleaving (SoW): NAND and NOR gates from Term 1. Notation: ¬ for NOT, · for AND.
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l05.mp4?v=1"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 5"
MINUTES = 9

OV = lambda s: f'<span class="ov">{s}</span>'

PAGE = {
 "title": "De Morgan's laws", "tint": "#E8EEF6",
 "ranks": ["Bar Spotter", "Line Breaker", "Sign Changer", "Bracket Keeper", "De Morgan Master"],
 "watch": {
  "heading": "Break the line, change the sign", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A door alarm sounds when it is NOT true that (the door is shut AND the code is right): ¬(S·C). Which of these sounds the alarm in exactly the same cases?",
              "options": ["¬S + ¬C: the door is open OR the code is wrong", "¬S·¬C: the door is open AND the code is wrong", "S + C", "¬S·C"], "answer": 0,
              "right": "Correct. Either problem on its own is enough to set it off, so the AND becomes an OR.",
              "wrong": "Think about an open door with the right code. Should the alarm sound? Which option says so?"},
  "definition": "<p><b>De Morgan's laws</b> move a NOT from a whole bracket onto the letters inside it:</p><ul>"
                "<li>¬(A·B) = ¬A + ¬B &nbsp; (exam paper: " + OV("A·B") + " = " + OV("A") + " + " + OV("B") + ")</li>"
                "<li>¬(A + B) = ¬A·¬B &nbsp; (exam paper: " + OV("A + B") + " = " + OV("A") + "·" + OV("B") + ")</li></ul>"
                "<p>The method: <b>break the line, change the sign</b>. Each letter (or term) under the bar gets its own NOT, and every AND under it becomes OR, every OR becomes AND.</p>",
  "defcheck": {"q": "Apply De Morgan's law to ¬(A + B + C).", "options": ["¬A·¬B·¬C", "¬A + ¬B + ¬C", "¬A·B·C", "A·B·C"], "answer": 0,
               "right": "Correct. Every letter gets a NOT and both ORs become ANDs.",
               "wrong": "Break the line over each letter, then change every + under it."}},
 "ideas": [
  {"tab": "The two laws", "heading": "NAND and NOR, rewritten", "sub": "The laws link the gates you met in Term 1.",
   "learn": [
    {"t": "compare", "h": "The two laws", "cols": [["NAND", "⊼", ["¬(A·B)", "= ¬A + ¬B", "0 only when both are 1"]],
                                                    ["NOR", "⊽", ["¬(A + B)", "= ¬A·¬B", "1 only when both are 0"]]]},
    {"t": "read", "html": "<p>The laws extend to any number of terms: ¬(A·B·C) = ¬A + ¬B + ¬C. They also work on whole terms: ¬(A·B + C) treats A·B as one term, giving ¬(A·B)·¬C, then (¬A + ¬B)·¬C.</p>"
                          "<p>They work in both directions. ¬A·¬C can be rewritten as ¬(A + C), which uses <b>two</b> operators instead of three. AQA's June 2025 report noted students who lost the last mark by stopping at ¬A·¬C.</p>"},
    {"t": "mistake", "html": "putting a NOT on each letter but keeping the sign: ¬(A·B) ≠ ¬A·¬B. Test A = 1, B = 0: ¬(1·0) = 1, but ¬1·¬0 = 0."}],
   "checks": [
    {"type": "choice", "q": "¬(P·Q) =", "options": ["¬P + ¬Q", "¬P·¬Q", "P + Q", "¬P·Q"], "answer": 0,
     "right": "Correct. Break the line, change the sign.", "wrong": "Each letter gets a NOT, and the AND changes. To what?"},
    {"type": "choice", "q": "Rewrite ¬A·¬C with fewer operators.", "options": ["¬(A + C)", "¬(A·C)", "¬A + ¬C", "It can't be simpler"], "answer": 0,
     "right": "Correct. De Morgan backwards: 3 operators become 2.", "wrong": "Which law produces two NOTed letters joined by AND?"}]},
  {"tab": "Keep the brackets", "heading": "Precedence survives De Morgan", "sub": "The commonest way to lose marks.",
   "learn": [
    {"t": "read", "html": "<p>Before De Morgan, AND is done before OR. After it, ANDs have become ORs, so you must add brackets to keep each part together.</p>"
                          "<p>¬(A·B + C·D) = ¬(A·B)·¬(C·D) = <b>(¬A + ¬B)·(¬C + ¬D)</b>. Without brackets, ¬A + ¬B·¬C + ¬D means something else.</p>"},
    {"t": "flow", "h": "¬(A·B + C) safely", "steps": [["🧱", "<b>Bracket the terms</b><br>¬((A·B) + C)"], ["✂️", "<b>Break the top line</b><br>¬(A·B)·¬C"], ["✂️", "<b>Break again</b><br>(¬A + ¬B)·¬C"]]},
    {"t": "mistake", "html": "AQA June 2025: students who applied De Morgan first to the whole expression wrote it without brackets and every later step was then marked wrong. Students who did easy identities first and De Morgan later did better."}],
   "checks": [
    {"type": "choice", "q": "¬(A·B + C) =", "options": ["(¬A + ¬B)·¬C", "¬A + ¬B·¬C", "¬A·¬B + ¬C", "¬A + ¬B + ¬C"], "answer": 0,
     "right": "Correct. The bracket keeps ¬A + ¬B together before it is ANDed with ¬C.", "wrong": "Do it in two steps: first the + at the top level, then the · inside."},
    {"type": "choice", "q": "Why is ¬A + ¬B·¬C a wrong answer for ¬(A·B + C)?", "options": ["AND binds first, so it means ¬A + (¬B·¬C)", "It has too many NOTs", "De Morgan doesn't work on three letters", "It is right: brackets don't matter"], "answer": 0,
     "right": "Correct. Try A = 0, B = 1, C = 1: ¬(0 + 1) = 0, but ¬0 + ... = 1.", "wrong": "Put in the brackets that precedence adds and compare."}]},
  {"tab": "Cancelling NOTs", "heading": "Only a matching pair cancels", "sub": "Two bars cancel only when they cover exactly the same thing.",
   "learn": [
    {"t": "read", "html": "<p>¬¬X = X only when both NOTs cover the same X. In ¬(¬A + ¬B·C) the outer NOT covers the whole bracket and the inner ones cover single letters. "
                          "They do not cancel. Apply De Morgan: ¬¬A·¬(¬B·C) = A·(B + ¬C).</p>"
                          "<p>On paper, a long bar over a short bar: " + OV(OV("A") + " + " + OV("B") + "·C") + ". Only when a long bar sits directly over an equally long bar can you remove both.</p>"},
    {"t": "mistake", "html": "AQA June 2023: students wrote ¬(¬A + ¬B·C) as A + B·¬C, just flipping every NOT. The signs must change too."}],
   "checks": [
    {"type": "choice", "q": "¬(¬A + ¬B·C) =", "options": ["A·(B + ¬C)", "A + B·¬C", "A·B·¬C", "¬A + B·C"], "answer": 0,
     "right": "Correct. Outer +, so ¬¬A·¬(¬B·C); then ¬(¬B·C) = B + ¬C.", "wrong": "Break the outer bar first and change its +. Then deal with ¬(¬B·C)."},
    {"type": "order", "q": "Put the steps for ¬(¬A·B) in order.",
     "steps": ["¬(¬A·B)", "¬¬A + ¬B   (De Morgan)", "A + ¬B   (¬¬X = X)"]}]}],
 "labs": [
  {"kind": "logic", "title": "De Morgan bench", "icon": "🧮",
   "intro": "<p>Type the expression in box 1 and your De Morgan version in box 2. A challenge only counts when the NOTs in box 2 sit on single letters. Tap a red row to see where a version breaks.</p>",
   "load": [{"label": "¬(A·B)", "a": "¬(A.B)"}, {"label": "¬(A + B + C)", "a": "¬(A+B+C)"}, {"label": "¬(A·B + C)", "a": "¬(A.B+C)"}, {"label": "¬(¬A + ¬B·C)", "a": "¬(¬A+¬B.C)"},
            {"label": "¬(A·B) vs ¬A·¬B", "a": "¬(A.B)", "b": "¬A.¬B"}, {"label": "¬(A·B + C) vs ¬A + ¬B·¬C", "a": "¬(A.B+C)", "b": "¬A+¬B.¬C"}],
   "challenges": [
    {"text": "Rewrite ¬(A·B) with NOTs on single letters.", "result": "demorgan", "a": "¬(A.B)", "answer": "¬A+¬B"},
    {"text": "Rewrite ¬(A + B + C) with NOTs on single letters.", "result": "demorgan", "a": "¬(A+B+C)", "answer": "¬A.¬B.¬C"},
    {"text": "Rewrite ¬(A·B + C), keeping the brackets right.", "result": "demorgan", "a": "¬(A.B+C)", "answer": "(¬A+¬B).¬C"},
    {"text": "Rewrite ¬(¬A + ¬B·C) without cancelling the wrong NOTs.", "result": "demorgan", "a": "¬(¬A+¬B.C)", "answer": "A.(B+¬C)"},
    {"text": "Load '¬(A·B) vs ¬A·¬B' and find a row that proves the sign must change.", "result": "differ", "a": "¬(A.B)", "b": "¬A.¬B"},
    {"text": "Load '¬(A·B + C) vs ¬A + ¬B·¬C' and find a row where the missing brackets matter.", "result": "differ", "a": "¬(A.B+C)", "b": "¬A+¬B.¬C"}],
   "explain": [{"q": "Use a row from the bench to explain why ¬A + ¬B·¬C is not equal to ¬(A·B + C).", "m": 2,
                "scheme": "Gives a row where they differ, e.g. A = 0, B = 1, C = 1: ¬(0·1 + 1) = 0 but ¬0 + ¬1·¬1 = 1 (1). Explains that AND is done before OR, so brackets are needed: (¬A + ¬B)·¬C (1)."}]}],
 "sort": {"heading": "Sort it: right or wrong?", "sub": "Each card claims a De Morgan result.",
  "a": "✅ Correct", "b": "❌ Wrong", "hint": "Check the sign changed, the brackets stayed and only matching NOTs cancelled.",
  "cards": [["¬(A + B) = ¬A·¬B", "A", "Line broken, sign changed."], ["¬(A·B·C) = ¬A + ¬B + ¬C", "A", "Works for any number of letters."], ["¬A·¬C = ¬(A + C)", "A", "De Morgan backwards."],
            ["¬(A·B + C) = (¬A + ¬B)·¬C", "A", "Brackets kept."], ["¬(A·B) = ¬A·¬B", "B", "The sign didn't change."], ["¬(A·B + C) = ¬A + ¬B·¬C", "B", "Brackets lost, so AND binds first."],
            ["¬(¬A + B) = A + ¬B", "B", "NOTs flipped but the + should become ·: A·¬B."]]},
 "quiz": [
  ["¬(A + B) =", ["¬A·¬B", "¬A + ¬B", "A·B", "¬A·B"], "NOR."],
  ["¬(A·B) =", ["¬A + ¬B", "¬A·¬B", "A + B", "¬A·B"], "NAND."],
  ["The De Morgan slogan is…", ["Break the line, change the sign", "Cancel every NOT", "Swap the letters", "Multiply out the bar"], "Each letter gets a NOT, the operator swaps."],
  ["¬(A·B + C) =", ["(¬A + ¬B)·¬C", "¬A + ¬B·¬C", "¬A·¬B + ¬C", "¬A + ¬B + ¬C"], "Keep the brackets."],
  ["¬¬X cancels to X only when…", ["Both NOTs cover exactly the same thing", "There are two NOTs anywhere", "X is a single letter", "Always"], "Matching bars only."],
  ["¬A·¬C written with fewer operators is…", ["¬(A + C)", "¬(A·C)", "¬A + ¬C", "A + C"], "De Morgan backwards."],
  ["¬(¬A·¬B) =", ["A + B", "A·B", "¬A + ¬B", "¬(A + B)"], "Then cancel the double NOTs."],
  ["Which gate gives ¬A + ¬B?", ["NAND", "NOR", "XOR", "AND"], "¬(A·B)."],
  ["AQA June 2025 found students did better when they applied De Morgan…", ["Later, after easier steps", "As the very first step", "Twice at once", "Only at the end"], "Easy identities first."],
  ["¬(A + B + C) has how many operators after De Morgan?", ["5", "3", "4", "2"], "Three NOTs and two ANDs."]],
 "exam": [
  {"m": 2, "q": "Use De Morgan's laws to write ¬(A·B + ¬C) so that every NOT is on a single letter. Show your working.",
   "scheme": "¬(A·B)·¬¬C or equivalent first step (1). Final answer (¬A + ¬B)·C with the brackets (1). Reject ¬A + ¬B·C."},
  {"m": 3, "q": "Using the rules of Boolean algebra, simplify ¬(¬A + B) + A·B. Show your working.",
   "scheme": "Final answer A (1). Working, up to 2: De Morgan to A·¬B (accept ¬¬A·¬B then A·¬B) (1); factorise A·(¬B + B) then X + ¬X = 1 and X·1 = X (1)."},
  {"m": 2, "q": "A student writes ¬(¬A + ¬B·C) = A + B·¬C. Explain the mistake and give the correct result.",
   "scheme": "The NOTs were flipped but the operators were not changed / NOTs over different parts were cancelled (1). Correct: A·(B + ¬C) (1)."},
  {"m": 1, "q": "Show that ¬A·¬C can be written using fewer logical operators.",
   "scheme": "¬(A + C): 2 operators instead of 3 (1)."}],
 "flips": [["¬(A·B)", "¬A + ¬B (NAND)."],
           ["¬(A + B)", "¬A·¬B (NOR)."],
           ["Slogan", "Break the line, change the sign."],
           ["Brackets", "AND binds first, so add brackets when ANDs become ORs."],
           ["Cancelling NOTs", "Only when both NOTs cover exactly the same thing."],
           ["Backwards", "¬A·¬C = ¬(A + C): fewer operators."],
           ["Three letters", "¬(A·B·C) = ¬A + ¬B + ¬C."],
           ["When to use it", "After the easy identities, not as the very first step."]],
 "think": {"q": "A chip factory only makes NAND gates. In two or three sentences, explain how De Morgan's laws let it build an OR gate from NAND gates.",
           "keys": ["¬A", "not", "nand", "or", "de morgan", "inputs", "same input", "invert"]}
}
