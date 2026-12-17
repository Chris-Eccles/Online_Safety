# A Level worksheet: Boolean simplification exam practice (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 6.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l06
# Built on the 4-mark AQA 7517/2 simplifications: June 2023 9.3 (A), June 2024 6.3 (A ⊕ B), June 2025 13 (¬(A + C)).
# Misconceptions targeted (examiners' reports): De Morgan first without brackets (2025); ¬B + B cancelled too early (2023);
# NOTs over different parts cancelled (2023); stopping at ¬A·¬C or ¬A·B + A·¬B (2024, 2025 mark schemes); jumps too big to
# earn method marks (2025). Interleaving (SoW): truth tables and circuits (Term 1), E-R keys (Lesson 1) as distant recall.
# EEF feedback: follow-up tasks on every 3+ mark answer; detective tasks ask students to find their own error.
# Notation: ¬ for NOT, · for AND, ⊕ for XOR everywhere, because the AI marker reads the text with HTML stripped.
COURSE = "alevel"
TITLE = "Boolean simplification: exam practice"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 6"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.6.5.1: simplify Boolean expressions with identities and De Morgan's laws. Notation: ¬ NOT, · AND, + OR, ⊕ XOR. "
    "Precedence NOT, AND, OR. AQA 4-mark simplifications: 1 mark for the final answer; up to 3 for working, one per correct application of De Morgan's laws "
    "(with any NOTs that then cancel), of an identity other than cancelling NOTs that makes the expression simpler, or of expanding/factorising; working is "
    "credited until the first incorrect step; June 2023 and June 2024 capped working at 2 with no successful De Morgan step. Simpler means logically "
    "equivalent with fewer logical operators. Past answers: June 2023 9.3 A·¬B + B·¬(¬A + ¬B·C) = A. June 2024 6.3 ¬A·(B·C·D + B·C·¬D + B) + ¬(¬A + B) "
    "= A ⊕ B (accept ¬A·B + A·¬B). June 2025 13 ¬(A·B + ¬A·C + B·C + ¬B·A) = ¬(A + C) (reject ¬A·¬C). Report errors: De Morgan first without brackets; "
    "¬B + B cancelled across AND terms; NOTs over different parts cancelled; missing the final De Morgan step; jumps too big. Useful results: "
    "A + ¬A·B = A + B; A + A·B = A; ¬A·B + A·¬B = A ⊕ B.")

