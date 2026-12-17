# A Level worksheet: range, precision and rounding (AQA 7517 4.5.4.5, 4.5.4.7). Year 12 Paper 2, Term 3 Lesson 9.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l09
# Misconceptions targeted (AQA 7517/2): most negative number of an unfamiliar format, under half correct, often using the
# most negative exponent (June 2024 4.5); "add more bits to the mantissa" when the total is fixed (June 2023 6.4);
# truncating instead of finding the closest value, and the wrong shift (June 2024 4.3); muddling fixed and floating point
# (June 2024 4.1). Interleaving: Term 1 fixed point; L7 and L8. EEF: follow-ups on every 3+ mark answer.
# Every range figure and closest value is worked out by labcheck when the worksheet is built.
from fractions import Fraction as Fr
from labcheck import fp_is, fp_closest, fp_extremes
COURSE = "alevel"
TITLE = "Range, precision and rounding"
SPEC = "AQA 7517 4.5.4.5 Rounding errors; 4.5.4.7 Range and precision"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 9"
MINUTES = 50
EEF = True

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
X84, X93, X106, X85, X102 = fp_extremes(8, 4), fp_extremes(9, 3), fp_extremes(10, 6), fp_extremes(8, 5), fp_extremes(10, 2)
assert (X84["max"], X84["mostneg"], X84["minpos"]) == (127, -128, Fr(1, 512))
assert X93["max"] == Fr(255, 32) and X93["mostneg"] == -8 and X106["mostneg"] == -2 ** 31 and X106["max"] == 2143289344 and X85["mostneg"] == -32768
assert X102["max"] == Fr(511, 256) and X102["minpos"] == Fr(1, 8)
fp_closest(0.1, "01100110", "1101"); fp_closest(Fr(817, 64), "01100110", "0100"); fp_closest(3.3, "01101010", "0010")
fp_is("01100110", "0100", 12.75); fp_is("01101001", "0010", "105/32")

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.5.4.5 rounding errors and 4.5.4.7 range and precision, using a normalised floating point format with mantissa and "
    "exponent both two's complement (point after the first mantissa bit). Precision is set by the number of mantissa bits; range mostly by the exponent bits. "
    "With a fixed total, moving bits from the exponent to the mantissa gives more precision and less range; an implied bit (not storing one of the two bits "
    "either side of the point in a normalised number) also adds precision (AQA June 2023 6.4; 'add more bits to the mantissa' alone is not enough). "
    "8-bit mantissa, 4-bit exponent: largest 0.1111111 x 2^7 = 127; most negative 1.0000000 x 2^7 = -128; smallest positive normalised 0.1 x 2^-8 = 1/512. "
    "Most negative of any format = -1 x 2^(largest exponent): 10-bit mantissa, 6-bit exponent gives -2^31 = -2147483648 (June 2024 4.5). "
    "Fixed v floating in the same bits (June 2024 4.1): fixed point arithmetic usually faster; fixed point can store some numbers more precisely; floating point "
    "has a bigger range and can store values closer to zero; fixed point does not use a mantissa and exponent. Rounding: values that are not a binary fraction "
    "that fits (e.g. 0.1, which recurs in binary) are stored as the closest value; compare the value below and the value above. 12.765625 -> closest "
    "0.1100110 0100 = 12.75 (June 2024 4.3); 3 more mantissa bits would store it exactly (4.4). 0.1 -> 0.1100110 1101 = 51/512. Code tasks are in C#.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Mantissa 8 bits and exponent 4 bits, both two's complement, unless a question says otherwise. "
          "Type bit patterns with a space between mantissa and exponent. For range questions, write down the mantissa and exponent you used: they earn the method mark.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure? (Same total number of bits each time.)",
    "statements": [
     ["More exponent bits give a bigger range.", True, "The point can move further."],
     ["More mantissa bits give a bigger range.", False, "They give more precision."],
     ["Calculations on fixed point numbers are usually faster than on floating point.", True, "No exponent to handle."],
     ["Fixed point numbers use a mantissa and an exponent.", False, "That is floating point (AQA June 2024 4.1 B)."],
     ["Floating point can store positive values closer to zero than fixed point.", True, "A large negative exponent."],
     ["With enough bits, 0.1 can be stored exactly in binary.", False, "It recurs in binary, like ⅓ in denary."]]},
   {"type": "match", "q": "8-bit mantissa, 4-bit exponent. Match each description to its value.",
    "pairs": [["Largest value", "127"], ["Most negative value", "−128"], ["Smallest positive normalised value", "1/512"], ["Largest exponent", "7"], ["Most negative exponent", "−8"]]},
   {"type": "mcq", "q": "How could the format be changed to store numbers more precisely without changing the total number of bits? (AQA June 2023 6.4)",
    "options": ["Move a bit from the exponent to the mantissa", "Add a bit to the mantissa", "Move a bit from the mantissa to the exponent", "Use fixed point for the exponent"], "answer": 0,
    "why": "'Add more bits to the mantissa' was not enough: the total has to stay the same."},
   {"type": "cloze", "q": "Complete the rules.",
    "text": "The number of {{mantissa}} bits sets the precision. The number of {{exponent}} bits sets the range. The most negative value is −1 × 2 to the power of the {{largest}} exponent. A value that doesn't fit is stored as the {{closest}} value.",
    "bank": ["smallest", "first", "sign", "rounded-down"],
    "why": "Precision from the mantissa, range from the exponent; rounding picks the nearer neighbour."}]},

  {"stage": "challenge", "title": "Limits and closest values", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "📏 Range", "numeric": True, "marks": 1,
    "q": "A format has a 9-bit mantissa and a 3-bit exponent. What is the largest value? Give a decimal or a fraction.", "accept": [7.96875, "255/32"], "tol": 0,
    "why": "0.11111111 × 2<sup>3</sup> = 255/32 = 7.96875."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "A system uses a normalised floating point format with an 8-bit mantissa and a 5-bit exponent, both two's complement. What is the most negative number it can represent? You should show your working.",
    "scheme": "−32 768 / −2^15 / −1 × 2^15 (2). If wrong, 1 method mark for mantissa 1.0000000 and exponent 01111 both shown. Using the most negative exponent (−2^−16) scores 0 unless the mantissa mark is shown with the right exponent. (Style of AQA June 2024 4.5.)"},
   {"type": "quick", "tag": "binary", "tagText": "🎯 Closest value", "marks": 1,
    "q": "Write the closest normalised representation of 0.1.", "accept": ["0.1100110 1101", "01100110 1101", "0.1100110, 1101", "01100110, 1101"],
    "why": "0.1 = 0.000110011… = 0.1100110011… × 2<sup>−3</sup>. The next bit is 0, so rounding down is closer: 51/512."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "The decimal number 12.765625 cannot be represented exactly in this floating point system. Write the closest possible normalised representation. You should show your working.",
    "scheme": "Mantissa 01100110, exponent 0100 (3). If wrong, up to 2 method marks: 1100.110001 (1); rounded to 1100.110 (1); mantissa 0.1100110 (1); exponent 4 / 100 or point shifted 4 places (1). (AQA June 2024 4.3.)",
    "followup": [("Detective task: write the value just below and the value just above 12.765625 that this format can store, and show which is closer.", 2,
                  "12.75 (0.1100110) and 12.875 (0.1100111) (1). 12.765625 − 12.75 = 0.015625 is less than 0.109375, so 12.75 is closer (1).")]},
   {"type": "quick", "tag": "binary", "tagText": "🎯 Precision", "numeric": True, "marks": 1,
    "q": "What is the smallest number of bits that would need to be added to the mantissa so that 12.765625 could be represented exactly?", "accept": [3], "tol": 0,
    "why": "0.1100110001 needs 10 bits after the point; there are 7. (AQA June 2024 4.4.)"}]},

  {"stage": "apply", "title": "Compare, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "A 12-bit format can be split as an 8-bit mantissa with a 4-bit exponent, or a 10-bit mantissa with a 2-bit exponent. Compare the two splits, using the largest value and the smallest positive value of each.",
    "scheme": "8/4: largest 127, smallest positive 1/512 (1). 10/2: largest just under 2 (511/256), smallest positive 1/8 (1). 10/2 is more precise (9 bits after the point instead of 7) but has a much smaller range; 8/4 has the bigger range (1).",
    "followup": [("Detective task: check your figures for the 10/2 split. Write its largest and most negative exponents first, then rebuild the largest value.", 2,
                  "A 2-bit exponent runs from −2 to 1 (1). Largest value 0.111111111 × 2^1 = 511/256, just under 2 (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "A system uses a normalised floating point representation with a 10-bit mantissa and a 6-bit exponent, both two's complement. In decimal, what is the most negative number this system could represent? You should show your working.", "origMarks": 2,
    "candidate": "Most negative mantissa = 1.000000000 = −1\nMost negative exponent = 100000 = −32\nMost negative number = −1 × 2^−32",
    "shown": "2 marks for −2 147 483 648 / −2^31 / −1 × 2^31. If wrong, 1 method mark for giving the most negative mantissa 1.000000000 and exponent 011111.",
    "exMark": 0,
    "scheme": "1 mark is given automatically for choosing 0/2. Marks for the explanation: the method mark needs both the mantissa and the exponent 011111; the mantissa is right but the exponent is wrong (1). −2^−32 is a tiny number close to zero, not the most negative; the largest exponent (31) is needed (1).",
    "comment": "The mantissa is right, but the most negative exponent was used, giving a value very close to zero. The method mark needs both parts, so 0 marks. Just under half of students got this right in June 2024."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This revision note has three mistakes. Find each one and write the correct version.",
    "text": "Fixed point or floating point, in the same number of bits:\n• Floating point is always more precise than fixed point.\n• Fixed point stores values as a mantissa and an exponent.\n• Floating point calculations are usually faster, because the point moves.\n• Floating point has the bigger range.",
    "scheme": "Fixed point can store some values more precisely than floating point (floating point is not always more precise) (1). Fixed point has no mantissa or exponent; that is floating point (1). Fixed point calculations are usually faster; floating point is slower because mantissa and exponent are handled separately (1).",
    "followup": [("Detective task: for the precision statement, give a value that 12-bit fixed point with 8 bits after the point stores exactly but 8-bit mantissa, 4-bit exponent floating point can't.", 2,
                  "A value needing more than 7 significant bits after the leading one, e.g. 0.10000001 in binary (0.50390625) (1). Explanation: the float has only 7 bits after the point in the mantissa, the fixed point format has 8 (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Fixed point (Term 1)", "marks": 2,
    "q": "A sensor gives readings from 0.002 up to 100. Explain why a 12-bit fixed point format would struggle to store both ends of this range, and why floating point copes.",
    "scheme": "Fixed point: storing 100 needs about 7 bits before the point (8 with a sign bit), leaving too few after it to get near 0.002 / the point can't be in the right place for both (1). Floating point: the exponent moves the point, so 100 and 0.002 can both be stored with the same mantissa bits / bigger range (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Find the range", "marks": 3,
    "q": "Complete this C# program. It reads the number of mantissa bits and exponent bits, for example <b>8 4</b>, and prints the largest value and the most negative value of that normalised format, separated by a space: here <b>127 -128</b>.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string[] parts = Console.ReadLine().Trim().Split(' ');\n        int m = int.Parse(parts[0]), e = int.Parse(parts[1]);\n\n"
               "        // largest exponent with e bits in two's complement\n        int maxExp = 0;\n\n"
               "        // largest mantissa: 0.111...1 (m - 1 ones after the point)\n        double maxMant = 0;\n\n"
               "        Console.WriteLine((maxMant * Math.Pow(2, maxExp)) + \" \" + (-1 * Math.Pow(2, maxExp)));\n    }\n}\n",
    "tests": [["8 4", "127 -128"], ["9 3", "7.96875 -8"], ["10 6", "2143289344 -2147483648"]],
    "scheme": "Largest exponent worked out as 2^(e−1) − 1 (1). Largest mantissa worked out as 1 − 2^−(m−1) (1). Both values printed correctly for every format (1).",
    "followup": [("Add the smallest positive normalised value to your output and explain which mantissa and exponent give it.", 2,
                  "Mantissa 0.1000… = ½ and the most negative exponent −2^(e−1) (1). Value ½ × 2^(−2^(e−1)), e.g. 1/512 for 8/4 (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Design a 16-bit floating point format for a weather station that records temperatures from −60 °C to 60 °C to within 0.05 °C. Choose how many bits go to the mantissa and the exponent, and justify your choice with the largest value and the precision your format gives.",
    "criteria": ["A split of exactly 16 bits", "The largest value worked out and shown to cover 60", "The precision (the gap between values near 60) worked out and compared with 0.05",
                 "A reason why moving one bit the other way would be worse"],
    "placeholder": "Mantissa: ... bits, exponent: ... bits",
    "scheme": "Split totals 16 bits (1). Largest value calculated and at least 60 (1). Precision near 60 calculated and judged against 0.05 (e.g. 12-bit mantissa, 4-bit exponent: largest just under 128, gap near 60 is 2^6 × 2^−11 = 1/32 = 0.03125, which meets 0.05) (1). Trade-off explained: one more exponent bit makes the gap near 60 1/16 = 0.0625, too coarse; one fewer gives a largest value under 8, too small (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can explain how the split between mantissa and exponent affects range and precision',
 'Students can find the closest representation of a number and explain the rounding error']
CORE = {1: [1, 2, 3, 4, 5, 10], 2: [6, 7, 8, 9]}
HELP = {
 8: ['Convert the whole number part and the fraction part separately.', '12 = 1100 and 0.765625 = 0.110001, so 12.765625 = 1100.110001. The mantissa only has room for 7 bits after the sign bit.', '<pre>1100.110001 → keep 7 bits: 1100.110\nMantissa 0.1100110   Exponent: the point moves ___ places → ____</pre>'],
 10: ['Work out the largest and the smallest positive value for one split before you start the other.', '8/4: the biggest exponent is 7, so 0.1111111 × 2^7 = 127. 10/2: the biggest exponent is only 1.', '<pre>        largest   smallest positive\n8/4     127       0.1000000 × 2^-8 = ___\n10/2    ___       0.100000000 × 2^-2 = ___</pre>'],
 5: ["Largest value: biggest positive mantissa times the biggest exponent.", "Mantissa 0.11111111 = 255/256. Exponent 011 = 3, so multiply by 8."],
 6: ["The most negative value uses the most negative mantissa and the largest positive exponent.", "Mantissa 1.0000000 = −1. The largest 5-bit two's complement exponent is 01111.", "Most negative mantissa = ___ Largest exponent = ___ So the value is −1 × 2^___ = ___"],
 7: ["0.1 can't be stored exactly. Write it as a mantissa between 0.5 and 1 times a power of 2.", "0.1 = 0.8 × 2^−3. Find the 7-bit binary fraction closest to 0.8."],
 9: ["Write 12.765625 in binary first.", "Count how many bits from the first 1 to the last 1, then add the sign bit. Compare with the 8 bits you have."],
 11: ["Check the mantissa and the exponent the student chose.", "For the most negative number you want −1 times the biggest power of 2, so the exponent should be the largest positive one, 011111.", "The mantissa is ___ because ... The exponent should be ___ because ... Mark: ___ / 2"],
 12: ["Check each bullet: precision, what is stored as mantissa and exponent, and speed.", "Fixed point can be more precise for the same bits. Floating point uses mantissa and exponent. Fixed point calculations are faster.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Think about how many bits 100 needs before the point and 0.002 needs after it.", "With the point fixed, bits used for big numbers can't also be used for small ones.", "In 12-bit fixed point, ... Floating point copes because the exponent ..."],
 14: ["Largest exponent with e bits: 2^(e−1) − 1.", "Largest mantissa: 1 − 2^−(m−1). Most negative mantissa is −1. Both use the largest exponent.", "<pre>int maxExp = (int)Math.Pow(2, e - 1) - 1;\ndouble maxMant = 1 - Math.Pow(2, -(m - 1));</pre>"],
 15: ["The exponent sets the range and the mantissa sets the precision.", "To reach 60 you need an exponent of at least 6. Then check the gap between values near 60 with the mantissa bits left.", "Mantissa: ___ bits, exponent: ___ bits. Largest value: ... Gap near 60: ... Moving one bit the other way would ..."],
}
