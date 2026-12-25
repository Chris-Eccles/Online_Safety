# A Level prep: Boolean identities (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 4.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l04
# Misconceptions from AQA 7517/2: simplifying B̄ + B to 1 inside a longer expression where AND binds first
# (June 2023 9.3 examiners' report); making jumps too big to earn method marks (June 2025 13 report); thinking a "simpler"
# expression is a shorter-looking one rather than one with fewer operators (2023-2025 mark schemes define simpler as
# logically equivalent with fewer logical operators). Interleaving (SoW): logic gates and truth tables from Term 1.
# Notation: ¬ for NOT in anything the AI marker reads (an overbar would be lost when the HTML is stripped); · for AND.
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l04.mp4?v=1"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 4"
MINUTES = 9

OV = lambda s: f'<span class="ov">{s}</span>'

PAGE = {
 "title": "Boolean identities", "tint": "#E8EEF6",
 "ranks": ["Truth Tabler", "Rule Spotter", "Identity Wielder", "Simplifier", "Algebra Engineer"],
 "watch": {
  "heading": "Fewer gates, same output", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A circuit computes A·B + A·¬B. What does its output do as A and B change?",
              "options": ["It always matches A: B makes no difference", "It is 1 only when A and B are both 1", "It always matches B", "It is always 0: the two terms cancel out"], "answer": 0,
              "right": "Correct. Whatever B is, one of the two terms is A·1, so the output always matches A. Two AND gates, a NOT and an OR do the job of one wire.",
              "wrong": "Try A = 1 with B = 0, then with B = 1. In each case one term is 1."},
  "definition": "<p><b>Boolean algebra</b> rewrites an expression into an equivalent one: the same output on every row of the truth table. "
                "AQA calls an expression <b>simpler</b> when it is logically equivalent and uses <b>fewer logical operators</b> (each AND, OR, NOT and XOR counts as one).</p>"
                "<p>On this site NOT is written <b>¬</b> and AND is <b>·</b>, so ¬A·B means (NOT A) AND B. On the exam paper NOT is a bar: " + OV("A") + " is ¬A, and " + OV("A + B") + " is ¬(A + B).</p>"
                "<p>Precedence matters: <b>NOT, then AND, then OR</b>, just like powers, multiplying and adding. A + B·C means A + (B·C).</p>",
  "defcheck": {"q": "Which expression is simpler than A·(B + 1), by AQA's definition?", "options": ["A", "A·1", "A·B + A", "(A + 0)·(B + 1)"], "answer": 0,
               "right": "Correct. B + 1 = 1 and A·1 = A, so the whole thing is A, with no operators at all.",
               "wrong": "Simpler means equivalent with fewer operators. Count the ANDs and ORs in each one."}},
 "ideas": [
  {"tab": "The identities", "heading": "Rules with one variable", "sub": "Learn these until you can spot them inside a long expression.",
   "learn": [
    {"t": "read", "html": "<p>Every rule below can be proved with a two-row truth table. X stands for any expression, even a long bracket.</p>"},
    {"t": "compare", "h": "AND rules and OR rules", "cols": [["AND (·)", "✖️", ["X·0 = 0", "X·1 = X", "X·X = X", "X·¬X = 0"]],
                                                              ["OR (+)", "➕", ["X + 0 = X", "X + 1 = 1", "X + X = X", "X + ¬X = 1"]]]},
    {"t": "read", "html": "<p>Two more you will use constantly: <b>¬¬X = X</b> (a double NOT cancels) and the <b>commutative</b> rules A·B = B·A and A + B = B + A, "
                          "so terms can be swapped round to line up a pattern.</p>"},
    {"t": "tip", "html": "the AND rules behave like multiplying by 0 and 1. The OR rules do not behave like adding: <b>X + 1 = 1</b>, not 2."}],
   "checks": [
    {"type": "choice", "q": "Simplify A + 1.", "options": ["1", "A", "A + 1 can't be simplified", "0"], "answer": 0,
     "right": "Correct. OR with a 1 is always 1.", "wrong": "Try A = 0 and A = 1. What does A OR 1 give each time?"},
    {"type": "choice", "q": "Simplify B·¬B.", "options": ["0", "1", "B", "¬B"], "answer": 0,
     "right": "Correct. B and NOT B are never both 1.", "wrong": "Can B and ¬B ever both be 1 at once?"},
    {"type": "choice", "q": "Simplify ¬¬C·1.", "options": ["C", "¬C", "1", "0"], "answer": 0,
     "right": "Correct. ¬¬C = C, then C·1 = C.", "wrong": "Cancel the double NOT first, then use X·1 = X."}]},
  {"tab": "Brackets", "heading": "Expanding, factorising and absorption", "sub": "Rules with two or more variables.",
   "learn": [
    {"t": "read", "html": "<p><b>Distributive (expanding):</b> A·(B + C) = A·B + A·C. Read backwards, it is <b>factorising</b>: A·B + A·C = A·(B + C).</p>"
                          "<p><b>Absorption:</b> A + A·B = A and A·(A + B) = A. If A is 1 the output is 1 either way; if A is 0 the output is 0 either way, so B makes no difference.</p>"
                          "<p>A pattern that turns up in almost every exam question: <b>A·B + A·¬B</b>. Factorise to A·(B + ¬B), then B + ¬B = 1, then A·1 = A.</p>"},
    {"t": "flow", "h": "A·B + A·¬B, one rule per line", "steps": [["🧲", "<b>Factorise</b><br>A·(B + ¬B)"], ["1️⃣", "<b>X + ¬X = 1</b><br>A·1"], ["✅", "<b>X·1 = X</b><br>A"]]},
    {"t": "mistake", "html": "cancelling B + ¬B the moment you see both letters. In A·¬B + B·C the ¬B and the B are inside different AND terms, so there is no B + ¬B to cancel. "
                             "AQA's June 2023 examiners named this as the commonest error: AND is done before OR."}],
   "checks": [
    {"type": "choice", "q": "Which rule turns A·C + A·D into A·(C + D)?", "options": ["Factorising (distributive law)", "Absorption", "De Morgan's law", "X + X = X"], "answer": 0,
     "right": "Correct. A is common to both terms, so it comes outside a bracket.", "wrong": "Something is common to both terms. What happens to it?"},
    {"type": "choice", "q": "Simplify A·(A + B).", "options": ["A", "A·B", "A + B", "1"], "answer": 0,
     "right": "Correct: absorption. Expand to A·A + A·B = A + A·B = A.", "wrong": "Expand it, use A·A = A, then look at A + A·B."},
    {"type": "choice", "q": "In ¬A + A·B, can ¬A + A be cancelled to 1 straight away?", "options": ["No: A is inside the AND term A·B", "Yes: ¬A + A = 1 always", "Yes, if B is 1", "No: ¬A can never be simplified"], "answer": 0,
     "right": "Correct. The expression is ¬A + (A·B), so there is no ¬A + A term. (It does simplify, to ¬A + B, but by another route.)",
     "wrong": "Put brackets in to show what AND does first: ¬A + (A·B)."}]},
  {"tab": "Showing working", "heading": "How AQA marks a simplification", "sub": "The final answer is one mark; the working is the rest.",
   "learn": [
    {"t": "read", "html": "<p>AQA's 4-mark simplification questions (June 2023 9.3, June 2024 6.3, June 2025 13) give <b>1 mark for the final answer</b> and up to <b>3 marks for working</b>: "
                          "one mark for each successful use of De Morgan's laws, of an identity that makes the expression simpler, or of expanding or factorising.</p>"
                          "<p>Examiners award marks for working <b>until the first wrong step</b>. Too big a jump can lose method marks, because the examiner can't see which rule you used.</p>"},
    {"t": "flow", "h": "One line per step", "steps": [["✍️", "<b>Write the line</b>"], ["🏷️", "<b>Name the rule</b><br>e.g. by X + X·Y = X"], ["🔍", "<b>Check precedence</b><br>is AND done first"]]},
    {"t": "tip", "html": "do the easy wins first: X·1, X + 0, factorising a common letter. AQA's June 2025 report said students who did straightforward steps first picked up method marks quickly."}],
   "checks": [
    {"type": "order", "q": "Put the working for A·B·C + A·B·¬C + A·B in order.",
     "steps": ["A·B·C + A·B·¬C + A·B", "A·B·(C + ¬C) + A·B   (factorising)", "A·B·1 + A·B   (X + ¬X = 1)", "A·B + A·B   (X·1 = X)", "A·B   (X + X = X)"]},
    {"type": "choice", "q": "A student writes A·¬B + B·C = A + C in one step. What will the examiner do?", "options": ["Give no credit: the step is wrong, and marking stops there", "Give full marks if the final answer is short", "Give one mark for trying", "Give method marks because two rules were used"], "answer": 0,
     "right": "Correct. ¬B + B was cancelled across two AND terms, which isn't allowed. Marks stop at the first wrong step.",
     "wrong": "Check it with A = 1, B = 1, C = 0. Do both sides give the same output?"}]}],
 "labs": [
  {"kind": "logic", "title": "Prove it with a truth table", "icon": "🧮",
   "intro": "<p>Type an expression in box 1 and your simpler version in box 2, then compare. Equivalent expressions match on every row. If a row turns red, tap it to see the inputs that break your version.</p>",
   "load": [{"label": "A·B + A·¬B", "a": "A.B + A.¬B"}, {"label": "A + A·B", "a": "A + A.B"}, {"label": "(A + B)·(A + ¬B)", "a": "(A+B).(A+¬B)"},
            {"label": "A·B·C + A·B·¬C + A·B", "a": "A.B.C + A.B.¬C + A.B"}, {"label": "¬B + B·C vs 1", "a": "¬B + B.C", "b": "1"}],
   "challenges": [
    {"text": "Simplify A·B + A·¬B to an expression with no operators.", "result": "simplify", "a": "A.B + A.¬B", "answer": "A", "max": 0},
    {"text": "Simplify A + A·B (absorption).", "result": "simplify", "a": "A + A.B", "answer": "A", "max": 0},
    {"text": "Simplify (A + B)·(A + ¬B) with no operators.", "result": "simplify", "a": "(A+B).(A+¬B)", "answer": "A", "max": 0},
    {"text": "Simplify A·B·C + A·B·¬C + A·B to one AND.", "result": "simplify", "a": "A.B.C + A.B.¬C + A.B", "answer": "A.B", "max": 1},
    {"text": "Load '¬B + B·C vs 1' and find a row that proves ¬B + B can't be cancelled here.", "result": "differ", "a": "¬B + B.C", "b": "1"}],
   "explain": [{"q": "Your truth table showed ¬B + B·C is not always 1. Explain why ¬B + B = 1 can't be used on this expression.", "m": 2,
                "scheme": "AND is done before OR, so the expression is ¬B + (B·C) (1). There is no term ¬B + B: B is part of the AND term B·C, so the output is 0 when B = 1 and C = 0 (1)."}]}],
 "sort": {"heading": "Sort it: is the step allowed?", "sub": "Each card is one line of someone's working.",
  "a": "✅ Valid step", "b": "❌ Not valid", "hint": "Check each step with a quick truth table in your head, and remember AND comes before OR.",
  "cards": [["A·1 → A", "A", "X·1 = X."], ["C + C·D → C", "A", "Absorption."], ["P·Q + P·R → P·(Q + R)", "A", "Factorising."], ["¬¬B → B", "A", "Double NOT."],
            ["A + 1 → A", "B", "X + 1 = 1, not X."], ["A·¬B + B·C → A + C", "B", "¬B and B are in different AND terms."], ["A·0 → A", "B", "X·0 = 0."], ["A + A → 2A", "B", "X + X = X: there is no 2 in Boolean algebra."]]},
 "quiz": [
  ["X + ¬X =", ["1", "0", "X", "¬X"], "One of them is always 1."],
  ["X·¬X =", ["0", "1", "X", "¬X"], "They are never both 1."],
  ["X + 1 =", ["1", "X", "X + 1", "0"], "OR with 1 is always 1."],
  ["X·X =", ["X", "1", "0", "X²"], "AND with itself changes nothing."],
  ["A + A·B =", ["A", "A·B", "A + B", "B"], "Absorption."],
  ["A·(B + C) =", ["A·B + A·C", "A·B + C", "A + B·C", "(A + B)·(A + C)"], "Expanding brackets."],
  ["Which is done first in A + B·C?", ["AND", "OR", "Left to right", "Either: it makes no difference"], "NOT, then AND, then OR."],
  ["AQA calls an expression simpler when it is equivalent and…", ["Uses fewer logical operators", "Uses fewer letters", "Fits on one line", "Has no brackets"], "Count the operators."],
  ["¬¬A =", ["A", "¬A", "0", "1"], "Two NOTs cancel."],
  ["How many marks are usually for the final answer in a 4-mark simplification?", ["1", "4", "2", "0"], "The other 3 are for working."]],
 "exam": [
  {"m": 3, "q": "Using the rules of Boolean algebra, simplify A·B·C + A·B·¬C + A·¬B. Show your working.",
   "scheme": "Final answer A (1). Working, 1 mark per correct step up to 2: factorise A·B·(C + ¬C) or A·(B·C + B·¬C + ¬B) (1); C + ¬C = 1 and X·1 = X giving A·B + A·¬B (1); factorise A·(B + ¬B) = A·1 (accept as the same step as the final answer if shown). Marks for working stop at the first incorrect step."},
  {"m": 2, "q": "Simplify A·(A + B) + A·¬A. Show your working.",
   "scheme": "A·¬A = 0 and X + 0 = X, or absorption A·(A + B) = A, shown (1). Final answer A (1)."},
  {"m": 2, "q": "A student simplifies ¬A + A·B to 1, writing '¬A + A = 1'. Explain the error.",
   "scheme": "AND has a higher precedence than OR, so the expression is ¬A + (A·B) (1). A is part of the AND term, so ¬A + A doesn't appear and can't be cancelled; e.g. A = 1, B = 0 gives 0, not 1 (1)."},
  {"m": 1, "q": "State why A·(B + C) + 0 simplifies to A·(B + C) and not to 0.",
   "scheme": "X + 0 = X (the 0 is ORed, not ANDed) (1)."}],
 "flips": [["X·0 / X + 1", "X·0 = 0 and X + 1 = 1."],
           ["X·1 / X + 0", "Both equal X."],
           ["X·X / X + X", "Both equal X."],
           ["X·¬X / X + ¬X", "X·¬X = 0, X + ¬X = 1."],
           ["Absorption", "A + A·B = A and A·(A + B) = A."],
           ["Distributive", "A·(B + C) = A·B + A·C. Backwards, it's factorising."],
           ["Precedence", "NOT, then AND, then OR."],
           ["Simpler (AQA)", "Logically equivalent with fewer logical operators."]],
 "think": {"q": "An engineer says: 'There's no point simplifying a Boolean expression, because the computer gets the same answer either way.' In two or three sentences, explain why simplifying still matters when the expression becomes a circuit.",
           "keys": ["gates", "fewer", "cost", "power", "faster", "delay", "space", "heat", "chip"]}
}