WS = {
 "intro": "Exam conditions for Apply: one line per step, name the rule, and count the operators in your last line. Write NOT as ¬, AND as · and XOR as ⊕.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["In a 4-mark AQA simplification, the final answer is worth 1 mark.", True, "Up to 3 marks are for working."],
     ["Examiners keep giving working marks after a wrong step if later steps are right.", False, "Marking stops at the first incorrect step."],
     ["¬A·¬C was accepted as the final answer in June 2025.", False, "Rejected: ¬(A + C) has fewer operators."],
     ["¬A·B + A·¬B = A ⊕ B", True, "1 exactly when A and B differ."],
     ["Cancelling ¬¬A on its own earns a working mark.", False, "AQA excludes cancelling NOTs as an identity mark."],
     ["A + ¬A·B = A + B", True, "If A is 0, B is left; if A is 1, the answer is 1."]]},
   {"type": "match", "q": "Match each past paper to its expected final answer.",
    "pairs": [["June 2023 9.3", "A"], ["June 2024 6.3", "A ⊕ B"], ["June 2025 13", "¬(A + C)"], ["June 2022 3.3", "A·B + C"]]},
   {"type": "order", "q": "Put this route through A·B + A·¬B + ¬A·C in order.",
    "items": ["A·B + A·¬B + ¬A·C", "A·(B + ¬B) + ¬A·C   (factorise)", "A·1 + ¬A·C   (X + ¬X = 1)", "A + ¬A·C   (X·1 = X)", "A + C   (A + ¬A·B = A + B)"]},
   {"type": "mcq", "q": "Which step does NOT earn a working mark?",
    "options": ["Rewriting A·B as B·A", "Factorising A·B + A·C", "¬(A + B) → ¬A·¬B", "A·B·1 → A·B"], "answer": 0,
    "why": "Swapping the order is true but doesn't make the expression simpler, expand, factorise or use De Morgan."}]},

  {"stage": "challenge", "title": "Past paper pieces", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "🧮 Simplify", "marks": 1,
    "q": "Simplify A + ¬A·C. Type the answer.", "accept": ["A+C", "C+A", "A OR C"], "why": "A + ¬A·B = A + B."},
   {"type": "quick", "tag": "binary", "tagText": "🧮 Simplify", "marks": 1,
    "q": "Simplify B·C·D + B·C·¬D + B. Type the answer.", "accept": ["B"], "why": "Factorise B·C·(D + ¬D) = B·C, then B·C + B = B (absorption). This is the first part of June 2024 6.3."},
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "AQA June 2023 9.3. Using the rules of Boolean algebra, simplify A·¬B + B·¬(¬A + ¬B·C). Show your working.",
    "scheme": "Final answer A (1). Working, 1 each up to 3 (2 if De Morgan is used twice at once): De Morgan ¬(¬A + ¬B·C) = A·¬(¬B·C) (1); De Morgan ¬(¬B·C) = B + ¬C (1); expand or factorise, e.g. A·(¬B + B·(B + ¬C)) or A·(¬B + B + B·¬C) (1); ¬B + B = 1, X + 1 = 1 / X·1 = X. Max 2 for working with no De Morgan step. Marking stops at the first incorrect step; ¬B + B cancelled on line 1 is incorrect.",
    "followup": [("Detective task: find the first line of your working where a NOT covered more than one letter. Check that you broke it with De Morgan rather than flipping every NOT inside, and rewrite that line if needed.", 2,
                  "Identifies ¬(¬A + ¬B·C) (1). Rewrites it correctly as A·(B + ¬C) / A·¬(¬B·C) (1).")]},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "A student's final line for June 2025 13 was ¬A·¬C. Explain why the final-answer mark was not given.",
    "scheme": "De Morgan's law gives ¬A·¬C = ¬(A + C) (1). ¬(A + C) uses fewer operators (2 rather than 3), so ¬A·¬C is not fully simplified / AQA rejected it (1)."}]},

  {"stage": "apply", "title": "Full questions, judged", "qs": [
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "AQA June 2024 6.3. Using the rules of Boolean algebra, simplify ¬A·(B·C·D + B·C·¬D + B) + ¬(¬A + B). Show your working.",
    "scheme": "Final answer A ⊕ B; accept ¬A·B + A·¬B; accept XOR for ⊕ (1). Working, 1 each up to 3: factorise B·C·(D + ¬D) (1); X + ¬X = 1 / X·1 = X / absorption B·C + B = B (1); De Morgan ¬(¬A + B) = A·¬B (1). Max 2 for working with no De Morgan step. Marking stops at the first incorrect step.",
    "followup": [("Your last line may be ¬A·B + A·¬B. Explain when this expression is 1, name the gate that does exactly that, and count the operators before and after.", 2,
                  "It is 1 exactly when A and B are different, which is XOR, A ⊕ B (1). 5 operators become 1 (1)."),
                 ("Simplify ¬B·(A·C + A·¬C + A) + ¬(¬B + A), one line per step.", 3,
                  "Factorise A·(C + ¬C) and simplify A·1 + A = A, giving ¬B·A (1). De Morgan ¬(¬B + A) = B·¬A (1). A·¬B + ¬A·B = A ⊕ B (1).")]},
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "AQA June 2025 13. Using the rules of Boolean algebra, simplify ¬(A·B + ¬A·C + B·C + ¬B·A). Show your working.",
    "scheme": "Final answer ¬(A + C); reject ¬A·¬C (1). Working, 1 each up to 3: factorise A·(B + ¬B) (1); X + ¬X = 1 and X·1 = X giving A + ¬A·C + B·C (1); A + ¬A·C = A + C, or a correct De Morgan step that keeps brackets (1); C + B·C = C (absorption). Marking stops at the first incorrect step; De Morgan on the outer bar without brackets is incorrect.",
    "followup": [("Detective task: if you broke the outer bar first, write your line with the brackets AQA said were needed: one bracket per term. If you didn't, explain in one sentence why leaving the bar until last made the question easier.", 2,
                  "(¬A + ¬B)·(A + ¬C)·(¬B + ¬C)·(B + ¬A) (1); or: simplifying inside first leaves a short expression, so only one De Morgan step is needed at the end (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Using the rules of Boolean algebra, simplify ¬(A·B + ¬A·C + B·C + ¬B·A). Show your working.", "origMarks": 4,
    "candidate": "A·B + ¬B·A = A·(B + ¬B) = A   (factorise, X + ¬X = 1)\nso ¬(A + ¬A·C + B·C)\n= ¬(A + C + B·C)   (A + ¬A·C = A + C)\n= ¬(A + C)   (absorption)\n= ¬A·¬C   (De Morgan)",
    "shown": "Final answer ¬(A + C); reject ¬A·¬C (1). Working up to 3: factorise A·(B + ¬B) (1); X + ¬X = 1 / X·1 = X (1); A + ¬A·C = A + C or a correct De Morgan step (1). Max 3 overall if any incorrect working.",
    "exMark": 3,
    "scheme": "1 mark is given automatically for choosing 3/4. Marks for the explanation: credits the working steps, which are all correct, for 3 (1). Withholds the answer mark because ¬A·¬C has more operators than ¬(A + C) / was rejected (1).",
    "comment": "All the working is correct, so 3 working marks. The student went one step too far: the last line turned ¬(A + C) into ¬A·¬C, which has more operators, so the answer mark is lost."},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Truth tables (Term 1)", "marks": 2,
    "q": "Give one way, other than Boolean algebra, of proving that ¬(A·B + ¬A·C + B·C + ¬B·A) and ¬(A + C) are equivalent, and say why it proves it.",
    "scheme": "Draw a truth table for both expressions over all 8 combinations of A, B and C (1). If the outputs match on every row the expressions are equivalent, because every possible input has been tested (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Count operators", "marks": 3,
    "q": "AQA calls the expression with fewer logical operators simpler. Complete this C# program: it reads an expression such as <b>¬A.¬C</b> and prints how many operators it uses. NOT (¬), AND (.), OR (+) and XOR (^) each count as one; letters and brackets don't.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string e = Console.ReadLine().Trim();\n        int count = 0;\n        // look at each character of e and add 1 for every ¬ . + or ^\n\n        Console.WriteLine(count);\n    }\n}\n",
    "tests": [["¬A.¬C", "3"], ["¬(A+C)", "2"], ["¬A.B+A.¬B", "5"], ["A^B", "1"]],
    "scheme": "Loops through every character of the expression (1). Counts ¬, ., + and ^ (and not letters or brackets) (1). Prints the right total for all the examples (1).",
    "followup": [("Use your program's counts to explain which of ¬A·¬C and ¬(A + C) AQA wants as a final answer, and why.", 2,
                  "¬A·¬C has 3 operators and ¬(A + C) has 2 (1). AQA wants ¬(A + C) because a simpler expression is equivalent with fewer operators (1).")]}]},

  {"stage": "create", "title": "Check your own work", "qs": [
   {"type": "create", "marks": 4, "rows": 8,
    "q": "Go back to your answer to the June 2024 or June 2025 question. Mark it against the mark scheme rules: 1 for the answer, up to 3 for working, stopping at the first wrong step. Write the mark you would give, the line where marks stop (if any), and the one habit you will change before the next simplification.",
    "criteria": ["States a mark out of 4 with the answer mark and working marks separated", "Names the first incorrect line, or says why every line is correct",
                 "Checks the final line for fewer operators (XOR or a last De Morgan step)", "Names one specific habit to change, linked to a rule"],
    "placeholder": "Question: ... My mark: .../4 because ...",
    "scheme": "Mark out of 4 split into answer and working (1). Identifies the first incorrect line or justifies all lines (1). Checks the final line for fewer operators (1). One specific habit linked to a rule, e.g. keep brackets after De Morgan (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can lay out a Boolean simplification so that it earns every working mark',
 "Students can simplify past-paper expressions using factorising, absorption and De Morgan's laws"]
CORE = {1: [1, 3, 4, 8], 2: [2, 5, 6, 7, 9, 10]}
HELP = {
 7: ['Two NOTs are hidden inside the bracket. Use De Morgan on the outer bar first.', '¬(¬A + ¬B·C) = A·¬(¬B·C), then ¬(¬B·C) = B + ¬C. Then take A out as a common factor.', '<pre>A·¬B + B·¬(¬A + ¬B·C)\n= A·¬B + B·A·¬(¬B·C)      De Morgan\n= A·¬B + A·B·(B + ¬C)      De Morgan\n= A·(¬B + B·(B + ¬C))     factorise\n= A·(___) = ___</pre>'],
 9: ['Work on the bracket first: B·C·D + B·C·¬D + B.', 'B·C·(D + ¬D) = B·C, and B·C + B = B by absorption. Then use De Morgan on ¬(¬A + B).', '<pre>¬A·(B·C·D + B·C·¬D + B) + ¬(¬A + B)\n= ¬A·(B·C + B) + ¬(¬A + B)\n= ¬A·B + ¬(¬A + B)         absorption\n= ¬A·B + ___               De Morgan\n= ___</pre>'],
 10: ['Leave the outer bar alone at first and simplify what is inside it.', 'A·B + ¬B·A = A·(B + ¬B) = A. Then A + ¬A·C = A + C, and B·C is absorbed by C.', '<pre>¬(A·B + ¬A·C + B·C + ¬B·A)\n= ¬(A + ¬A·C + B·C)\n= ¬(A + C + B·C)\n= ¬(___)    keep the brackets under the bar</pre>'],
 3: ["Start with the original expression and end with the shortest one.", "The first move is to factorise the two terms that share A."],
 5: ["This is one of the identities: X + ¬X·Y.", "X + ¬X·Y = X + Y."],
 6: ["Factorise the first two terms, then look at what is left.", "B·C·D + B·C·¬D = B·C. Then B·C + B is absorption."],
 8: ["Count the operators in ¬A·¬C and in ¬(A + C).", "AQA wants the form with fewer operators. ¬A·¬C has three, ¬(A + C) has two.", "The mark was not given because ..."],
 11: ["Check each line of working, then check the final line against the scheme.", "All the working is right, but the scheme rejects ¬A·¬C as a final answer.", "Working: ___ / 3 because ... Final answer: ___ / 1 because ... Total: ___ / 4"],
 12: ["Think about the method you used in Term 1 to compare two circuits.", "A truth table checks every possible input. If the outputs match on every row, the expressions are equivalent.", "You could ... This proves it because ..."],
 13: ["Loop through every character of e.", "Add 1 to count if the character is ¬, ., + or ^.", "<pre>foreach (char c in e)\n{\n    if (c == '¬' || c == '.' || c == '+' || c == '^') count++;\n}</pre>"],
 14: ["Find your answer to the past paper question and the mark scheme rules.", "Check each line in order and stop at the first wrong one. Then check whether the last line has the fewest operators.", "Question: ... My mark: ___ / 4 (answer ___, working ___) because ... Marks stop at line ... Habit to change: ..."],
}
