# A Level prep: absolute and relative error, overflow and underflow (AQA 7517 4.5.4.6, 4.5.4.9) and exam practice.
# Year 12 Paper 2, Term 3 Lesson 10. Build with: python3 _tools/build_gcse_prep.py a12-t3-l10
# Misconceptions from AQA 7517/2: most students couldn't name underflow, overflow and rounding, and confused overflow with
# stack overflow (June 2023 6.3 report); exponent off by one, 25 instead of 26, on a very large number (June 2025 12.5);
# dividing by the stored value instead of the true value in relative error; forgetting the percentage. Students who got
# 12.5 right almost all got the relative error (June 2025 12.6 report). Interleaving: L7 to L9; Term 1 two's complement.
# Every value is worked out by labcheck, so the build stops if one is wrong.
from fractions import Fraction as Fr
from labcheck import fp_is, fp_closest
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l10.mp4?v=1"
SPEC = "AQA 7517 4.5.4.6 Absolute and relative errors; 4.5.4.9 Underflow and overflow"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 10"
MINUTES = 10

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'

# AQA June 2025 12.5/12.6 (8-bit mantissa, 6-bit exponent) and June 2022 5.5 (8-bit, 4-bit)
assert fp_closest(43057152, "01010010", "011010", 8, 6) == 42991616
REL25 = Fr(43057152 - 42991616, 43057152) * 100; assert f"{float(REL25):.4f}" == "0.1522"
assert fp_closest(Fr("-0.22558594"), "10001100", "1110") == Fr("-0.2265625")
REL22 = abs(Fr("-0.2265625") - Fr("-0.22558594")) / Fr("0.22558594") * 100; assert f"{float(REL22):.2f}" == "0.43"
assert fp_closest(Fr(1, 3), "01010101", "1111") == Fr(85, 256)
assert fp_is("01010010", "011001", 21495808)   # mantissa right, exponent one too small (the 2025 error)

