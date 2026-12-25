# A Level prep: range, precision and rounding (AQA 7517 4.5.4.5, 4.5.4.7). Year 12 Paper 2, Term 3 Lesson 9.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l09
# Misconceptions from AQA 7517/2: most negative value of a different format, just under half correct (June 2024 4.5);
# "add more bits to the mantissa" when the total must stay the same (June 2023 6.4 mark scheme: NE); not moving the point
# the right number of places when rounding to the closest value (June 2024 4.3 report); muddling which of fixed and
# floating point is faster, more precise or has more range (June 2024 4.1). Interleaving: Term 1 fixed point; L7, L8.
# Every range figure and closest value is worked out by labcheck, so the build stops if one is wrong.
from fractions import Fraction as Fr
from labcheck import fp_is, fp_closest, fp_extremes
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l09.mp4?v=1"
SPEC = "AQA 7517 4.5.4.5 Rounding errors; 4.5.4.7 Range and precision"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 9"
MINUTES = 10

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
def T(m, e): return f"{m[0]}.{m[1:]} {e}"

X = fp_extremes(8, 4)
assert (X["max"], X["mostneg"], X["minpos"]) == (127, -128, Fr(1, 512))
fp_is("01111111", "0111", 127); fp_is("10000000", "0111", -128); fp_is("01000000", "1000", "1/512"); fp_is("10111111", "1000", "-65/32768")
assert fp_extremes(10, 6)["mostneg"] == -2 ** 31                     # AQA June 2024 4.5
assert fp_extremes(10, 2)["max"] == Fr(511, 256) and fp_extremes(9, 3)["max"] == Fr(255, 32)
fp_closest(Fr(817, 64), "01100110", "0100"); fp_closest(0.1, "01100110", "1101"); fp_closest(3.3, "01101010", "0010"); fp_is("01101001", "0010", "105/32")
assert fp_is("01100110", "0100", 12.75) and fp_is("01100110", "1101", "51/512") and fp_is("01101010", "0010", "53/16")

