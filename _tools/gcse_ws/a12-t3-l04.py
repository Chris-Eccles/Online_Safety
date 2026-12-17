# A Level worksheet: Boolean identities (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 4.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l04
# Misconceptions targeted (AQA 7517/2): cancelling B + ¬B across AND terms (June 2023 9.3 report); treating OR like
# adding (X + 1 = 1, X + X = X); jumps too big to earn method marks (June 2025 13 report); "simpler" meaning fewer
# operators (2023-2025 mark schemes). Interleaving (SoW: logic returns, gate to expression): Term 1 gates and truth tables.
# EEF feedback: follow-up tasks on every 3+ mark answer; detective tasks ask students to find their own error.
# Notation: ¬ for NOT and · for AND everywhere, because the AI marker reads the text with HTML stripped.
COURSE = "alevel"
TITLE = "Boolean identities"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 4"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.6.5.1: use Boolean identities and De Morgan's laws to simplify Boolean expressions. Notation here: ¬ is NOT, "
    "· is AND, + is OR, ⊕ is XOR. Precedence: NOT, then AND, then OR. Identities: X·0 = 0, X·1 = X, X·X = X, X·¬X = 0, X + 0 = X, X + 1 = 1, X + X = X, "
    "X + ¬X = 1, ¬¬X = X, commutative, associative, distributive A·(B + C) = A·B + A·C (factorising is the reverse), absorption A + A·B = A and "
    "A·(A + B) = A, and A + ¬A·B = A + B. AQA defines a simpler expression as logically equivalent with fewer logical operators. AQA 4-mark "
    "simplifications give 1 mark for the final answer and up to 3 for working (one per correct application of De Morgan, of a simplifying identity, or "
    "of expanding/factorising); working is credited until the first incorrect step. Common error (June 2023 report): cancelling ¬B + B when B is inside an "
    "AND term, which precedence does not allow. Earlier (Term 1): logic gates, truth tables, writing expressions for circuits.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Write NOT as ¬ and AND as ·, for example ¬A·B + C. "
          "In simplifications, write one line per step and name the rule you used: that is where most of the marks are.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["A + 1 = 1", True, "OR with a 1 is always 1."],
     ["A + A = 2A", False, "There is no 2 in Boolean algebra: A + A = A."],
     ["A·¬A = 0", True, "A and NOT A are never both 1."],
     ["In A·¬B + B, the ¬B + B part can be cancelled to 1.", False, "AND is done first: it is (A·¬B) + B. (It does simplify, to A + B, another way.)"],
     ["A simpler expression, for AQA, is one with fewer logical operators.", True, "And it must be logically equivalent."],
     ["A·(B + C) = A·B + C", False, "Expanding gives A·B + A·C."]]},
   {"type": "match", "q": "Match each expression to what it simplifies to.",
    "pairs": [["X·1", "X"], ["X·0", "0"], ["X + ¬X", "1"], ["X + X·Y", "X (absorption)"], ["¬¬X", "X (double NOT)"]]},
   {"type": "mcq", "q": "Which identity turns A·B + A·¬B into A·(B + ¬B)?",
    "options": ["Factorising (distributive law)", "Absorption", "X + ¬X = 1", "De Morgan's law"], "answer": 0,
    "why": "A is common to both terms and comes outside a bracket. The next step uses X + ¬X = 1."},
   {"type": "cloze", "q": "Complete the rules.",
    "text": "In Boolean algebra NOT is done first, then {{AND}}, then {{OR}}. X + 1 = {{1}} and X·1 = {{X}}.",
    "bank": ["0", "2", "XOR", "¬X"],
    "why": "Precedence works like powers, times, plus. OR with 1 is 1; AND with 1 leaves X."}]},

  {"stage": "challenge", "title": "Spot the rule, check the step", "qs": [
   {"type": "sort", "q": "Is each line of working a valid step?",
    "bins": ["Valid", "Not valid"],
    "items": [["C + C·D → C", 0, "Absorption."], ["P·Q + P·R → P·(Q + R)", 0, "Factorising."], ["A + 1 → A", 1, "X + 1 = 1."],
              ["A·¬B + B·C → A + C", 1, "¬B and B are in different AND terms."], ["(A + B)·(A + ¬B) → A", 0, "Expand: A + A·¬B + A·B + 0 = A."], ["A·0 + B → A + B", 1, "A·0 = 0, so it is just B."]]},
   {"type": "quick", "tag": "binary", "tagText": "🧮 Simplify", "marks": 1,
    "q": "Simplify A·B·1 + 0. Type the answer, using · or . for AND.", "accept": ["A·B", "A.B", "AB", "B·A", "B.A", "BA", "A AND B"], "why": "X·1 = X and X + 0 = X."},
   {"type": "quick", "tag": "binary", "tagText": "🧮 Simplify", "marks": 1,
    "q": "Simplify A·(A + B). Type the answer.", "accept": ["A"], "why": "Absorption: expand to A + A·B, which is A."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Using the rules of Boolean algebra, simplify A·B·C + A·B·¬C + A·¬B. Show your working, one line per step, and name each rule.",
    "scheme": "Final answer A (1). Working, 1 mark per correct step up to 2: factorise A·B·(C + ¬C) (1); C + ¬C = 1 and X·1 = X giving A·B + A·¬B, then factorise A·(B + ¬B) (1). Marking of working stops at the first wrong step. Answer with no working: 1 mark only.",
    "followup": [("Detective task: look at your working line by line. Find the first line where you used B + ¬B = 1 or C + ¬C = 1, and say whether the two terms really were joined by OR at that point. Rewrite the line if not.", 2,
                  "Identifies the line and checks precedence correctly (1). Correct line: e.g. A·B·(C + ¬C) before C + ¬C = 1 is used (1)."),
                 ("Simplify the similar expression P·Q·R + P·Q·¬R + ¬P·Q, one line per step.", 3,
                  "Factorise P·Q·(R + ¬R) (1). R + ¬R = 1, P·Q·1 = P·Q, then Q·(P + ¬P) (1). Final answer Q (1).")]},
   {"type": "mcq", "q": "Which expression is equivalent to A + A·B + B·0?",
    "options": ["A", "A + B", "A·B", "B"], "answer": 0,
    "why": "B·0 = 0 and X + 0 = X, then absorption A + A·B = A."}]},

  {"stage": "apply", "title": "Simplify, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "A student says ¬A + A·B = 1 because ¬A + A = 1. (a) Explain why the step is wrong. (b) Give the correct simplified expression and a truth-table row that proves the student's answer wrong.",
    "scheme": "(a) AND is done before OR, so the expression is ¬A + (A·B); A is part of an AND term, so there is no ¬A + A to cancel (1). (b) ¬A + B (1). A row where it is 0, e.g. A = 1, B = 0 gives 0, not 1 (1).",
    "followup": [("Write ¬A + A·B with brackets showing the order AND and OR are done in, then explain in one sentence what the brackets show.", 2,
                  "¬A + (A·B) (1). The AND is worked out first, so A is tied to B and can't pair with ¬A (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Using the rules of Boolean algebra, simplify A·¬B + B·C + A·B. Show your working.", "origMarks": 3,
    "candidate": "A·¬B + B·C + A·B\n= A + C + A·B   (¬B + B = 1)\n= A + C   (absorption)",
    "shown": "Final answer A + B·C (1). Working: factorise A·(¬B + B) (1); X + ¬X = 1 and X·1 = X (1). Working marks stop at the first incorrect step.",
    "exMark": 0,
    "scheme": "1 mark is given automatically for choosing 0/3. Marks for the explanation: says line 2 is wrong because ¬B and B are in different AND terms / AND binds first (1). Says marking stops there, so no later or final marks (1).",
    "comment": "Line 2 cancels ¬B + B across two AND terms. That is the first step and it is wrong, so no working marks, and the final answer A + C is wrong (correct: A + B·C)."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This worked answer has three mistakes. Find each one and write the correct version.",
    "text": "Simplify (A + B)·(A + ¬B).\nExpand: A·A + A·¬B + A·B + B·¬B.\nA·A = 2A, so this is 2A + A·¬B + A·B + B·¬B.\nB·¬B = 1, so we get 2A + A·(¬B + B) + 1.\nAnything + 1 = 1, so the answer is 1.",
    "scheme": "A·A = A, not 2A (1). B·¬B = 0, not 1 (1). The correct answer is A: A + A·(¬B + B) + 0 = A + A = A (1).",
    "followup": [("Detective task: one of your corrections may still mix up an AND rule with an OR rule. Write the AND rule and the OR rule for X with ¬X, and say which one applies to B·¬B.", 2,
                  "X·¬X = 0 and X + ¬X = 1 (1). B·¬B is an AND, so it is 0 (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Logic gates (Term 1)", "marks": 2,
    "q": "A circuit is built for A·B + A·¬B using two AND gates, a NOT gate and an OR gate. Explain how simplifying the expression changes the circuit, and give one benefit.",
    "scheme": "The expression simplifies to A, so the output can be wired straight to input A / no gates are needed (1). Benefit: fewer gates means lower cost, less power, less heat or a shorter delay (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Prove an identity", "marks": 3,
    "q": "Complete this C# program. It reads a choice 1, 2 or 3, then checks every row of the truth table for the pair of expressions L and R. "
         "It prints <b>Equivalent</b> if L and R match on all four rows, otherwise <b>Differ</b> followed by the first A and B values where they don't (rows in the order 00, 01, 10, 11).",
    "starter": "using System;\n\nclass Program\n{\n    static bool L(int n, bool a, bool b)\n    {\n        if (n == 1) return a || (a && b);       // A + A·B\n        if (n == 2) return (a && !b) || b;     // A·¬B + B\n        return !(a && b);                      // ¬(A·B)\n    }\n"
               "    static bool R(int n, bool a, bool b)\n    {\n        if (n == 1) return a;                  // A\n        if (n == 2) return a;                  // A (a student's claim)\n        return !a || !b;                       // ¬A + ¬B\n    }\n"
               "    static void Main()\n    {\n        int n = Convert.ToInt32(Console.ReadLine());\n        // loop A over 0 and 1, and B over 0 and 1\n        // if L and R differ, print \"Differ \" + A + \" \" + B (as 0s and 1s) and stop\n        Console.WriteLine(\"Equivalent\");\n    }\n}\n",
    "tests": [["1", "Equivalent"], ["2", "Differ 0 1"], ["3", "Equivalent"]],
    "scheme": "Nested loops (or equivalent) cover all four combinations of A and B in the order 00, 01, 10, 11 (1). Compares L and R for each row and prints Differ with the A and B values as 0/1, then stops (1). Prints Equivalent only when every row matches (1).",
    "followup": [("Your program found that A·¬B + B is not A. Using its output, explain which row breaks the claim and what the expression really simplifies to.", 2,
                  "A = 0, B = 1 gives 1 for A·¬B + B but 0 for A (1). It simplifies to A + B (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Write your own Boolean expression with three letters that simplifies to a single letter. It must need at least three different identities. Then write the full simplification, one line per step, naming each rule, and a truth table that proves your start and end match.",
    "criteria": ["The expression uses three letters and really simplifies to one letter", "At least three different identities are used, one per line", "Each line names the rule used",
                 "A truth table with all 8 rows shows the start and end expressions match"],
    "placeholder": "Start: ...",
    "scheme": "Expression with three letters that simplifies to one letter (1). Three different identities used correctly (1). Each step named (1). Correct 8-row truth table proving equivalence (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can apply the Boolean identities, including absorption, to simplify short expressions',
 'Students can simplify an expression by factorising, showing one named rule per line',
 'Students can spot an invalid step and explain why it breaks the order of operations']
CORE = {1: [1, 2, 4, 6, 7, 9], 2: [3, 5, 8], 3: [10]}
HELP = {
 8: ['Look for two terms that share most of their letters.', 'A·B·C + A·B·¬C share A·B, so factorise to A·B·(C + ¬C). C + ¬C = 1.', '<pre>A·B·C + A·B·¬C + A·¬B\n= A·B·(C + ¬C) + A·¬B     factorise\n= A·B + A·¬B             X + ¬X = 1, X·1 = X\n= A·(___)                 factorise\n= ___</pre>'],
 10: ['Put brackets in to show the order: AND is done before OR.', "¬A + A·B means ¬A + (A·B). The A is inside an AND, so it can't cancel with ¬A. Try A = 1, B = 0.", '<pre>A = 1, B = 0:  ¬A + A·B = 0 + (1·0) = ___\nCorrect simplification: ¬A + ___</pre>'],
 5: ["Check each line against a rule you know, such as absorption or X + ¬X = 1.", "B and ¬B only cancel when they are in the same kind of term, for example A·B + A·¬B. Also X + 1 = 1 and X·0 = 0."],
 6: ["Use X·1 = X, then X + 0 = X.", "The 1 and the 0 don't change anything."],
 7: ["This matches a rule: X·(X + Y).", "Absorption. Expand it: A·A + A·B = A + A·B = A."],
 11: ["Check each line in order. The first wrong line stops the working marks.", "¬B and B are in different AND terms, so they can't be cancelled like that.", "Line ___ is the first wrong step because ... Final answer should be ... Mark: ___ / 3"],
 12: ["Check A·A, B·¬B and the last step.", "A·A = A (no 2A in Boolean algebra). B·¬B = 0, not 1. Then A + 0 = A.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Simplify A·B + A·¬B first.", "It simplifies to A, so the circuit needs no gates at all: the output is just A.", "A·B + A·¬B simplifies to ___, so the circuit ... One benefit is ..."],
 14: ["Loop through the four rows with a and b each false then true.", "Compare L(n, a, b) with R(n, a, b). On the first mismatch, print Differ and the values, then return.", "<pre>bool[] vals = { false, true };\nforeach (bool a in vals)\n  foreach (bool b in vals)\n    if (L(n, a, b) != R(n, a, b))\n    {\n      // print Differ and a, b as 0 or 1\n      return;\n    }\nConsole.WriteLine(\"Equivalent\");</pre>"],
 15: ["Work backwards: start from a single letter and make it longer with rules you know.", "A = A·(B + ¬B) = A·B + A·¬B, then add a term that absorption will remove, such as A·B·C.", "Start: ...\n= ... (rule)\n= ... (rule)\nTruth table: A B C | start | end"],
}