PAGE = {
 "title": "Floating point errors", "tint": "#E8EEF6",
 "ranks": ["Error Spotter", "Difference Taker", "Percentage Maker", "Overflow Catcher", "Exam Finisher"],
 "watch": {
  "heading": "Small error, big problem", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "Two values are each stored 0.5 away from their true value: 1000.5 is stored as 1000, and 2.5 is stored as 2. Which error matters more?",
              "options": ["2.5 stored as 2: 0.5 is a fifth of the value", "1000.5 stored as 1000: the number is bigger", "They matter equally: both are 0.5 out", "Neither: 0.5 is always small"], "answer": 0,
              "right": "Correct. The absolute error is 0.5 both times, but the relative error is 20% for 2.5 and only 0.05% for 1000.5.",
              "wrong": "Compare each error with the size of the number it belongs to."},
  "definition": "<p><b>Absolute error</b> = the difference between the true value and the stored value (always positive).</p>"
                "<p><b>Relative error</b> = absolute error ÷ the <b>true</b> value. Multiply by 100 for a percentage. It shows how big the error is compared with the number.</p>"
                "<p>Three things go wrong when a value is stored: <b>rounding</b> (it doesn't fit exactly, so the closest value is stored), "
                "<b>overflow</b> (it is too large for the bits available) and <b>underflow</b> (it is so close to zero that zero is stored).</p>",
  "defcheck": {"q": "In the relative error, what do you divide the absolute error by?", "options": ["The true value", "The stored value", "The number of bits", "100"], "answer": 0,
               "right": "Correct. Divide by the value that should have been stored.", "wrong": "Relative error compares the error with the number you were trying to store."}},
 "ideas": [
  {"tab": "Errors", "heading": "Absolute and relative error", "sub": "Two numbers that say different things.",
   "learn": [
    {"t": "flow", "h": "Relative error as a percentage", "steps": [["➖", "<b>Absolute error</b><br>|true − stored|"], ["➗", "<b>Divide</b><br>by |true|"], ["💯", "<b>× 100</b><br>for a percentage"], ["✏️", "<b>Round</b><br>to the places asked"]]},
    {"t": "read", "html": "<p><b>AQA June 2022 5.5:</b> −0.22558594 is stored as −0.2265625. Absolute error = 0.2265625 − 0.22558594 = 0.00097656. "
                          "Relative error = 0.00097656 ÷ 0.22558594 × 100 = <b>0.43%</b>.</p>"
                          "<p>The same absolute error matters more for a <b>small</b> number than a large one. For numbers <b>close to 1</b>, the absolute and relative errors are almost the same.</p>"},
    {"t": "mistake", "html": "dividing by the stored value, or leaving the answer as 0.0043 when the question asks for a percentage. Read the last line of the question again before writing the answer."}],
   "checks": [
    {"type": "input", "q": "1/3 is stored as 85/256 (0.33203125). What is the absolute error? Give it to 4 decimal places.", "accept": [0.0013], "tol": 0.00006,
     "right": "Correct. 0.33333… − 0.33203125 = 0.0013 to 4 decimal places.", "wrong": "Subtract the stored value from the true value."},
    {"type": "input", "q": "1000.5 is stored as 1000. What is the relative error as a percentage, to 2 decimal places?", "accept": [0.05], "tol": 0.004,
     "right": "Correct. 0.5 ÷ 1000.5 × 100 = 0.05%.", "wrong": "Absolute error 0.5, divide by the true value 1000.5, multiply by 100.",
     "hints": [[0.0005, "That is the relative error as a fraction. The question asks for a percentage."]]}]},
  {"tab": "Overflow", "heading": "Rounding, overflow and underflow", "sub": "Name the error from the situation.",
   "learn": [
    {"t": "compare", "h": "Three errors", "cols": [["Overflow", "🌊", ["result too large for the bits", "exponent would need to be bigger than its maximum", "e.g. 127 × 2 in 8-bit/4-bit"]],
                                                   ["Underflow", "🕳️", ["result too close to zero", "exponent would need to be smaller than its minimum", "stored as 0"]]]},
    {"t": "read", "html": "<p><b>Rounding error:</b> a value can't be represented exactly, so the closest value is stored, like 0.1 or 1/3. AQA also accepted <b>truncation</b> for this in June 2023.</p>"
                          "<p>In an 8-bit mantissa, 4-bit exponent system the largest value is 127. Any result above that overflows. The smallest positive normalised value is 1/512: a result such as 1/2048 underflows to 0.</p>"},
    {"t": "mistake", "html": "writing \"stack overflow\" for overflow. AQA June 2023 6.3 rejected it: a stack overflow is a full stack, not a number too large for its bits. Most students in 2023 couldn't name all three errors."}],
   "checks": [
    {"type": "choice", "q": "A calculation's result is so close to zero that zero is stored. What has happened?", "options": ["Underflow", "Overflow", "Stack overflow", "Truncation"], "answer": 0,
     "right": "Correct. The exponent can't go low enough.", "wrong": "Overflow is too big. This is too small."},
    {"type": "choice", "q": "Which value would overflow an 8-bit mantissa, 4-bit exponent system?", "options": ["200", "100", "−128", "0.001"], "answer": 0,
     "right": "Correct. The largest value is 127.", "wrong": "Work out the largest value: 0.1111111 × 2<sup>7</sup>."}]},
  {"tab": "Exam practice", "heading": "A very large number", "sub": "AQA June 2025 12.5 and 12.6.",
   "learn": [
    {"t": "read", "html": "<p>8-bit mantissa, <b>6-bit</b> exponent. Store 43 057 152 as closely as possible.</p>"
                          "<p>In binary it is 10 1001 0001 0000 0000 0000 0000 (26 bits). Normalised: 0.1010010001… × 2<sup>26</sup>. "
                          "Only 7 bits fit after the point: 0.1010010 = 2<sup>25</sup> + 2<sup>23</sup> + 2<sup>20</sup> = 42 991 616, which is 65 536 below. The next value up is much further away. "
                          "Exponent 26 = 011010, so the answer is " + FB("01010010", "011010") + ".</p>"
                          "<p>Relative error = 65 536 ÷ 43 057 152 × 100 = <b>0.1522%</b>.</p>"},
    {"t": "mistake", "html": "an exponent of 25. The number has 26 binary digits, so the point moves 26 places, not 25. AQA's June 2025 report named this as the commonest mistake."},
    {"t": "tip", "html": "count the binary digits of the whole number part: that count is the exponent for a positive normalised number."}],
   "checks": [
    {"type": "input", "q": "What exponent, in denary, is needed to store 1000 (1111101000 in binary) as a normalised floating point number?", "accept": [10], "right": "Correct. 10 binary digits: 0.1111101000 × 2<sup>10</sup>.", "wrong": "Count the binary digits.",
     "hints": [[9, "Count again: the point moves past all 10 digits."]]}]}],
 "labs": [
  {"kind": "fp", "title": "Big numbers bench (6-bit exponent)", "icon": "🌊", "m": 8, "e": 6,
   "intro": "<p>This bench uses the June 2025 format: an 8-bit mantissa and a <b>6-bit</b> exponent. Exponents now run from −32 to 31.</p>",
   "challenges": [
    {"text": "Store the closest value to 43 057 152.", "result": "closest", "value": 43057152},
    {"text": "Store 1000 exactly, normalised.", "result": "make", "value": 1000, "norm": True},
    {"text": "Store the largest value. Anything bigger overflows.", "result": "extreme", "which": "max"},
    {"text": "Store the smallest positive normalised value. Anything closer to zero underflows.", "result": "extreme", "which": "minpos"}],
   "explain": [{"q": "Your closest value to 43 057 152 was 42 991 616. Calculate the relative error as a percentage to 4 decimal places, showing your working.", "m": 2,
                "scheme": "Absolute error 43 057 152 − 42 991 616 = 65 536 (1). 65 536 ÷ 43 057 152 × 100 = 0.1522% (1). Dividing by the stored value gives 0.1524%: no second mark."}]}],
 "sort": {"heading": "Sort it: overflow or underflow?", "sub": "8-bit mantissa, 4-bit exponent: largest 127, smallest positive 1/512.",
  "a": "🌊 Overflow", "b": "🕳️ Underflow", "hint": "Too big or too close to zero.",
  "cards": [["100 + 100", "A", "200 is above 127."], ["64 × 4", "A", "256 is above 127."], ["−100 − 100", "A", "−200 is below −128: too large in size."], ["127 + 1", "A", "128 needs exponent 8, which 4 bits can't hold."],
            ["1/512 ÷ 4", "B", "1/2048 is below 1/512."], ["0.01 × 0.01", "B", "0.0001 is below 1/512."], ["1/256 ÷ 8", "B", "1/2048."], ["1/1000 × 1/1000", "B", "Far too close to zero."]]},
 "quiz": [
  ["Absolute error =", ["|true value − stored value|", "stored ÷ true", "true × 100", "stored − 1"], "The size of the difference."],
  ["Relative error =", ["absolute error ÷ |true value|", "absolute error ÷ stored value", "absolute error × true value", "true value ÷ absolute error"], "Compared with what should be stored."],
  ["The same absolute error matters most for", ["a very small number", "a very large number", "a number close to 1", "a negative number"], "The relative error is bigger."],
  ["For a number close to 1, absolute and relative errors are", ["almost the same", "very different", "always zero", "opposites"], "Dividing by about 1 changes little."],
  ["A result too large for the bits available is", ["overflow", "underflow", "stack overflow", "rounding"], "AQA rejected stack overflow."],
  ["A result so close to zero that 0 is stored is", ["underflow", "overflow", "truncation", "normalisation"], "The exponent can't go low enough."],
  ["A value that can't be stored exactly suffers", ["a rounding error", "overflow", "underflow", "stack overflow"], "AQA also accepted truncation."],
  ["43 057 152 normalised needs exponent", ["26", "25", "27", "8"], "26 binary digits."],
  ["43 057 152 stored as 42 991 616: absolute error", ["65 536", "65 535", "458 752", "0.1522"], "2^16."],
  ["The largest 6-bit two's complement exponent is", ["31", "63", "32", "15"], "011111."]],
 "exam": [
  {"m": 2, "q": "−0.22558594 is stored in floating point as −0.2265625. Calculate the relative error, as a percentage to 2 decimal places. Show your working.",
   "scheme": "Absolute error 0.00097656 (accept 0.000977) (1). Relative error 0.43% (1). (AQA June 2022 5.5.)"},
  {"m": 2, "q": "Name the type of error in each case: (a) the result is so close to zero that 0 is stored; (b) the result is too large to fit in the available bits; (c) a value can't be represented exactly.",
   "scheme": "1 mark for two correct, 2 for all three: (a) underflow; (b) overflow (reject stack overflow); (c) rounding (accept truncation). (AQA June 2023 6.3.)"},
  {"m": 3, "q": "Using an 8-bit mantissa and a 6-bit exponent, both two's complement, write the closest possible normalised representation of 43 057 152. Show your working.",
   "scheme": "Mantissa 01010010, exponent 011010 (3). If wrong, up to 2: binary 10 1001 0001 0000 0000 0000 0000 (1); needing 2^25 + 2^23 + 2^20 / closest value 42 991 616 (1); exponent 26 / 11010 or point moved 26 places (1); correct mantissa (1). (AQA June 2025 12.5.)"},
  {"m": 2, "q": "Compare the absolute and relative errors when 1000.5 is stored as 1000 and when 2.5 is stored as 2.",
   "scheme": "Absolute errors are the same: 0.5 (1). Relative errors differ: 0.05% for 1000.5 and 20% for 2.5, so the error matters far more for the small number (1)."}],
 "flips": [["Absolute error", "|true − stored|."],
           ["Relative error", "Absolute error ÷ |true value| (× 100 for %)."],
           ["Small numbers", "The same absolute error is a large relative error."],
           ["Close to 1", "Absolute and relative errors are about the same."],
           ["Overflow", "Too large for the bits: the exponent can't go high enough."],
           ["Underflow", "Too close to zero: stored as 0."],
           ["Rounding error", "Can't be stored exactly; closest value stored (accept truncation)."],
           ["Large number exponent", "Count the binary digits: 26 digits, exponent 26."]],
 "think": {"q": "A bank adds up millions of tiny interest payments, each stored with a small rounding error. In two or three sentences, explain why the total could be noticeably wrong even though each error is tiny, and suggest one way to reduce the problem.",
           "keys": ["add", "accumulate", "million", "round", "error", "precision", "integer", "pence", "fixed", "more bits"]}
}
