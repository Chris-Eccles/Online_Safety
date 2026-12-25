# A Level prep: Boolean simplification exam practice (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 6.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l06
# Built from the 4-mark AQA 7517/2 simplifications: June 2022 3.3 (answer A·B + C), June 2023 9.3 (answer A),
# June 2024 6.3 (answer A XOR B; max 2 for working without a De Morgan step), June 2025 13 (answer ¬(A + C); R ¬A·¬C).
# Misconceptions (examiners' reports): De Morgan first without brackets (2025); B + ¬B cancelled too early (2023);
# NOTs over different parts cancelled (2023); missing the final De Morgan step or the XOR (2024, 2025); jumps too big to
# earn method marks (2025). Interleaving (SoW): truth tables and gate circuits from Term 1. Notation: ¬ NOT, · AND, ⊕ XOR.
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l06.mp4?v=1"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 6"
MINUTES = 10

PAGE = {
 "title": "Boolean simplification: exam practice", "tint": "#E8EEF6",
 "ranks": ["Line Writer", "Rule Namer", "Step Saver", "Mark Collector", "Full Marks"],
 "watch": {
  "heading": "Four marks, one answer", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "AQA June 2025: almost every student started the simplification, but how many got all 4 marks?",
              "options": ["Only a very small number", "About half", "Most students", "Nobody at all"], "answer": 0,
              "right": "Correct. The report says the majority got at least one mark but very few got all four. Most marks went on the order of the steps and on the last step.",
              "wrong": "The examiners' report says the majority got one mark. Full marks were much rarer."},
  "definition": "<p>A 4-mark AQA simplification is marked as <b>1 mark for the final answer</b> and <b>up to 3 for working</b>. Each of these earns a working mark:</p><ul>"
                "<li>a correct use of <b>De Morgan's laws</b> (with any NOTs that then cancel),</li>"
                "<li>an <b>identity</b> that makes the expression simpler (cancelling a double NOT doesn't count on its own),</li>"
                "<li><b>expanding</b> brackets or <b>factorising</b>.</li></ul>"
                "<p>Marking stops at the first wrong step. In June 2023 and June 2024 working was capped at 2 if De Morgan was never used, so look for the bar you must break.</p>",
  "defcheck": {"q": "A student makes a mistake on line 3 of 6 and then works correctly to a wrong answer. What can they score?", "options": ["Marks for lines 1 and 2 only", "Full marks for method", "Nothing at all", "1 mark for the answer"], "answer": 0,
               "right": "Correct. Working is credited up to the first wrong step and then marking stops.",
               "wrong": "Examiners award working until an incorrect step has been made."}},
 "ideas": [
  {"tab": "A route that works", "heading": "The order of attack", "sub": "Easy steps first, De Morgan when it helps, then look again.",
   "learn": [
    {"t": "flow", "h": "Five checks, in order", "steps": [["🧲", "<b>Factorise</b><br>common letters out"], ["1️⃣", "<b>Identities</b><br>X + ¬X, X·1, X + X·Y"], ["✂️", "<b>De Morgan</b><br>with brackets"],
                                                         ["🔁", "<b>Look again</b><br>new patterns appear"], ["🎯", "<b>Last check</b><br>XOR or a final De Morgan"]]},
    {"t": "read", "html": "<p>June 2024 6.3 ended with ¬A·B + A·¬B, which AQA accepted, but the expected answer was <b>A ⊕ B</b>: XOR is one operator instead of five. "
                          "June 2025 13 ended with ¬A·¬C, which was <b>rejected</b>: the answer was ¬(A + C), with one fewer operator.</p>"},
    {"t": "tip", "html": "count operators at the end. If you can rewrite your answer with fewer, the examiner expects you to."}],
   "checks": [
    {"type": "choice", "q": "Which is the simplest form of ¬A·B + A·¬B?", "options": ["A ⊕ B", "¬(A·B)", "A + B", "It is already simplest"], "answer": 0,
     "right": "Correct. That is exactly when A and B differ: XOR.", "wrong": "When is ¬A·B + A·¬B equal to 1? Which gate does that?"},
    {"type": "choice", "q": "Your answer is ¬A·¬C. What should you do?", "options": ["Rewrite it as ¬(A + C)", "Leave it: it can't be simpler", "Rewrite it as ¬(A·C)", "Rewrite it as A + C"], "answer": 0,
     "right": "Correct. AQA June 2025 rejected ¬A·¬C.", "wrong": "Break the line in reverse: two NOTed letters joined by AND."}]},
  {"tab": "Worked: June 2023", "heading": "A·¬B + B·¬(¬A + ¬B·C)", "sub": "Answer: A.",
   "learn": [
    {"t": "read", "html": "<p>The trap: ¬B and B both appear, so it is tempting to cancel straight away. They sit in different AND terms, so you can't. Break the bar first.</p>"},
    {"t": "flow", "h": "One route (AQA's Example Solution 1, written with ¬)", "steps": [["✂️", "A·¬B + B·A·¬(¬B·C)<br><small>De Morgan</small>"], ["🧲", "A·(¬B + B·¬(¬B·C))<br><small>factorise</small>"],
                                                         ["✂️", "A·(¬B + B·(B + ¬C))<br><small>De Morgan</small>"], ["📤", "A·(¬B + B + B·¬C)<br><small>expand, B·B = B</small>"], ["1️⃣", "A·1 = A<br><small>X + ¬X = 1, X + 1 = 1</small>"]]},
    {"t": "mistake", "html": "writing A·¬B + B·(A + B·¬C) by flipping every NOT inside the bracket. That cancels NOTs over different parts, and the examiners' report named it."}],
   "checks": [
    {"type": "choice", "q": "Why can't ¬B + B = 1 be used on line 1 of this question?", "options": ["¬B and B are inside different AND terms", "There are too many letters", "De Morgan must always be first", "¬B + B is 0"], "answer": 0,
     "right": "Correct. AND is done first, so the + joins A·¬B to B·(...), not ¬B to B.", "wrong": "Put brackets round each AND term and look again."}]},
  {"tab": "Worked: June 2025", "heading": "¬(A·B + ¬A·C + B·C + ¬B·A)", "sub": "Answer: ¬(A + C).",
   "learn": [
    {"t": "read", "html": "<p>Leave the outer bar alone at first and simplify what is underneath it.</p>"},
    {"t": "flow", "h": "Inside first, then the bar", "steps": [["🧲", "A·(B + ¬B) + ¬A·C + B·C<br><small>factorise</small>"], ["1️⃣", "A + ¬A·C + B·C<br><small>X + ¬X = 1, X·1 = X</small>"],
                                                         ["🔁", "A + C + B·C<br><small>A + ¬A·C = A + C</small>"], ["🧽", "A + C<br><small>C + B·C = C</small>"], ["✂️", "¬(A + C)<br><small>the bar was there all along</small>"]]},
    {"t": "mistake", "html": "applying De Morgan to the outer bar first and writing ¬A + ¬B·A + ¬C·... with no brackets. AQA June 2025: correct only as (¬A + ¬B)·(A + ¬C)·(¬B + ¬C)·(B + ¬A), which is far harder to finish."}],
   "checks": [
    {"type": "choice", "q": "A + ¬A·C simplifies to…", "options": ["A + C", "C", "A·C", "1"], "answer": 0,
     "right": "Correct. If A is 0 the output is C; if A is 1 it is 1. That is A + C.", "wrong": "Try A = 0, then A = 1, and see what's left."}]}],
 "labs": [
  {"kind": "logic", "title": "Past paper bench", "icon": "📝",
   "intro": "<p>Each button loads a real AQA 7517/2 simplification (NOT written ¬). Work it out on paper, then type your final answer in box 2 to prove it matches on every row. The challenge limits match the examiners' expected answers.</p>",
   "load": [{"label": "June 2023 9.3", "a": "A.¬B + B.¬(¬A + ¬B.C)"}, {"label": "June 2024 6.3", "a": "¬A.(B.C.D + B.C.¬D + B) + ¬(¬A + B)"},
            {"label": "June 2025 13", "a": "¬(A.B + ¬A.C + B.C + ¬B.A)"}, {"label": "Practice: ¬(¬A + B) + A·B", "a": "¬(¬A + B) + A.B"},
            {"label": "¬A·¬C vs ¬(A·C)", "a": "¬A.¬C", "b": "¬(A.C)"}],
   "challenges": [
    {"text": "June 2023 9.3: simplify to no operators.", "result": "simplify", "a": "A.¬B + B.¬(¬A + ¬B.C)", "answer": "A", "max": 0},
    {"text": "June 2024 6.3: simplify to one operator (use ^ for XOR).", "result": "simplify", "a": "¬A.(B.C.D + B.C.¬D + B) + ¬(¬A + B)", "answer": "A^B", "max": 1},
    {"text": "June 2025 13: simplify to two operators.", "result": "simplify", "a": "¬(A.B + ¬A.C + B.C + ¬B.A)", "answer": "¬(A+C)", "max": 2},
    {"text": "Simplify ¬(¬A + B) + A·B to no operators.", "result": "simplify", "a": "¬(¬A + B) + A.B", "answer": "A", "max": 0},
    {"text": "Load '¬A·¬C vs ¬(A·C)' and find the row that shows De Morgan backwards needs OR inside.", "result": "differ", "a": "¬A.¬C", "b": "¬(A.C)"}],
   "explain": [{"q": "In June 2024 a student stopped at ¬A·B + A·¬B. Explain why AQA's expected answer, A ⊕ B, is simpler.", "m": 2,
                "scheme": "Both give 1 exactly when A and B are different, so they are equivalent (1). ¬A·B + A·¬B uses 5 operators (two NOT, two AND, one OR) but A ⊕ B uses 1 (1)."}]}],
 "sort": {"heading": "Sort it: earns a working mark or not?", "sub": "Each card is one step in a 4-mark answer.",
  "a": "✅ Working mark", "b": "❌ No mark", "hint": "Marks go to De Morgan, a simplifying identity, or expanding / factorising, as long as the step is correct.",
  "cards": [["A·B + A·C → A·(B + C)", "A", "Factorising."], ["¬(A + B) → ¬A·¬B", "A", "De Morgan."], ["A·B·1 → A·B", "A", "X·1 = X makes it simpler."], ["A + A·B → A", "A", "Absorption."],
            ["¬¬A → A on its own", "B", "Cancelling NOTs alone doesn't earn a mark."], ["A·¬B + B·C → A + C", "B", "Wrong step: marking stops."], ["A·B → B·A", "B", "True, but no simpler."],
            ["¬(A·B + C) → ¬A + ¬B·¬C", "B", "Brackets lost, so wrong."]]},
 "quiz": [
  ["In a 4-mark simplification, how many marks are for working?", ["Up to 3", "4", "1", "2"], "1 for the answer."],
  ["Marking of working stops…", ["At the first wrong step", "At the end", "Never", "After De Morgan"], "Accuracy matters line by line."],
  ["June 2024 6.3's expected answer was…", ["A ⊕ B", "A·B", "A + B", "¬A"], "XOR."],
  ["June 2025 13's answer was…", ["¬(A + C)", "¬A·¬C", "A + C", "A·C"], "¬A·¬C was rejected."],
  ["June 2023 9.3's answer was…", ["A", "B", "A·B", "1"], "Everything else cancels."],
  ["A + ¬A·B =", ["A + B", "A·B", "B", "1"], "If A is 0, B is left."],
  ["A·B + A·¬B =", ["A", "B", "1", "0"], "Factorise, then B + ¬B = 1."],
  ["Why delay De Morgan?", ["Early De Morgan on a long bar needs lots of brackets", "It is not allowed first", "It earns no marks", "It only works on two letters"], "June 2025 report."],
  ["Which earns a working mark?", ["Factorising A·B + A·C", "Swapping A·B to B·A", "Writing the answer only", "Cancelling ¬¬A on its own"], "Expand, factorise, identity, De Morgan."],
  ["¬A·B + A·¬B uses how many operators?", ["5", "3", "4", "2"], "Two NOT, two AND, one OR."]],
 "exam": [
  {"m": 4, "q": "Using the rules of Boolean algebra, simplify ¬(¬A + B) + A·B·C + A·B·¬C. Show your working.",
   "scheme": "Final answer A (1). Working, 1 mark each up to 3: De Morgan, ¬(¬A + B) = A·¬B (1); factorise A·B·(C + ¬C) (1); X + ¬X = 1 then X·1 = X giving A·B (1); factorise A·(¬B + B) = A (1). Max 3 for working; marking stops at the first incorrect step."},
  {"m": 4, "q": "Using the rules of Boolean algebra, simplify ¬(A·B + A·¬B + ¬A·C). Show your working.",
   "scheme": "Final answer ¬(A + C) (1); reject ¬A·¬C as the final answer. Working up to 3: factorise A·(B + ¬B) (1); X + ¬X = 1 and X·1 = X giving ¬(A + ¬A·C) (1); A + ¬A·C = A + C (1); accept a De Morgan step that is correct and keeps brackets."},
  {"m": 3, "q": "Simplify A·(B + ¬B) + ¬(A + ¬B). Show your working.",
   "scheme": "Final answer A + B (1). Working up to 2: B + ¬B = 1 and X·1 = X (1); De Morgan ¬(A + ¬B) = ¬A·B (1); then A + ¬A·B = A + B (accept within the final step)."},
  {"m": 2, "q": "A student's last line is ¬A·¬C. Explain why an examiner would not award the final-answer mark.",
   "scheme": "It can be rewritten as ¬(A + C) by De Morgan's law (1). That uses fewer operators (2 instead of 3), so ¬A·¬C is not fully simplified (1)."}],
 "flips": [["Mark split", "1 for the answer, up to 3 for working."],
           ["What earns working marks", "De Morgan, a simplifying identity, expanding or factorising."],
           ["When marking stops", "At the first wrong step."],
           ["A + ¬A·B", "= A + B."],
           ["¬A·B + A·¬B", "= A ⊕ B (XOR)."],
           ["¬A·¬C", "= ¬(A + C): don't stop early."],
           ["Order of attack", "Factorise and identities first, De Morgan when it helps, then look again."],
           ["Check", "Count operators: can the answer have fewer?"]],
 "think": {"q": "Two students both reach the right answer to a 4-mark simplification. One gets 4, the other 1. In two or three sentences, explain what the second student most likely did differently.",
           "keys": ["working", "steps", "jump", "show", "method", "rule", "line", "marks"]}
}
