# A Level worksheet: De Morgan's laws (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 5.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l05
# Misconceptions targeted (AQA 7517/2): De Morgan applied first and brackets dropped, so AND binds first (June 2025 13
# report); NOTs over different parts cancelled, ¬(¬A + ¬B·C) to A + B·¬C (June 2023 9.3 report); letters negated but the
# operator kept; a last De Morgan step missed, ¬A·¬C left unsimplified (June 2025 13 mark scheme rejects it).
# Interleaving (SoW: logic returns, gate to expression): NAND and NOR gates, identities from Lesson 4.
# EEF feedback: follow-up tasks on every 3+ mark answer; detective tasks ask students to find their own error.
# Notation: ¬ for NOT and · for AND everywhere, because the AI marker reads the text with HTML stripped.
COURSE = "alevel"
TITLE = "De Morgan's laws"
SPEC = "AQA 7517 4.6.5.1 Using Boolean algebra"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 5"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.6.5.1: De Morgan's laws. Notation here: ¬ is NOT, · is AND, + is OR. ¬(A·B) = ¬A + ¬B (NAND) and "
    "¬(A + B) = ¬A·¬B (NOR); they extend to any number of terms and work on whole terms: ¬(A·B + C) = ¬(A·B)·¬C = (¬A + ¬B)·¬C. Method: break the line, "
    "change the sign. Precedence NOT, AND, OR: when ANDs become ORs, brackets must be added to keep the meaning. Two NOTs cancel only when they cover "
    "exactly the same thing: ¬(¬A + ¬B·C) = A·(B + ¬C), not A + B·¬C (June 2023 9.3 report). The laws work backwards: ¬A·¬C = ¬(A + C), which has fewer "
    "operators; AQA June 2025 13 rejected ¬A·¬C as a final answer. June 2025 report: applying De Morgan first without brackets was the commonest error; "
    "students who did easier identities first did better. 4-mark simplifications: 1 mark final answer, up to 3 for working (De Morgan, simplifying "
    "identity, expand/factorise), stopping at the first wrong step; June 2023 and 2024 capped working at 2 with no De Morgan step. "
    "Earlier: identities from Lesson 4 (X + ¬X = 1, X·1 = X, absorption, A + ¬A·B = A + B); NAND and NOR gates from Term 1.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Write NOT as ¬ and AND as ·. After every De Morgan step, check two things: did every sign under the bar change, and are the brackets still there?",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["¬(A·B) = ¬A + ¬B", True, "NAND: break the line, change the sign."],
     ["¬(A + B) = ¬A + ¬B", False, "The sign must change: ¬A·¬B."],
     ["¬(A·B·C) = ¬A + ¬B + ¬C", True, "The law works for any number of letters."],
     ["¬(¬A + ¬B) = A + B", False, "The NOTs cancel but the + becomes ·: A·B."],
     ["¬A·¬C can be written with fewer operators.", True, "¬(A + C) uses 2 instead of 3."],
     ["De Morgan's laws only work on single letters, not on terms like A·B.", False, "¬(A·B + C) = ¬(A·B)·¬C, treating A·B as one term."]]},
   {"type": "match", "q": "Match each expression to its De Morgan form.",
    "pairs": [["¬(A·B)", "¬A + ¬B"], ["¬(A + B)", "¬A·¬B"], ["¬(A + B + C)", "¬A·¬B·¬C"], ["¬(¬A·B)", "A + ¬B"], ["¬A·¬C", "¬(A + C)"]]},
   {"type": "mcq", "q": "Which gate does ¬A + ¬B describe?",
    "options": ["NAND", "NOR", "XOR", "OR"], "answer": 0,
    "why": "¬A + ¬B = ¬(A·B), which is NOT AND."},
   {"type": "cloze", "q": "Complete the method.",
    "text": "To apply De Morgan's law, {{break}} the line over each term and {{change}} the sign under it: every AND becomes {{OR}}. Because AND binds before OR, you must add {{brackets}}.",
    "bank": ["cancel", "keep", "XOR", "letters"],
    "why": "Break the line, change the sign, keep the meaning with brackets."}]},

  {"stage": "challenge", "title": "Break it, keep it", "qs": [
   {"type": "sort", "q": "Is each De Morgan step right or wrong?",
    "bins": ["Right", "Wrong"],
    "items": [["¬(A·B + C) → (¬A + ¬B)·¬C", 0, "Brackets kept."], ["¬(A·B + C) → ¬A + ¬B·¬C", 1, "Brackets lost: AND now binds first."],
              ["¬(¬A + B) → A·¬B", 0, "Line broken, sign changed, double NOT cancelled."], ["¬(¬A + ¬B·C) → A + B·¬C", 1, "Signs not changed; should be A·(B + ¬C)."],
              ["¬(A + B·C) → ¬A·(¬B + ¬C)", 0, "Correct, with brackets."], ["¬(A·B) → ¬A·¬B", 1, "The sign didn't change."]]},
   {"type": "quick", "tag": "binary", "tagText": "✂️ De Morgan", "marks": 1,
    "q": "Rewrite ¬A·¬C with one NOT. Type the answer.", "accept": ["¬(A+C)", "¬(C+A)", "~(A+C)", "!(A+C)", "NOT(A+C)", "NOT (A OR C)", "(A+C)'"], "why": "De Morgan backwards: two NOTed letters joined by AND are a NOR."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Use De Morgan's laws to write ¬(A·B + ¬C·D) with every NOT on a single letter. Show each step.",
    "scheme": "¬(A·B)·¬(¬C·D), the top-level + broken and changed to · (1). (¬A + ¬B) for ¬(A·B) and (C + ¬D) for ¬(¬C·D), with the double NOT cancelled (1). Final answer (¬A + ¬B)·(C + ¬D) with both brackets (1).",
    "followup": [("Detective task: test your final answer with A = 1, B = 1, C = 1, D = 1. Work out the original expression and your answer for that row. If they differ, find the line where the brackets went missing and fix it.", 2,
                  "Original: ¬(1 + 0) = 0; correct answer (0 + 0)·(1 + 0) = 0 (1). Identifies a missing bracket or unchanged sign and corrects it to (¬A + ¬B)·(C + ¬D) (1)."),
                 ("Apply De Morgan's laws to ¬(¬A·B + C·¬D), one step per line.", 3,
                  "¬(¬A·B)·¬(C·¬D) (1). (A + ¬B) and (¬C + D) (1). (A + ¬B)·(¬C + D) with brackets (1).")]},
   {"type": "mcq", "q": "¬(¬A + ¬B·C) =",
    "options": ["A·(B + ¬C)", "A + B·¬C", "A·B·¬C", "¬A·(B + C)"], "answer": 0,
    "why": "Break the outer bar: ¬¬A·¬(¬B·C) = A·(B + ¬C). Flipping each NOT (A + B·¬C) was the June 2023 error."}]},

  {"stage": "apply", "title": "Simplify, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "Using the rules of Boolean algebra, simplify ¬(¬A + B) + A·B. Show your working, one step per line, naming each rule.",
    "scheme": "Final answer A (1). Working, 1 each up to 3: De Morgan ¬(¬A + B) = ¬¬A·¬B = A·¬B (1); factorise A·¬B + A·B = A·(¬B + B) (1); ¬B + B = 1 and A·1 = A (1). Marking of working stops at the first incorrect step.",
    "followup": [("Detective task: find the line where you first broke the bar. Check that the + under it became · and that the double NOT on A was cancelled correctly. Rewrite that line if needed and explain the rule.", 2,
                  "¬(¬A + B) = A·¬B: + becomes · and ¬¬A = A (1). Explains break the line, change the sign / only matching NOTs cancel (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Using the rules of Boolean algebra, simplify ¬(A·B + ¬A·C). Show your working.", "origMarks": 3,
    "candidate": "¬(A·B + ¬A·C)\n= ¬A + ¬B·A + ¬C   (De Morgan)\n= ¬A + ¬C   (¬B·A cancels)",
    "shown": "Correct first step (¬A + ¬B)·(A + ¬C) or equivalent (1). Expanding and simplifying, e.g. ¬A·¬C + A·¬B + ¬B·¬C (1). Final answer ¬A·¬C + A·¬B (1). Working marks stop at the first incorrect step.",
    "exMark": 0,
    "scheme": "1 mark is given automatically for choosing 0/3. Marks for the explanation: the first line drops the brackets, so AND binds first and the line is wrong (1). Marking stops there, so the later step and final answer get nothing (1).",
    "comment": "The very first line applies De Morgan without brackets: (¬A + ¬B)·(A + ¬C) is needed. This is the error AQA's June 2025 report described. Nothing after it can be credited."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This explanation has three mistakes. Find each one and write the correct version.",
    "text": "De Morgan's law says ¬(A + B) = ¬A + ¬B, so a NOR gate is the same as an OR gate with NOT gates on its inputs. "
            "To simplify ¬(¬A·¬B), cancel all the NOTs to get A·B. "
            "Finally, ¬A·¬C is already as simple as it can be, because it has no brackets.",
    "scheme": "¬(A + B) = ¬A·¬B: the sign changes, so NOR is an AND gate with NOTed inputs (1). ¬(¬A·¬B) = A + B: the · becomes + (1). ¬A·¬C can be written ¬(A + C), with fewer operators (1).",
    "followup": [("Detective task: one of your corrections may still keep a sign the same. For each of your three corrections, say which operator was under the bar before and which it became.", 2,
                  "+ became · in the first and · became + in the second (1). In the third, ¬A·¬C has · which becomes + inside ¬(A + C) (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Logic gates (Term 1)", "marks": 2,
    "q": "A design needs an OR gate but only NAND gates are available. Use De Morgan's laws to explain how A + B can be made from NAND gates.",
    "scheme": "A + B = ¬(¬A·¬B), by De Morgan and ¬¬X = X (1). ¬A and ¬B come from NAND gates with both inputs joined (¬(A·A) = ¬A), and a third NAND gives ¬(¬A·¬B) (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Apply De Morgan", "marks": 3,
    "q": "Complete this C# program. It reads a NOT-ed bracket with letters joined by one kind of operator, for example <b>¬(A.B.C)</b> or <b>¬(A+B)</b>, and prints the De Morgan form with a NOT on each letter, e.g. <b>¬A+¬B+¬C</b> or <b>¬A.¬B</b>.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string s = Console.ReadLine().Trim();\n        string inside = s.Substring(2, s.Length - 3);   // the letters and operators inside ¬( )\n"
               "        // find which operator is used inside: '.' or '+'\n        // build the answer: put ¬ before every letter and swap each '.' for '+' (or '+' for '.')\n        string answer = \"\";\n\n        Console.WriteLine(answer);\n    }\n}\n",
    "tests": [["¬(A.B)", "¬A+¬B"], ["¬(A+B)", "¬A.¬B"], ["¬(A.B.C)", "¬A+¬B+¬C"], ["¬(P+Q+R)", "¬P.¬Q.¬R"]],
    "scheme": "Works out which operator is inside the bracket (1). Puts ¬ before every letter (1). Swaps the operator, so the output matches De Morgan's law for any number of letters (1).",
    "followup": [("Your program only handles one kind of operator. Explain why it would give a wrong answer for ¬(A.B+C) if it just swapped every operator, and give the correct result.", 2,
                  "Swapping every operator gives ¬A+¬B.¬C, which loses the brackets, so AND binds first and the meaning changes (1). Correct: (¬A+¬B).¬C (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Write a 'beat the teacher' question of your own for next year's class: a Boolean expression with a long bar, and a wrong worked answer that contains two of the classic De Morgan mistakes. Then write the correct working.",
    "criteria": ["The expression needs at least one De Morgan step", "The wrong answer contains two different classic mistakes (sign not changed, brackets lost, NOTs cancelled over different parts, stopping at ¬A·¬C)",
                 "Each mistake is labelled with the rule it breaks", "The correct working is right, one line per step"],
    "placeholder": "Expression: ...",
    "scheme": "Expression that needs De Morgan (1). Two different classic mistakes in the wrong answer (1). Each labelled with the rule broken (1). Correct working that is accurate throughout (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ["Students can apply De Morgan's laws to break a NOT over an AND or an OR",
 "Students can use De Morgan's laws in a longer simplification, showing each step"]
CORE = {1: [1, 2, 3, 4, 6], 2: [5, 7, 8, 9]}
HELP = {
 7: ['Start with the bar over the whole expression. The top-level operator is the + between A·B and ¬C·D.', 'Break the bar and change the sign: ¬(A·B + ¬C·D) = ¬(A·B)·¬(¬C·D). Then use De Morgan on each bracket.', '<pre>¬(A·B + ¬C·D)\n= ¬(A·B)·¬(¬C·D)\n= (¬A + ¬B)·(___ + ___)     the double NOT cancels</pre>'],
 9: ['Deal with the NOT bracket first, using De Morgan.', '¬(¬A + B) = ¬¬A·¬B = A·¬B. Now you have A·¬B + A·B: what do the two terms share?', '<pre>¬(¬A + B) + A·B\n= A·¬B + A·B         De Morgan\n= A·(___ + ___)      factorise\n= ___                X + ¬X = 1, X·1 = X</pre>'],
 5: ["De Morgan: break the bar, change the sign. Keep brackets round anything that was grouped.", "Check three things in each line: was the sign changed, were brackets kept, were double NOTs cancelled correctly."],
 6: ["Both letters have a NOT and are joined by AND.", "Join the bar, change the sign: ¬A·¬C becomes ¬(A + C)."],
 10: ["Check the very first line. Working marks stop at the first wrong step.", "¬(A·B + ¬A·C) should become (¬A + ¬B)·(A + ¬C). The brackets were dropped.", "The first wrong line is ___ because ... So the mark is ___ / 3"],
 11: ["Check the sign in the law, the NOTs, and whether ¬A·¬C is finished.", "¬(A + B) = ¬A·¬B. ¬(¬A·¬B) = A + B. ¬A·¬C can be written with fewer operators as ¬(A + C).", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 12: ["NAND is ¬(X·Y). Use De Morgan on ¬(¬A·¬B).", "¬(¬A·¬B) = A + B. A NAND with both inputs the same makes a NOT gate.", "Make ¬A with a NAND gate by ..., make ¬B the same way, then NAND them: ¬(¬A·¬B) = ___ by De Morgan."],
 13: ["Find the operator first: check if inside contains '.'.", "Go through inside one character at a time. Letters get ¬ in front. The operator gets swapped.", "<pre>bool isAnd = inside.Contains(\".\");\nforeach (char c in inside)\n{\n    if (c == '.') answer += \"+\";\n    else if (c == '+') answer += \".\";\n    else answer += \"¬\" + c;\n}</pre>"],
 14: ["Pick an expression with a long bar over an AND and an OR, such as ¬(A·B + C).", "Classic mistakes: not changing the sign, losing the brackets, cancelling NOTs over different parts, stopping at ¬A·¬C.", "Expression: ... Wrong answer: ... Mistake 1 (rule broken): ... Mistake 2: ... Correct working: ..."],
}
