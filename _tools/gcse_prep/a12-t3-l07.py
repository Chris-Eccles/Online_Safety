# A Level prep: floating point representation (AQA 7517 4.5.4.4). Year 12 Paper 2, Term 3 Lesson 7.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l07
# Misconceptions from AQA 7517/2 examiners' reports: moving the binary point the wrong way (June 2023 6.1, 6.5 instead of
# 13/128; June 2024 4.2); writing -23.25 as -23 followed by +0.25, which gives -22.75 (June 2023 6.2); padding a negative
# mantissa with 0s when the point moves left (June 2025 12.4, +21/256 instead of -11/256). Interleaving (SoW): two's
# complement and fixed point from Term 1. Every value on this page is worked out by labcheck.fp_is, so the build stops
# if one is wrong.
from labcheck import fp_is
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l07.mp4?v=1"
SPEC = "AQA 7517 4.5.4.4 Numbers with a fractional part (floating point)"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 7"
MINUTES = 10

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
def T(m, e): return f"{m[0]}.{m[1:]} {e}"   # plain text form for quiz options and the marker

fp_is("01011000", "0011", 5.5); fp_is("01100000", "1110", 0.1875); fp_is("10110000", "0010", -2.5); fp_is("01101100", "0011", 6.75)
fp_is("10010100", "0011", -6.75); fp_is("01101000", "1101", "13/128"); fp_is("10100011", "0101", -23.25); fp_is("10100000", "1111", -0.375)
fp_is("01001000", "0100", 9); fp_is("10011000", "0101", -26); fp_is("01010000", "1101", 0.078125); fp_is("10110000", "1100", "-5/128")

