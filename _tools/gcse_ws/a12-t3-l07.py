# A Level worksheet: floating point representation (AQA 7517 4.5.4.4). Year 12 Paper 2, Term 3 Lesson 7.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l07
# Misconceptions targeted (AQA 7517/2 examiners' reports): moving the point the wrong way (June 2023 6.1, June 2024 4.2);
# -23.25 written as -23 then +0.25 (June 2023 6.2); padding a negative mantissa with 0s (June 2025 12.4); thinking a
# negative exponent makes the number negative. Interleaving (SoW): two's complement and fixed point from Term 1.
# EEF feedback: follow-up tasks on every 3+ mark answer; detective tasks ask students to find their own error.
# Every value and bit pattern is checked by labcheck.fp_is when the worksheet is built.
from labcheck import fp_is
COURSE = "alevel"
TITLE = "Floating point representation"
SPEC = "AQA 7517 4.5.4.4 Numbers with a fractional part (floating point)"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 7"
MINUTES = 50
EEF = True

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
for m, e, v in [("01011000", "0011", 5.5), ("01100000", "1110", 0.1875), ("10110000", "0010", -2.5), ("01101000", "1101", "13/128"),
                ("10100000", "1111", -0.375), ("10010100", "0011", -6.75), ("10100011", "0101", -23.25), ("10100101", "0101", -22.75),
                ("10110000", "1100", "-5/128"), ("01101100", "0011", 6.75), ("01001100", "0100", 9.5), ("10110100", "0100", -9.5)]:
    fp_is(m, e, v)

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.5.4.4: floating point numbers in a simplified mantissa + exponent format. In AQA questions both the mantissa and the "
    "exponent are two's complement, and the binary point is between the first and second mantissa bits, so the first mantissa bit is worth -1, then 1/2, 1/4 ... "
    "Value = mantissa x 2^exponent. A positive exponent moves the point right, a negative exponent moves it left (making the value closer to zero, not negative); "
    "the sign of the number comes only from the first mantissa bit. When a negative mantissa's point moves left, new bits on the left are copies of the sign bit (1s). "
    "To store a negative value: write the positive value in fixed point, convert the whole fixed point number to two's complement, then normalise (mantissa starts 1.0, "
    "positive ones start 0.1). Worked: 6.75 = 110.11 = 0.11011 x 2^3 -> 01101100 0011; -6.75 -> 1001.01 -> 1.00101 x 2^3 -> 10010100 0011; -23.25 -> 10100011 0101. "
    "AQA marking for conversions: full marks for the correct answer; if wrong, method marks for the correct mantissa and exponent in denary, the point shifted "
    "the right number of places, or answer = mantissa x 2^exponent used. Common errors (reports): point moved the wrong way (6.5 instead of 13/128, June 2023); "
    "-23 then +0.25 giving -22.75 (June 2023); padding with 0s instead of 1s for a negative mantissa (June 2025). Earlier: Term 1 fixed point and two's complement. "
    "Code tasks are in C#.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Mantissa and exponent are written as two groups of bits, for example 0.1011000 0011. "
          "Unless a question says otherwise the mantissa is 8 bits and the exponent 4 bits, both two's complement. Show your working in written answers: most of the marks are method marks.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["The value of a floating point number is mantissa × 2<sup>exponent</sup>.", True, "Both parts are two's complement in AQA questions."],
     ["A negative exponent makes the number negative.", False, "It moves the point left, so the number gets closer to zero."],
     ["The first bit of the mantissa is worth −1.", True, "The point sits straight after it."],
     ["The exponent 1110 is 14.", False, "Two's complement: −8 + 4 + 2 = −2."],
     ["A positive exponent moves the binary point to the right.", True, "The number gets bigger."],
     ["−23.25 can be stored by writing −23 in two's complement and then .01 for the 0.25.", False, "That gives −22.75: the fraction bits are positive."]]},
   {"type": "match", "q": "Match each 4-bit two's complement exponent to its value.",
    "pairs": [["0011", "3"], ["1101", "−3"], ["1110", "−2"], ["1000", "−8"], ["0111", "7"]]},
   {"type": "mcq", "q": "What is the mantissa <span class=\"fbx\">1.0100000</span> in denary?",
    "options": ["−0.75", "−0.25", "1.25", "0.75"], "answer": 0, "why": "−1 + ¼ = −0.75."},
   {"type": "cloze", "q": "Complete the rules.",
    "text": "The value is the {{mantissa}} multiplied by 2 to the power of the {{exponent}}. A negative exponent moves the point {{left}}, so the value gets closer to {{zero}}.",
    "bank": ["right", "negative", "denary", "one"],
    "why": "The exponent decides how far and which way the point moves; the first mantissa bit decides the sign."}]},

  {"stage": "challenge", "title": "Decode and build", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "🔢 Float to denary", "numeric": True, "marks": 1,
    "q": "Convert " + FB("01011000", "0011") + " to denary.", "accept": [5.5, "11/2"], "tol": 0, "why": "Exponent 3: 0.1011 becomes 101.1 = 5.5."},
   {"type": "quick", "tag": "binary", "tagText": "🔢 Float to denary", "numeric": True, "marks": 1,
    "q": "Convert " + FB("01100000", "1110") + " to denary. Give a decimal or a fraction.", "accept": [0.1875, "3/16"], "tol": 0, "why": "Exponent −2: 0.0011 = ⅛ + 1/16 = 0.1875."},
   {"type": "quick", "tag": "binary", "tagText": "🔢 Float to denary", "numeric": True, "marks": 1,
    "q": "Convert " + FB("10110000", "0010") + " to denary.", "accept": [-2.5, "−2.5", "-5/2"], "tol": 0, "why": "Mantissa −0.625 × 2<sup>2</sup> = −2.5."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "Calculate the denary equivalent of " + FB("01101000", "1101") + ". You should show your working.",
    "scheme": "13/128 or 0.1015625 (2). If the answer is wrong, 1 method mark for any of: mantissa 13/16 (0.8125) and exponent −3 both shown; the point shifted 3 places left (0.0001101); answer = mantissa × 2^exponent used with a correct mantissa or exponent. 6.5 (point moved right) scores 0 unless a method mark is shown. (AQA June 2023 6.1.)",
    "followup": [("Detective task: look at the direction you moved the point. Write the exponent 1101 in denary, then say which way the point moves and whether the value should end up bigger or smaller than the mantissa.", 2,
                  "Exponent −3 (1). The point moves left / the value is smaller than 0.8125 (it is 0.1015625) (1).")]},
   {"type": "mcq", "q": "What value is stored by " + FB("10100000", "1111") + "?",
    "options": ["−0.375", "−1.5", "0.125", "−0.75"], "answer": 0, "why": "Mantissa −0.75, exponent −1: −0.75 × ½ = −0.375."},
   {"type": "order", "q": "Put the steps for storing 6.75 in order.",
    "items": ["Write 6.75 in fixed point: 110.11", "Move the point so the mantissa starts 0.1: 0.11011", "The point moved 3 places left, so the exponent is 3", "Write the exponent as 0011", "Pad the mantissa to 8 bits: 0.1101100"]}]},

  {"stage": "apply", "title": "Store, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Write the floating point representation of −6.75 with a mantissa that starts 1.0. You should show your working.",
    "scheme": "Mantissa 10010100, exponent 0011 (3). If wrong, up to 2 method marks: +6.75 = 110.11 (1); −6.75 = 1001.01 (two's complement of the whole number) (1); exponent 3 / 0011 or point moved 3 places (1); correct mantissa (1).",
    "followup": [("Detective task: convert your answer back to denary. If it isn't −6.75, find the line where you made the number negative and check whether you converted the whole number, including the .11, in one go.", 2,
                  "Decodes their answer correctly (1). Identifies that the whole of 0110.11 must be two's complemented, giving 1001.01 (1)."),
                 ("Store −9.5 with a mantissa that starts 1.0, showing each step.", 3,
                  "+9.5 = 01001.1 (1). −9.5 = 10110.1 (1). Mantissa 10110100, exponent 0100 (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Write the normalised floating point representation of the decimal value −23.25 (8-bit mantissa, 4-bit exponent, both two's complement). You should show your working.", "origMarks": 3,
    "candidate": "23 = 10111, so −23 = 101001\n0.25 = .01\nso −23.25 = 101001.01\nmove the point 5 places: 1.0100101\nanswer: mantissa 10100101, exponent 0101",
    "shown": "3 marks for mantissa 10100011, exponent 0101. If wrong, up to 2 method marks: +23.25 as 10111.01 (1); −23.25 as 101000.11 (1); exponent 5 / 0101 or point shifted 5 places (1); correct mantissa (1).",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/3. Marks for the explanation: the exponent / 5-place shift is right, which earns the one method mark (1). The student wrote −23 then +.01, so the stored value is −22.75 and neither the −23.25 fixed point nor the mantissa mark is earned (1).",
    "comment": "One method mark for the exponent 5. The student converted −23 and then added .01, which is −22.75, so the fixed point and mantissa marks are lost. This was the commonest error in June 2023."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This worked answer has three mistakes. Find each one and write the correct version.",
    "text": "Convert 1.0110000 1100 to denary.\nMantissa: −1 + ½ + ¼ = −0.25.\nExponent: 1100 = 12.\nValue = −0.25 × 2<sup>12</sup> = −1024.\nIf the exponent had been negative, the answer would have been positive.",
    "scheme": "The mantissa is −1 + ¼ + ⅛ = −0.625 (1). The exponent is −4 (two's complement) (1). The value is −0.625 × 2^−4 = −5/128 (−0.0390625), and a negative exponent never changes the sign: the sign comes from the first mantissa bit (1).",
    "followup": [("Detective task: one of your corrections may still read a bit in the wrong place. Write the place values of the first four mantissa bits, then check your mantissa value again.", 2,
                  "−1, ½, ¼, ⅛ (1). 1.011 = −1 + ¼ + ⅛ = −0.625 (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Fixed point (Term 1)", "marks": 2,
    "q": "In Term 1 you stored numbers in 12-bit fixed point. Explain why a 12-bit floating point format (8-bit mantissa, 4-bit exponent) can store both 96 and 0.078125, when a single 12-bit fixed point format with the point in one place would find this hard.",
    "scheme": "In fixed point the point is in one place, so bits spent before the point (for 96) leave few after it (for 0.078125) / it can't do both (1). In floating point the exponent moves the point, so the same mantissa bits can hold a large or a small value: 96 = 0.11 × 2^7, 0.078125 = 0.101 × 2^−3 (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Decode a float", "marks": 3,
    "q": "Complete this C# program. It reads a mantissa and an exponent separated by a space, for example <b>01011000 0011</b>, and prints the denary value, here <b>5.5</b>. "
         "Both are two's complement and the point is after the first mantissa bit.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string[] parts = Console.ReadLine().Trim().Split(' ');\n        string m = parts[0], e = parts[1];\n\n"
               "        // 1. exponent: the first bit is worth -(2 to the power of (e.Length - 1)), the rest are 4, 2, 1 ...\n        int exponent = 0;\n\n"
               "        // 2. mantissa: the first bit is worth -1, the rest are 1/2, 1/4, 1/8 ...\n        double mantissa = 0;\n\n"
               "        // 3. value = mantissa x 2^exponent\n        Console.WriteLine(mantissa * Math.Pow(2, exponent));\n    }\n}\n",
    "tests": [["01011000 0011", "5.5"], ["01100000 1110", "0.1875"], ["10110000 0010", "-2.5"], ["01010010 011010", "42991616"]],
    "scheme": "Exponent worked out as two's complement, with the first bit negative and the length taken from the input (1). Mantissa worked out with the first bit worth −1 and later bits worth 1/2, 1/4 ... (1). Multiplies by 2^exponent and prints the correct value for positive and negative mantissas and exponents (1).",
    "followup": [("Your program uses e.Length. Explain why that matters for the last test, which uses a 6-bit exponent (AQA June 2025), and what value the first exponent bit has there.", 2,
                  "A 6-bit exponent has a first bit worth −32, not −8, so hard-coding 4 bits gives the wrong exponent (1). 011010 = 26 (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Write an exam question of your own that tests the −23 then +0.25 mistake. Choose a negative value with a fractional part that can be stored exactly (8-bit mantissa, 4-bit exponent). "
         "Give the correct answer with full working, then the wrong answer a student would get by making the mistake, and the value that wrong answer really stores.",
    "criteria": ["The value is negative, has a fractional part and can be stored exactly", "The correct mantissa and exponent, with working (positive value, two's complement, shift)",
                 "The wrong answer made by converting the whole number part and the fraction separately", "The value the wrong answer really stores, worked out"],
    "placeholder": "Value: ...",
    "scheme": "Negative value with a fraction that fits exactly (1). Correct normalised answer with working (1). Wrong answer built from the integer part then the fraction (1). The value the wrong answer stores, correctly worked out (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ["Students can convert a floating point number with a two's complement mantissa and exponent into denary",
 'Students can write a denary number in floating point form, including negative numbers']
CORE = {1: [1, 2, 3, 4, 5, 6, 7, 8, 9], 2: [10, 11]}
HELP = {
 8: ["Work out the exponent first: 1101 is a 4-bit two's complement number.", '1101 = −8 + 4 + 1 = −3, so move the binary point 3 places to the left.', '<pre>0.1101000 → move the point 3 left → 0.0001101\n= 1/16 + 1/32 + 1/128 = ___</pre>'],
 11: ['Write +6.75 in binary first, with a binary point.', "6.75 = 110.11. To make it negative, take the two's complement of the whole pattern with a 0 in front: 0110.11 becomes 1001.01.", '<pre>−6.75 = 1001.01\nMove the point so the mantissa starts 1.0: 1.00101 × 2^___\nMantissa 1.0010100   Exponent ____</pre>'],
 5: ["Work out the exponent first, then move the point that many places.", "Exponent 0011 = 3, so move the point 3 places right: 0101.1 = 5.5."],
 6: ["The exponent starts with 1, so it is negative.", "1110 = −2, so move the point 2 places left: 0.0011 = 3/16."],
 7: ["The mantissa starts with 1, so it is negative. Its first bit is worth −1.", "Mantissa 1.011 = −1 + ¼ + ⅛ = −0.625. Exponent 0010 = 2, so multiply by 4."],
 10: ["Start by writing the number in binary with a point.", "Then move the point so the mantissa starts 0.1, and count how far it moved."],
 12: ["Compare each line of working with the method marks.", "Writing −23 as 101001 and then adding .01 treats the whole and the fraction separately. −23.25 should be made from +23.25 all at once.", "Method marks earned: ... Lost because ... Mark: ___ / 3"],
 13: ["Check the mantissa value, the exponent value, and the last sentence.", "1.011 = −1 + ¼ + ⅛ = −0.625. 1100 is two's complement, so it is −4. A negative exponent makes the number smaller, not positive.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["In fixed point, the number of bits after the point never changes.", "96 needs bits before the point and 0.078125 needs bits after it. Floating point moves the point using the exponent.", "In fixed point, ... so ... Floating point can store both because ..."],
 15: ["Do the exponent first: add up the place values of each bit.", "For the exponent the first bit is worth −2^(length−1). For the mantissa the first bit is −1, then ½, ¼ and so on.", "<pre>for (int i = 0; i < e.Length; i++)\n    if (e[i] == '1') exponent += (i == 0 ? -(int)Math.Pow(2, e.Length - 1) : (int)Math.Pow(2, e.Length - 1 - i));\nfor (int i = 0; i < m.Length; i++)\n    if (m[i] == '1') mantissa += (i == 0 ? -1 : Math.Pow(2, -i));</pre>"],
 16: ["Choose a value such as −5.75 or −3.125 (fractions made of halves, quarters and eighths).", "Correct method: write the positive value in binary, take two's complement of the whole thing, then normalise. The mistake does the whole number and the fraction separately.", "Question: ... Correct answer: ... Wrong answer: ... The wrong answer really stores ..."],
}