PAGE = {
 "title": "Range, precision and rounding", "tint": "#E8EEF6",
 "ranks": ["Bit Budgeter", "Range Finder", "Precision Seeker", "Rounder", "Trade-off Judge"],
 "watch": {
  "heading": "Twelve bits, two jobs", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A system has 12 bits for each number. One bit moves from the exponent to the mantissa: 9-bit mantissa, 3-bit exponent. What happens?",
              "options": ["Precision goes up and the range goes down", "Precision and range both go up", "Range goes up and precision goes down", "Nothing changes: it is still 12 bits"], "answer": 0,
              "right": "Correct. The extra mantissa bit adds a binary place, so values are stored more precisely. The smaller exponent can only move the point up to 3 places right, so the largest value drops from 127 to under 8.",
              "wrong": "The mantissa holds the digits; the exponent decides how far the point can move. Which one has the extra bit now?"},
  "definition": "<p><b>Precision</b> is how many significant bits a number is stored with: more <b>mantissa</b> bits give more precision. "
                "<b>Range</b> is the spread between the largest and smallest values: more <b>exponent</b> bits give more range.</p>"
                "<p>With a fixed total number of bits, each bit given to one is taken from the other. "
                "Values that need more mantissa bits than there are can't be stored exactly, so the computer stores the <b>closest</b> value it can: a <b>rounding error</b>.</p>",
  "defcheck": {"q": "Which change gives more precision without changing the total number of bits?", "options": ["Move a bit from the exponent to the mantissa", "Add a bit to the mantissa", "Move a bit from the mantissa to the exponent", "Make the exponent unsigned"], "answer": 0,
               "right": "Correct. AQA June 2023 6.4 gave the mark for this. 'Add more bits to the mantissa' was not enough, because the total has to stay the same.",
               "wrong": "The total has to stay the same, so a bit has to come from somewhere."}},
 "ideas": [
  {"tab": "Range", "heading": "The biggest and smallest values", "sub": "Push the mantissa and the exponent to their limits.",
   "learn": [
    {"t": "read", "html": "<p>For an 8-bit mantissa and 4-bit exponent (exponents −8 to 7):</p>"
                          "<ul><li><b>Largest:</b> biggest mantissa, biggest exponent: " + FB("01111111", "0111") + " = 0.1111111 × 2<sup>7</sup> = <b>127</b>.</li>"
                          "<li><b>Most negative:</b> most negative mantissa, biggest exponent: " + FB("10000000", "0111") + " = −1 × 2<sup>7</sup> = <b>−128</b>.</li>"
                          "<li><b>Smallest positive (normalised):</b> smallest normalised mantissa, most negative exponent: " + FB("01000000", "1000") + " = ½ × 2<sup>−8</sup> = <b>1/512</b>.</li></ul>"},
    {"t": "flow", "h": "Most negative value of any format", "steps": [["🔢", "<b>Mantissa</b><br>1.000… = −1"], ["📏", "<b>Exponent</b><br>largest: 011…1"], ["✖️", "<b>Multiply</b><br>−1 × 2<sup>max</sup>"]]},
    {"t": "mistake", "html": "using the most negative <b>exponent</b> for the most negative <b>number</b>. A negative exponent makes a number small, close to zero. "
                             "AQA June 2024 4.5 (10-bit mantissa, 6-bit exponent): just under half got −1 × 2<sup>31</sup> = −2 147 483 648."}],
   "checks": [
    {"type": "input", "q": "8-bit mantissa, 4-bit exponent. What is the largest value that can be stored?", "accept": [127], "right": "Correct. 0.1111111 × 2<sup>7</sup> = 127.", "wrong": "Biggest mantissa (0.1111111) and biggest exponent (0111 = 7).",
     "hints": [[128, "0.1111111 is just under 1, so the answer is just under 128."], [0.9921875, "That is the mantissa alone. Apply the largest exponent."]]},
    {"type": "choice", "q": "A system has a 6-bit exponent. What is its largest exponent?", "options": ["31", "63", "32", "15"], "answer": 0,
     "right": "Correct. 011111 = 31 in two's complement.", "wrong": "The exponent is two's complement, so 6 bits go from −32 to 31."},
    {"type": "choice", "q": "10-bit mantissa, 6-bit exponent. What is the most negative value?", "options": ["−2<sup>31</sup>", "−2<sup>32</sup>", "−2<sup>−32</sup>", "−2<sup>9</sup>"], "answer": 0,
     "right": "Correct. −1 × 2<sup>31</sup>: the mantissa length makes no difference to this one.", "wrong": "Mantissa 1.000000000 is −1, and the largest 6-bit exponent is 31."}]},
  {"tab": "Precision", "heading": "Trading range for precision", "sub": "Same 12 bits, split three ways.",
   "learn": [
    {"t": "compare", "h": "Splitting 12 bits", "cols": [["8-bit mantissa, 4-bit exponent", "⚖️", ["7 bits after the point", "largest 127", "smallest positive 1/512"]],
                                                         ["10-bit mantissa, 2-bit exponent", "🎯", ["9 bits after the point", "largest just under 2", "smallest positive 1/8"]]]},
    {"t": "read", "html": "<p>AQA June 2023 6.4 asked how to store numbers <b>more precisely without changing the total number of bits</b>. Two answers scored:</p>"
                          "<ul><li>move bits from the exponent to the mantissa;</li><li>don't store one of the two bits either side of the point, because in a normalised number one is always the opposite of the other (an <b>implied bit</b>), which frees a bit for one more binary place.</li></ul>"},
    {"t": "compare", "h": "Fixed point or floating point (same number of bits)", "cols": [["Fixed point", "📌", ["faster to calculate with", "can store some values more precisely", "smaller range"]],
                                                                                           ["Floating point", "🎈", ["bigger range", "can store values much closer to zero", "slower: mantissa and exponent handled separately"]]]},
    {"t": "tip", "html": "AQA June 2024 4.1 tested exactly these. Fixed point does <b>not</b> use a mantissa and exponent, and it can't get as close to zero as floating point."}],
   "checks": [
    {"type": "choice", "q": "Which statement is true for fixed and floating point in the same number of bits?", "options": ["Fixed point arithmetic is usually faster", "Fixed point has the bigger range", "Floating point is always more precise", "Fixed point uses a mantissa and an exponent"], "answer": 0,
     "right": "Correct. There is no exponent to handle, so the processor works faster.", "wrong": "Floating point wins on range; fixed point wins on speed."},
    {"type": "choice", "q": "Moving 2 bits from the exponent to the mantissa will…", "options": ["Improve precision and reduce range", "Improve range and reduce precision", "Improve both", "Make no difference to either"], "answer": 0,
     "right": "Correct.", "wrong": "Mantissa bits are significant digits; exponent bits control how far the point can move."}]},
  {"tab": "Rounding", "heading": "The closest value that fits", "sub": "Some numbers never fit exactly.",
   "learn": [
    {"t": "read", "html": "<p>A number can only be stored exactly if it is a binary fraction that fits in the mantissa. 0.1 in denary is 0.000110011… in binary, a recurring pattern, so <b>no</b> number of bits stores it exactly.</p>"
                          "<p><b>Rounding to the closest value</b> (AQA June 2024 4.3): 12.765625 = 1100.110001. Normalised it is 0.1100110001 × 2<sup>4</sup>, but only 7 bits fit after the point. "
                          "The two neighbours are 0.1100110 (12.75) and 0.1100111 (12.875). 12.75 is closer, so store " + FB("01100110", "0100") + ".</p>"
                          "<p>To store 12.765625 exactly, the mantissa needs the bits up to 0.1100110001: <b>3 more bits</b> (June 2024 4.4).</p>"},
    {"t": "flow", "h": "Closest value", "steps": [["🔢", "<b>Fixed point</b><br>in full"], ["📐", "<b>Normalise</b><br>count the shift"], ["✂️", "<b>Two neighbours</b><br>round down, round up"], ["📏", "<b>Pick the closer</b><br>check by decoding"]]},
    {"t": "mistake", "html": "chopping the extra bits off without checking the value above. Normalised, 3.3 is 0.1101001 1001… × 2<sup>2</sup>. Truncating gives 3.28125, but the value above, 3.3125, is closer, so " + FB("01101010", "0010") + " is the closest value."}],
   "checks": [
    {"type": "input", "q": "What denary value is stored when 0.1 is rounded to the closest 8-bit mantissa, 4-bit exponent value? Give it as a decimal.", "accept": [0.099609375], "tol": 0.0000001,
     "right": "Correct. 0.1100110 × 2<sup>−3</sup> = 51/512 = 0.099609375.", "wrong": "0.1 = 0.000110011… Normalise to 0.1100110 with exponent −3, then decode.",
     "hints": [[0.1015625, "That is the value above. 51/512 is closer to 0.1 than 52/512."]]},
    {"type": "choice", "q": "Why can't 0.1 ever be stored exactly in binary?", "options": ["In binary it is a recurring fraction", "It is too small for the exponent", "It is negative in two's complement", "It needs a 10-bit exponent"], "answer": 0,
     "right": "Correct. Only sums of halves, quarters, eighths… can be exact, and 0.1 isn't one.", "wrong": "Try writing 0.1 as halves, quarters, eighths and so on."}]}],
 "labs": [
  {"kind": "fp", "title": "Limits and rounding bench", "icon": "🎯", "m": 8, "e": 4,
   "intro": "<p>Find the limits of this 8-bit mantissa, 4-bit exponent system, then the closest values to numbers that don't fit exactly. Every answer must be normalised.</p>",
   "challenges": [
    {"text": "Store the largest value.", "result": "extreme", "which": "max"},
    {"text": "Store the most negative value.", "result": "extreme", "which": "mostneg"},
    {"text": "Store the smallest positive normalised value.", "result": "extreme", "which": "minpos"},
    {"text": "Store the negative value closest to zero (hard: it is not −1/512).", "result": "extreme", "which": "leastneg"},
    {"text": "Store the closest value to 12.765625.", "result": "closest", "value": 12.765625},
    {"text": "Store the closest value to 0.1.", "result": "closest", "value": 0.1},
    {"text": "Store the closest value to 3.3.", "result": "closest", "value": 3.3}],
   "explain": [{"q": "You stored the closest value to 3.3. Explain why the closest value is not found just by cutting off the binary digits that don't fit.", "m": 2,
                "scheme": "Cutting off (truncating) always rounds towards zero, giving 3.28125, which is 0.01875 away (1). The next value up, 3.3125, is only 0.0125 away, so both neighbours must be compared and the closer one chosen (1)."}]}],
 "sort": {"heading": "Sort it: range or precision?", "sub": "Which does each change improve?",
  "a": "📏 More range", "b": "🎯 More precision", "hint": "Exponent bits give range. Mantissa bits give precision.",
  "cards": [["Add a bit to the exponent", "A", "The point can move further."], ["Move a bit from the mantissa to the exponent", "A", "Range up, precision down."],
            ["Use floating point instead of fixed point", "A", "Floating point has a bigger range for the same bits."], ["Store the exponent in 8 bits instead of 4", "A", "Exponents from −128 to 127."],
            ["Add a bit to the mantissa", "B", "One more binary place."], ["Move a bit from the exponent to the mantissa", "B", "AQA June 2023 6.4."],
            ["Use an implied bit next to the point", "B", "The freed bit gives one more place."], ["Use a 12-bit mantissa instead of 8", "B", "More significant bits."]]},
 "quiz": [
  ["More exponent bits give more", ["range", "precision", "speed", "accuracy for 0.1"], "The point can move further."],
  ["More mantissa bits give more", ["precision", "range", "speed", "exponent values"], "More significant bits."],
  ["Largest 8-bit mantissa, 4-bit exponent value", ["127", "128", "255", "7"], "0.1111111 × 2^7."],
  ["Most negative 8-bit mantissa, 4-bit exponent value", ["−128", "−127", "−256", "−1/512"], "−1 × 2^7."],
  ["Smallest positive normalised value (8-bit, 4-bit)", ["1/512", "1/256", "1/128", "0"], "0.1 × 2^−8."],
  ["Which is usually faster to calculate with?", ["Fixed point", "Floating point", "They are always equal", "Whichever has more bits"], "No exponent to handle."],
  ["Which can store values closer to zero?", ["Floating point", "Fixed point", "Neither", "Both equally"], "A large negative exponent."],
  ["0.1 can't be stored exactly because", ["it recurs in binary", "it is too small", "it is negative", "it needs a sign bit"], "0.000110011…"],
  ["Closest 8/4 value to 12.765625", ["12.75", "12.875", "12.765625", "12.5"], "Compare both neighbours."],
  ["Extra mantissa bits needed to store 12.765625 exactly", ["3", "1", "2", "4"], "0.1100110001 needs 10 places after the point."]],
 "exam": [
  {"m": 1, "q": "Explain how the floating point format (8-bit mantissa, 4-bit exponent) could be changed to represent numbers more precisely, without changing the total number of bits.",
   "scheme": "Move a bit or bits from the exponent to the mantissa (1); or use an implied bit (don't store one of the bits either side of the point). Not enough: 'add more bits to the mantissa'. (AQA June 2023 6.4.)"},
  {"m": 2, "q": "A system uses a normalised floating point format with a 10-bit mantissa and a 6-bit exponent, both two's complement. What is the most negative number it can represent? Show your working.",
   "scheme": "−2 147 483 648 / −2^31 / −1 × 2^31 (2). If wrong, 1 for mantissa 1.000000000 and exponent 011111. (AQA June 2024 4.5.)"},
  {"m": 3, "q": "12.765625 can't be represented exactly with an 8-bit mantissa and 4-bit exponent (two's complement). Write the closest possible normalised representation. Show your working.",
   "scheme": "Mantissa 01100110, exponent 0100 (3). If wrong, up to 2: 1100.110001 (1); rounded to 1100.110 (1); mantissa 0.1100110 (1); exponent 4 / 100 (1). (AQA June 2024 4.3.)"},
  {"m": 2, "q": "Compare fixed point and floating point representations, in the same number of bits, in terms of range and speed of calculation.",
   "scheme": "Floating point can represent a bigger range of values (1). Fixed point calculations are usually faster, as there is no exponent to process (1)."}],
 "flips": [["Precision", "How many significant bits: set by the mantissa."],
           ["Range", "Largest to smallest values: set mostly by the exponent."],
           ["Largest value", "Largest mantissa × 2^(largest exponent)."],
           ["Most negative value", "−1 × 2^(largest exponent)."],
           ["Smallest positive", "0.1000… × 2^(most negative exponent)."],
           ["More precise, same bits", "Move bits from exponent to mantissa, or use an implied bit."],
           ["Rounding error", "The value can't fit, so the closest value is stored."],
           ["Fixed v floating", "Fixed: faster, some values more precise. Floating: bigger range, closer to zero."]],
 "think": {"q": "A games company stores positions in a 3D world as floating point numbers. In two or three sentences, explain why an object very far from the centre of the world might jitter while one near the centre moves smoothly.",
           "keys": ["exponent", "precision", "large", "gap", "mantissa", "round", "bits", "far"]}
}