PAGE = {
 "title": "Floating point representation", "tint": "#E8EEF6",
 "ranks": ["Bit Counter", "Point Mover", "Mantissa Reader", "Exponent Wrangler", "Float Builder"],
 "watch": {
  "heading": "A binary point that moves", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A number is stored as mantissa <span class=\"fbx\">0.1011000</span> and exponent <span class=\"fbx\">0011</span>, which is 3. What is it in denary?",
              "options": ["5.5", "0.6875", "0.0859375", "88"], "answer": 0,
              "right": "Correct. The exponent 3 moves the binary point 3 places right: 0.1011 becomes 101.1, which is 4 + 1 + 0.5 = 5.5.",
              "wrong": "The mantissa 0.1011 is 0.6875. The exponent says how far the point moves, and a positive exponent moves it right."},
  "definition": "<p>A <b>floating point</b> number is stored in two parts: a <b>mantissa</b> and an <b>exponent</b>. Its value is <b>mantissa × 2<sup>exponent</sup></b>.</p>"
                "<p>In AQA questions both parts are <b>two's complement</b>, and the binary point sits between the first and second bits of the mantissa. "
                "So the first mantissa bit is worth −1 and the rest are worth ½, ¼, ⅛ and so on. The exponent is a whole number: in 4 bits it runs from −8 to 7.</p>"
                "<p>The exponent says how many places the point moves: <b>right</b> if it is positive, <b>left</b> if it is negative. "
                "That is why it is called floating point: the same 8 mantissa bits can hold 5.5 or 0.0859375.</p>",
  "defcheck": {"q": "With an 8-bit mantissa, what is the place value of the very first mantissa bit?", "options": ["−1", "½", "−128", "1"], "answer": 0,
               "right": "Correct. It is the sign bit of a two's complement fixed point number with the point after it, so it is worth −1.",
               "wrong": "The point sits straight after the first bit, and in two's complement the leftmost bit is negative."}},
 "ideas": [
  {"tab": "Two parts", "heading": "Mantissa and exponent", "sub": "Read each part on its own first.",
   "learn": [
    {"t": "read", "html": "<p>AQA's usual format is an <b>8-bit mantissa</b> and a <b>4-bit exponent</b>, written as two sets of boxes, for example " + FB("01011000", "0011") + ".</p>"
                          "<p>The mantissa is a two's complement <b>fixed point</b> number with the point after the first bit, exactly like Term 1's fixed point but with one bit before the point.</p>"},
    {"t": "compare", "h": "Place values", "cols": [["Mantissa (8 bits)", "🔢", ["−1 . ½ ¼ ⅛ 1/16 1/32 1/64 1/128", "0.1100000 = ½ + ¼ = 0.75", "1.0100000 = −1 + ¼ = −0.75"]],
                                                   ["Exponent (4 bits)", "📏", ["−8 4 2 1", "0011 = 3", "1110 = −8 + 4 + 2 = −2"]]]},
    {"t": "tip", "html": "work out the exponent in denary before you touch the mantissa. It tells you how far, and which way, the point moves."}],
   "checks": [
    {"type": "input", "q": "What is the mantissa <span class=\"fbx\">0.1100000</span> in denary?", "accept": [0.75], "right": "Correct: ½ + ¼.", "wrong": "Add the place values ½, ¼, ⅛… for each 1 after the point.",
     "hints": [[96, "That treats the bits as a whole number. The point sits after the first bit."]]},
    {"type": "input", "q": "What is the exponent <span class=\"fbx\">1110</span> in denary?", "accept": [-2], "right": "Correct: −8 + 4 + 2 = −2.", "wrong": "The leftmost exponent bit is worth −8.",
     "hints": [[14, "That reads it as unsigned. The exponent is two's complement, so 1110 is negative."]]},
    {"type": "choice", "q": "What is the mantissa <span class=\"fbx\">1.0100000</span> in denary?", "options": ["−0.75", "−0.25", "1.25", "0.75"], "answer": 0,
     "right": "Correct. −1 + ¼ = −0.75.", "wrong": "The first bit is worth −1, then add ¼ for the other 1."}]},
  {"tab": "Decoding", "heading": "Floating point to denary", "sub": "Exponent first, then move the point.",
   "learn": [
    {"t": "flow", "h": "Three steps", "steps": [["📏", "<b>Exponent</b><br>to denary"], ["↔️", "<b>Move the point</b><br>right if +, left if −"], ["🔢", "<b>Read it</b><br>as fixed point"]]},
    {"t": "read", "html": "<p><b>Positive exponent:</b> " + FB("01011000", "0011") + ". Exponent 3, so 0.1011000 becomes 0101.1000 = 4 + 1 + ½ = <b>5.5</b>.</p>"
                          "<p><b>Negative exponent:</b> " + FB("01100000", "1110") + ". Exponent −2, so the point moves 2 places left: 0.0011 = ⅛ + 1/16 = <b>0.1875</b>.</p>"
                          "<p><b>Negative mantissa:</b> " + FB("10110000", "0010") + ". Exponent 2: 101.10000. The leftmost bit is now worth −4, so it is −4 + 1 + ½ = <b>−2.5</b>. "
                          "You can also do mantissa × 2<sup>exponent</sup>: −0.625 × 4 = −2.5.</p>"},
    {"t": "mistake", "html": "moving the point the wrong way. AQA's June 2023 report said the commonest error on " + FB("01101000", "1101") + " was moving it right, giving 6.5 instead of the correct 13/128. A negative exponent makes the number <b>smaller</b>, not negative."},
    {"t": "mistake", "html": "padding a negative mantissa with 0s when the point moves left. Copy the sign bit instead: 1.0101 moved 4 places left is 1.1111 0101. "
                             "AQA's June 2025 report saw +21/256 where the answer was −11/256."}],
   "checks": [
    {"type": "input", "q": "Convert " + FB("01001000", "0100") + " to denary.", "accept": [9], "right": "Correct. Exponent 4: 01001.000 = 9.", "wrong": "Exponent 0100 is 4, so move the point 4 places right.",
     "hints": [[0.03515625, "You moved the point left. A positive exponent moves it right."], [0.5625, "That is the mantissa on its own. Now apply the exponent."]]},
    {"type": "input", "q": "Convert " + FB("01010000", "1101") + " to denary, as a decimal.", "accept": [0.078125], "right": "Correct. Exponent −3: 0.0001010 = 1/16 + 1/64 = 0.078125.", "wrong": "1101 is −3, so the point moves 3 places left.",
     "hints": [[5, "You moved the point right. 1101 is negative, so it moves left."], [-0.078125, "A negative exponent makes the number small, not negative. The mantissa starts with 0, so the value is positive."]]},
    {"type": "choice", "q": "What is " + FB("10100000", "1111") + " in denary?", "options": ["−0.375", "−1.5", "0.125", "−0.75"], "answer": 0,
     "right": "Correct. Mantissa −0.75, exponent −1: −0.75 × ½ = −0.375.", "wrong": "Mantissa 1.01 is −0.75 and exponent 1111 is −1. Multiply by 2 to the power −1."}]},
  {"tab": "Encoding", "heading": "Denary to floating point", "sub": "Fixed point first, then count the places.",
   "learn": [
    {"t": "flow", "h": "Positive numbers", "steps": [["🔢", "<b>Fixed point</b><br>6.75 = 110.11"], ["↔️", "<b>Move the point</b><br>to 0.11011"], ["📏", "<b>Exponent</b><br>moved 3 left, so 3"], ["📦", "<b>Fill the boxes</b><br>" + T("01101100", "0011")]]},
    {"t": "read", "html": "<p>Move the point so the mantissa starts <b>0.1</b>. Count how many places it moved: moving it left gives a positive exponent. Pad the mantissa with 0s on the right to 8 bits. Result: " + FB("01101100", "0011") + ".</p>"
                          "<p><b>Negative numbers:</b> do the positive number first, then turn the whole fixed point number into two's complement. "
                          "+6.75 = 0110.11. Flip the bits and add 1 in the last place: 1001.01. Move the point so the mantissa starts <b>1.0</b>: 1.00101, three places, so " + FB("10010100", "0011") + ".</p>"},
    {"t": "mistake", "html": "writing −23 and then +0.25. AQA's June 2023 report: many students wrote the two's complement of 23 followed by .01, which is −22.75. "
                             "Students who wrote +23.25 first and then converted the whole thing to −23.25 avoided it. The correct answer was " + FB("10100011", "0101") + "."},
    {"t": "tip", "html": "check your answer by converting it back. It takes thirty seconds and catches the direction and sign errors."}],
   "checks": [
    {"type": "order", "q": "Put the steps for storing −9.5 in order.",
     "steps": ["Write +9.5 in fixed point: 01001.1", "Two's complement of the whole number: 10110.1", "Move the point to give 1.01101", "The point moved 4 places, so the exponent is 0100", "Pad the mantissa: 1.0110100 0100"]},
    {"type": "choice", "q": "A student stores −6.75 by writing −6 as 1010 and then .11 for 0.75. What value has the student really stored?", "options": ["−5.25", "−6.75", "−6.25", "−7.25"], "answer": 0,
     "right": "Correct. 1010.11 is −8 + 2 + 0.5 + 0.25 = −5.25. The fraction bits are positive, so they pull the value back towards zero.",
     "wrong": "Work out 1010.11 with the leftmost bit worth −8."}]}],
 "labs": [
  {"kind": "fp", "title": "Floating point bench", "icon": "🔢", "m": 8, "e": 4,
   "intro": "<p>Tap the bits to build a number. The bench shows the mantissa, the exponent and the value. Each challenge is checked as you go.</p>",
   "challenges": [
    {"text": "Store 5.5.", "result": "make", "value": 5.5},
    {"text": "Store 0.1875 (3/16) with a mantissa that starts 0.1.", "result": "make", "value": 0.1875, "norm": True},
    {"text": "Store −2.5 with a mantissa that starts 1.0.", "result": "make", "value": -2.5, "norm": True},
    {"text": "Store 6.75 with a mantissa that starts 0.1.", "result": "make", "value": 6.75, "norm": True},
    {"text": "Store −6.75 with a mantissa that starts 1.0.", "result": "make", "value": -6.75, "norm": True},
    {"text": "Store −23.25 the way AQA wanted in June 2023.", "result": "make", "value": -23.25, "norm": True}],
   "explain": [{"q": "Build 1.0100011 with exponent 0101 and read off its value. Explain why writing −23 as 101001 and then .01 for the 0.25 gives the wrong number.", "m": 2,
                "scheme": "101001.01 is −32 + 8 + 1 + 0.25 = −22.75, not −23.25 (1). The fraction bits are positive place values, so adding them to −23 moves the value towards zero; the whole value +23.25 must be converted to two's complement together (1)."}]}],
 "sort": {"heading": "Sort it: positive or negative?", "sub": "Each card is a mantissa and exponent. Look at the right bit.",
  "a": "➕ Positive value", "b": "➖ Negative value", "hint": "Only the first mantissa bit decides the sign. The exponent decides the size.",
  "cards": [[T("01100000", "1110"), "A", "Mantissa starts 0. The negative exponent only makes it small: 0.1875."],
            [T("01011000", "0011"), "A", "5.5."],
            [T("01010000", "1101"), "A", "0.078125: small, still positive."],
            [T("01001000", "0100"), "A", "9."],
            [T("10110000", "0010"), "B", "Mantissa starts 1: −2.5."],
            [T("10100000", "1111"), "B", "−0.375."],
            [T("10011000", "0101"), "B", "−26."],
            [T("10110000", "1100"), "B", "−5/128: a tiny negative number."]]},
 "quiz": [
  ["Value of a floating point number =", ["mantissa × 2^exponent", "mantissa + exponent", "exponent × 2^mantissa", "mantissa × 10^exponent"], "The exponent is a power of 2."],
  ["In AQA questions the mantissa and exponent are stored in…", ["two's complement", "unsigned binary", "sign and magnitude", "BCD"], "Both parts are two's complement."],
  ["Where is the binary point in the mantissa?", ["After the first bit", "After the last bit", "Before the first bit", "In the middle"], "The first bit is worth −1."],
  ["A positive exponent moves the binary point…", ["right", "left", "nowhere", "to the end"], "The number gets bigger."],
  ["Exponent 1101 in denary is", ["−3", "13", "−5", "3"], "−8 + 4 + 1."],
  ["A negative exponent makes the value…", ["closer to zero", "negative", "bigger", "zero"], "The point moves left."],
  ["Which bit decides whether the value is negative?", ["The first mantissa bit", "The first exponent bit", "The last mantissa bit", "The last exponent bit"], "The sign of the mantissa is the sign of the number."],
  ["0.1100000 with exponent 0010 is", ["3", "0.1875", "12", "0.75"], "0.11 moved 2 right is 11."],
  ["To store −23.25, first write…", ["+23.25 in fixed point", "−23 in two's complement", "0.25 in binary", "the exponent"], "Convert the whole positive value, then make it negative."],
  ["When the point moves left in a negative mantissa, the new bits on the left are…", ["copies of the sign bit (1s)", "0s", "whatever the exponent is", "left blank"], "Sign extension keeps the value negative."]],
 "exam": [
  {"m": 2, "q": "A normalised floating point system uses an 8-bit mantissa and a 4-bit exponent, both in two's complement. Calculate the denary value of mantissa 01101000, exponent 1101. Show your working.",
   "scheme": "13/128 or 0.1015625 (2). If wrong, 1 method mark for: mantissa 13/16 (0.8125) and exponent −3 shown, or the point shifted 3 places left (0.0001101), or answer = mantissa × 2^exponent used with a correct part. (AQA June 2023 6.1.)"},
  {"m": 3, "q": "Write the normalised floating point representation of −23.25 using an 8-bit mantissa and a 4-bit exponent, both in two's complement. Show your working.",
   "scheme": "Mantissa 10100011, exponent 0101 (3). If wrong, up to 2 method marks: +23.25 as 10111.01 (1); −23.25 as 101000.11 (1); exponent 5 / 0101 or point shifted 5 places (1); correct mantissa (1). (AQA June 2023 6.2.)"},
  {"m": 2, "q": "Calculate the denary value of mantissa 10111000, exponent 1011 (8-bit mantissa, 4-bit exponent, two's complement). Show your working.",
   "scheme": "−9/512 or −0.017578125 (accept −0.0176) (2). If wrong, 1 method mark for: mantissa −9/16 (−0.5625) and exponent −5, or the point shifted 5 places left, or answer = mantissa × 2^exponent used. (AQA June 2024 4.2.)"},
  {"m": 1, "q": "A student says the exponent 1110 means the number is negative. State why this is wrong.",
   "scheme": "The exponent only says how far the point moves / a negative exponent makes the number closer to zero; the sign comes from the first mantissa bit (1)."}],
 "flips": [["Mantissa", "The significant digits, in two's complement, with the point after the first bit."],
           ["Exponent", "A two's complement whole number: how many places the point moves."],
           ["Value", "Mantissa × 2^exponent."],
           ["Positive exponent", "Point moves right; the number gets bigger."],
           ["Negative exponent", "Point moves left; the number gets closer to zero, not negative."],
           ["Sign of the number", "The first bit of the mantissa."],
           ["Storing a negative", "Write the positive value, then two's complement the whole thing."],
           ["Check", "Convert your answer back to denary."]],
 "think": {"q": "A fixed point number with 12 bits and a floating point number with 12 bits use the same number of bits. In two or three sentences, explain why the floating point number can store both 5.5 and 0.078125 when a single fixed point format would struggle.",
           "keys": ["point", "move", "exponent", "range", "fixed", "places", "small", "large"]}
}
