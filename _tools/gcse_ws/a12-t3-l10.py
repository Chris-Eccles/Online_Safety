# A Level worksheet: floating point errors, overflow and underflow, plus exam practice (AQA 7517 4.5.4.6, 4.5.4.9).
# Year 12 Paper 2, Term 3 Lesson 10. Build with: python3 _tools/build_gcse_ws.py a12-t3-l10
# Misconceptions targeted (AQA 7517/2): unable to name underflow, overflow and rounding, stack overflow for overflow (June
# 2023 6.3 report); exponent 25 instead of 26 for a very large number (June 2025 12.5 report); relative error divided by
# the stored value, left as a fraction, or a negative absolute error.
# Interleaving: Term 1 two's complement overflow; L7 to L9. EEF: follow-ups on every 3+ mark answer.
# Every value is worked out by labcheck when the worksheet is built.
from fractions import Fraction as Fr
from labcheck import fp_is, fp_closest
COURSE = "alevel"
TITLE = "Floating point errors and exam practice"
SPEC = "AQA 7517 4.5.4.6 Absolute and relative errors; 4.5.4.9 Underflow and overflow"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 10"
MINUTES = 50
EEF = True

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
assert fp_closest(43057152, "01010010", "011010", 8, 6) == 42991616 and fp_is("01010010", "011001", 21495808)
assert f"{float(Fr(65536, 43057152) * 100):.4f}" == "0.1522" and f"{float(Fr(65536, 42991616) * 100):.4f}" == "0.1524"
assert f"{float((Fr('0.2265625') - Fr('0.22558594')) / Fr('0.22558594') * 100):.2f}" == "0.43"
assert fp_closest(Fr(1, 3), "01010101", "1111") == Fr(85, 256)
A13 = Fr(1, 3) - Fr(85, 256); assert f"{float(A13):.4f}" == "0.0013" and f"{float(A13 / Fr(1, 3) * 100):.2f}" == "0.39"
assert f"{float(Fr(1, 2) / Fr(2001, 2) * 100):.2f}" == "0.05"

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.5.4.6 absolute and relative errors and 4.5.4.9 underflow and overflow, with floating point (mantissa and exponent both "
    "two's complement, normalised). Absolute error = |true value - stored value| (positive). Relative error = absolute error / |true value|, x 100 for a "
    "percentage; dividing by the stored value is wrong. The same absolute error is a larger relative error for a small number; for numbers close to 1 the absolute "
    "and relative errors are about equal. Overflow: a result too large for the available bits (exponent would exceed its maximum); reject 'stack overflow'. "
    "Underflow: a result so close to zero that zero is stored (exponent would go below its minimum). Rounding error: a value can't be represented exactly, so the "
    "closest is stored; accept truncation (AQA June 2023 6.3). 8-bit mantissa, 4-bit exponent: largest 127, smallest positive 1/512. Worked AQA examples: "
    "June 2022 5.5, -0.22558594 stored as -0.2265625: absolute 0.00097656, relative 0.43%. June 2025 12.5 (8-bit mantissa, 6-bit exponent): 43 057 152 = "
    "10 1001 0001 0000 0000 0000 0000 (26 bits) -> closest 0.1010010 x 2^26 = 42 991 616 (2^25 + 2^23 + 2^20), mantissa 01010010, exponent 011010; if wrong, "
    "method marks for the binary, the powers of 2 / 42 991 616, the exponent 26, the mantissa; commonest error exponent 25. 12.6 relative error 65 536 / 43 057 152 "
    "x 100 = 0.1522%. Earlier: Term 1 two's complement overflow (two positives adding to a negative). Code tasks are in C#.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Mantissa 8 bits and exponent 4 bits, both two's complement, unless a question says otherwise. "
          "In error calculations write the absolute error first, then divide by the true value. Check whether the question wants a percentage and how many decimal places.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["Absolute error is always positive.", True, "It is the size of the difference."],
     ["Relative error is the absolute error divided by the stored value.", False, "Divide by the true value."],
     ["The same absolute error matters more for a small number than a large one.", True, "The relative error is bigger."],
     ["Overflow and stack overflow mean the same thing.", False, "AQA rejected stack overflow in June 2023."],
     ["When underflow happens, zero is stored.", True, "The value is too close to zero for the exponent."],
     ["For numbers close to 1, absolute and relative errors are about the same.", True, "Dividing by about 1 changes little."]]},
   {"type": "match", "q": "Match each description to its name.",
    "pairs": [["A result too large for the available bits", "Overflow"], ["A result so close to zero that 0 is stored", "Underflow"], ["A value that can't be stored exactly", "Rounding error"],
              ["|true value − stored value|", "Absolute error"], ["Absolute error ÷ |true value|", "Relative error"]]},
   {"type": "mcq", "q": "Which calculation overflows an 8-bit mantissa, 4-bit exponent system?",
    "options": ["100 + 100", "100 − 100", "1/512 × 2", "−64 − 64"], "answer": 0, "why": "200 is above the largest value, 127. −128 fits exactly."},
   {"type": "cloze", "q": "Complete the method.",
    "text": "First find the {{absolute}} error by subtracting. Then divide it by the {{true}} value. Multiply by {{100}} to give a {{percentage}}.",
    "bank": ["stored", "relative", "2", "fraction"],
    "why": "Absolute first, divide by the true value, then × 100."}]},

  {"stage": "challenge", "title": "Calculate and convert", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "📏 Absolute error", "numeric": True, "marks": 1,
    "q": "1/3 is stored as 85/256 (0.33203125). What is the absolute error, to 4 decimal places?", "accept": [0.0013], "tol": 0.00005,
    "why": "0.333333… − 0.33203125 = 0.0013."},
   {"type": "quick", "tag": "binary", "tagText": "📏 Relative error", "numeric": True, "marks": 1,
    "q": "1000.5 is stored as 1000. What is the relative error as a percentage, to 2 decimal places?", "accept": [0.05], "tol": 0.005,
    "why": "0.5 ÷ 1000.5 × 100 = 0.05%."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "The closest representation of −0.22558594 stores −0.2265625. Calculate the relative error, as a percentage to 2 decimal places. You should show your working.",
    "scheme": "Absolute error 0.00097656 (accept 0.000977 or 0.00098) (1). Relative error 0.43% (1). (AQA June 2022 5.5.)"},
   {"type": "quick", "tag": "binary", "tagText": "🔢 Exponent", "numeric": True, "marks": 1,
    "q": "43 057 152 is 10 1001 0001 0000 0000 0000 0000 in binary. What exponent, in denary, does its normalised floating point form need?", "accept": [26], "tol": 0,
    "why": "26 binary digits, so the point moves 26 places: 0.1010010001… × 2<sup>26</sup>."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Using an 8-bit mantissa and a <b>6-bit</b> exponent, both two's complement, write the closest possible normalised floating point representation of 43 057 152. You should show your working.",
    "scheme": "Mantissa 01010010, exponent 011010 (3). If wrong, up to 2 method marks: binary 10 1001 0001 0000 0000 0000 0000 (1); identifying 2^25, 2^23 and 2^20 / closest value 42 991 616 (1); exponent 26 / 11010 or point moved 26 places (1); correct mantissa (1). (AQA June 2025 12.5.)",
    "followup": [("Detective task: count the binary digits of 43 057 152 in groups of four, then check your exponent. Explain how the exponent relates to the number of digits.", 2,
                  "26 digits (2 + 6 groups of 4) (1). For a positive normalised number the exponent equals the number of digits before the point, so 26 = 011010 (1).")]},
   {"type": "quick", "tag": "binary", "tagText": "📏 Relative error", "numeric": True, "marks": 1,
    "q": "Calculate the relative error when 43 057 152 is stored as 42 991 616, as a percentage to 4 decimal places.", "accept": [0.1522], "tol": 0.00005,
    "why": "65 536 ÷ 43 057 152 × 100 = 0.1522%. (AQA June 2025 12.6.)"}]},

  {"stage": "apply", "title": "Compare, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Compare absolute and relative errors for large numbers, small numbers and numbers close to 1. Use an absolute error of 0.5 in your examples.",
    "scheme": "Large number: an absolute error of 0.5 is a tiny relative error, e.g. 0.05% for 1000.5 (1). Small number: the same 0.5 is a large relative error, e.g. 20% for 2.5 (1). Close to 1 the absolute and relative errors are about the same size, because dividing by about 1 changes little (1).",
    "followup": [("Detective task: check your example for numbers close to 1. Work out the absolute and relative errors when 1.02 is stored as 1, and say whether they match.", 2,
                  "Absolute error 0.02 (1). Relative error 0.02 ÷ 1.02 = 0.0196, about the same as the absolute error (1)."),
                 ("Explain which of the two errors is more useful for judging whether a stored value is acceptable, with a reason.", 2,
                  "Relative error (1). It shows the error compared with the size of the value, so the same rule works for large and small numbers (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Using an 8-bit mantissa and a 6-bit exponent, both two's complement, write the closest possible normalised floating point representation of the decimal value 43 057 152. You should show your working.", "origMarks": 3,
    "candidate": "43 057 152 = 10 1001 0001 0000 0000 0000 0000\n= 0.1010010001… × 2^25\nMantissa 01010010\nExponent 011001",
    "shown": "3 marks for mantissa 01010010 and exponent 011010. If wrong, up to 2 method marks: the binary 10 1001 0001 0000 0000 0000 0000 (1); identifying 2^25, 2^23 and 2^20 / 42 991 616 (1); exponent 26 (1); correct mantissa (1).",
    "exMark": 2,
    "scheme": "1 mark is given automatically for choosing 2/3. Marks for the explanation: credit for the correct binary and the correct mantissa, so 2 method marks (1). The exponent is 25 instead of 26, so the answer stores 21 495 808 and the full 3 marks are lost (1).",
    "comment": "Binary correct and mantissa correct: 2 method marks. The exponent should be 26; 25 halves the value to 21 495 808. This was the commonest error in June 2025."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This worked answer has three mistakes. Find each one and write the correct version.",
    "text": "1/3 is stored as 85/256. Find the relative error as a percentage.\nAbsolute error = 85/256 − 1/3 = −0.0013\nRelative error = 0.0013 ÷ 0.33203125 = 0.0039\nAs a percentage: 0.0039%",
    "scheme": "Absolute error is the size of the difference, so it is positive: 0.0013 (1). Divide by the true value 1/3, not the stored value 0.33203125 (1). Multiply by 100 for a percentage: 0.39% (1).",
    "followup": [("Detective task: redo the calculation using fractions: 1/3 − 85/256 as one fraction, then divide by 1/3. Show that you get the same percentage.", 2,
                  "1/3 − 85/256 = 1/768 (1). (1/768) ÷ (1/3) = 3/768 = 1/256 = 0.39% (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Two's complement (Term 1)", "marks": 2,
    "q": "In Term 1, 01100000 + 01000000 in 8-bit two's complement gave 10100000. Explain why this is overflow, and how overflow shows up differently in a floating point number.",
    "scheme": "96 + 64 = 160 is above 127, the largest 8-bit two's complement value, so the result wraps to a negative number (1). In floating point the mantissa is renormalised and the exponent is increased; overflow happens when the exponent would go above its maximum (e.g. 7 in 4 bits) (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Relative error", "marks": 3,
    "q": "Complete this C# program. It reads the true value and the stored value, for example <b>43057152 42991616</b>, and prints the relative error as a percentage rounded to 4 decimal places, here <b>0.1522</b>. It must work for negative values too.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string[] parts = Console.ReadLine().Trim().Split(' ');\n        double trueValue = double.Parse(parts[0]), stored = double.Parse(parts[1]);\n\n"
               "        // absolute error, relative error, percentage\n        double percent = 0;\n\n        Console.WriteLine(Math.Round(percent, 4));\n    }\n}\n",
    "tests": [["43057152 42991616", "0.1522"], ["-0.22558594 -0.2265625", "0.4329"], ["1000.5 1000", "0.05"]],
    "scheme": "Absolute error as the absolute value of the difference (Math.Abs) (1). Divides by the absolute true value, not the stored value (1). Multiplies by 100 and prints the rounded percentage correctly for all tests, including negatives (1).",
    "followup": [("Change one line of your program so it divides by the stored value instead, and run the first test. Explain why the answer changes and which one AQA wants.", 2,
                  "It prints 0.1524 instead of 0.1522, because the stored value is smaller than the true value (1). AQA wants the true value / the value that should have been stored (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Write a three-part exam question of your own for the 8-bit mantissa, 4-bit exponent format: (a) a calculation that overflows, (b) one that underflows, (c) a value that has to be rounded, with its relative error. Then write a full mark scheme.",
    "criteria": ["A calculation whose result is above 127 or below −128", "A calculation whose result is closer to zero than 1/512", "A value that can't be stored exactly, with its closest representation",
                 "The relative error worked out as a percentage, with the method"],
    "placeholder": "(a) ...",
    "scheme": "Overflow example correct for this format (1). Underflow example correct for this format (1). A value with its correct closest normalised representation (1). Relative error correctly calculated as a percentage, dividing by the true value (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can calculate absolute and relative errors',
 'Students can explain overflow and underflow and store a large number as the closest possible value']
CORE = {1: [1, 4, 5, 6, 7, 10], 2: [2, 3, 8, 9, 11]}
HELP = {
 7: ['Absolute error is the difference between the true value and the stored value. Ignore the minus signs.', '0.2265625 − 0.22558594 = 0.00097656. Relative error = absolute error ÷ true value.', '<pre>relative error = 0.00097656 ÷ 0.22558594 × 100 = ___ %</pre>'],
 9: ['Use the binary from the question before: 10 1001 0001 0000 0000 0000 0000.', 'The mantissa holds 7 bits after the point, so keep the first 7 significant bits: 1010010. The point moves 26 places.', "<pre>Mantissa 0.1010010\nExponent 26 in 6-bit two's complement = ______</pre>"],
 5: ["Absolute error = the difference between the true value and the stored value.", "1/3 = 0.33333..., so subtract 0.33203125 and ignore the sign."],
 6: ["Relative error = absolute error ÷ true value.", "Absolute error 0.5. Divide by 1000.5, then multiply by 100 for a percentage."],
 8: ["Count the binary digits.", "The point moves to just before the first 1, so the exponent is the number of digits."],
 10: ["Find the absolute error first, then divide by the true value.", "43 057 152 − 42 991 616 = 65 536. Divide by 43 057 152 and multiply by 100."],
 11: ["Use the same absolute error, 0.5, for a big number, a small number and a number near 1.", "Relative error = 0.5 ÷ value. It is tiny for 1000, huge for 0.6, and about 0.5 for values near 1.", "For large numbers, ... For small numbers, ... For numbers close to 1, ..."],
 12: ["Compare each step with the method marks, especially the exponent.", "The value has 26 binary digits, so the exponent is 26, not 25.", "Marks earned: ... Lost because ... Mark: ___ / 3"],
 13: ["Check the sign of the absolute error, what you divide by, and the percentage.", "Absolute error is a size, so no minus sign. Divide by the true value (1/3). Multiply by 100 for a percentage.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["Two positive numbers added together gave a negative answer.", "The result is too big for 8 bits, so it wraps into the sign bit. In floating point, overflow means the exponent is too big to store.", "This is overflow because ... In floating point, overflow happens when ..."],
 15: ["Absolute error first, then relative, then percentage.", "Use Math.Abs so a negative true value still gives a positive error.", "<pre>double abs = Math.Abs(trueValue - stored);\ndouble rel = abs / Math.Abs(trueValue);\ndouble percent = rel * 100;</pre>"],
 16: ["The largest value is just under 128 and the smallest positive is 1/512 in this format.", "Overflow: a result over 127. Underflow: a result closer to zero than 1/512. Rounding: a value such as 0.1.", "(a) ... (b) ... (c) ... Mark scheme: ..."],
}
