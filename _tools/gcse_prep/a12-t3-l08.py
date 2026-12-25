# A Level prep: normalisation of floating point (AQA 7517 4.5.4.8). Year 12 Paper 2, Term 3 Lesson 8.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l08
# Misconceptions from AQA 7517/2: not moving the point the right number of places when normalising, and getting the
# exponent wrong (June 2024 4.3 report); not knowing why numbers are normalised, only about a quarter got the mark
# (June 2025 12.3 report: unique representation, so equality tests are simpler, or maximum precision); thinking a
# normalised negative mantissa starts 1.1; adding to the exponent instead of subtracting. Interleaving: Term 1 two's
# complement and fixed point; L7 representation. Every value is worked out by labcheck.fp_is.
from labcheck import fp_is
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l08.mp4?v=1"
SPEC = "AQA 7517 4.5.4.8 Normalisation of floating point form"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 8"
MINUTES = 10

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
def T(m, e): return f"{m[0]}.{m[1:]} {e}"

# un-normalised -> normalised pairs used on this page
for a, b, v in [(("00011000", "0010"), ("01100000", "0000"), 0.75), (("11101000", "0011"), ("10100000", "0001"), -1.5),
                (("00001100", "0101"), ("01100000", "0010"), 3), (("11110100", "0000"), ("10100000", "1101"), "-3/32"),
                (("00101000", "0011"), ("01010000", "0010"), 2.5), (("11000000", "0000"), ("10000000", "1111"), -0.5)]:
    fp_is(*a, v); fp_is(*b, v)
fp_is("01010000", "1110", 0.15625); fp_is("10110000", "1110", -0.15625); fp_is("01000000", "1000", "1/512")

PAGE = {
 "title": "Normalising floating point", "tint": "#E8EEF6",
 "ranks": ["Bit Spotter", "Zero Trimmer", "Shifter", "Normaliser", "Precision Keeper"],
 "watch": {
  "heading": "Same number, wasted bits", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": FB("00011000", "0010") + " and " + FB("01100000", "0000") + " are two bit patterns. What do they store?",
              "options": ["The same value, 0.75", "0.75 and 3", "3 and 0.75", "Two values that differ by 2"], "answer": 0,
              "right": "Correct. 0.0011 moved 2 right is 0.11, and 0.11 moved 0 places is 0.11. Same value, but the first one wastes two mantissa bits on leading 0s.",
              "wrong": "Decode both: exponent first, then move the point. They come out the same."},
  "definition": "<p>A floating point number is <b>normalised</b> when the first two bits of the mantissa are <b>different</b>: "
                "<b>0.1</b> for a positive number and <b>1.0</b> for a negative number.</p>"
                "<p>Leading 0s (in a positive mantissa) or leading 1s (in a negative one) add nothing to the value. Normalising shifts them out, "
                "so every mantissa bit carries a significant digit. That gives <b>the most precision</b> for the number of bits, and it gives every number "
                "<b>one unique representation</b>, which makes testing two values for equality simpler.</p>",
  "defcheck": {"q": "Which mantissa is normalised?", "options": ["1.0110000", "1.1011000", "0.0110000", "0.0011000"], "answer": 0,
               "right": "Correct. 1 then 0: the first two bits differ.", "wrong": "Look only at the first two bits. They must be different."}},
 "ideas": [
  {"tab": "Spot it", "heading": "Normalised or not", "sub": "Two bits are all you need to look at.",
   "learn": [
    {"t": "compare", "h": "The first two mantissa bits", "cols": [["Normalised", "✅", ["0.1… positive", "1.0… negative"]],
                                                                    ["Not normalised", "❌", ["0.0… positive with wasted 0s", "1.1… negative with wasted 1s"]]]},
    {"t": "read", "html": "<p>In a negative mantissa the leading <b>1s</b> are the wasted bits, just as extra 1s at the front of a two's complement number don't change it: 1101 and 101 are both −3.</p>"
                          "<p>An all-zero mantissa is zero, which has <b>no</b> normalised form: no shifting will ever give 0.1.</p>"},
    {"t": "mistake", "html": "thinking a normalised negative mantissa starts 1.1. It starts <b>1.0</b>. So −0.5 is not 1.1000000 × 2<sup>0</sup> but " + FB("10000000", "1111") + ": −1 × 2<sup>−1</sup>."}],
   "checks": [
    {"type": "choice", "q": "Which bit pattern is <b>not</b> normalised?", "options": [T("11010000", "0011"), T("10110000", "0011"), T("01010000", "1101"), T("01110000", "0110")], "answer": 0,
     "right": "Correct. 1.1 at the start is a wasted 1. (AQA June 2025 12.1 asked exactly this.)", "wrong": "Check the first two mantissa bits of each one."},
    {"type": "choice", "q": "Why are floating point values usually normalised?", "options": ["Each number has one representation, and precision is as high as possible", "It makes every number positive", "It makes the exponent smaller", "It stops overflow happening"], "answer": 0,
     "right": "Correct. AQA June 2025 12.3 accepted either: unique representation (simpler equality tests) or maximum precision.", "wrong": "Think about what the wasted leading bits cost."}]},
  {"tab": "Normalise it", "heading": "Shift left, take off the exponent", "sub": "The value must not change.",
   "learn": [
    {"t": "flow", "h": "Normalising", "steps": [["🔍", "<b>Count</b><br>leading 0s (or 1s)"], ["⬅️", "<b>Shift the mantissa left</b><br>until 0.1 or 1.0"], ["➖", "<b>Subtract</b><br>the shift from the exponent"], ["✅", "<b>Check</b><br>decode both"]]},
    {"t": "read", "html": "<p><b>Positive:</b> " + FB("00011000", "0010") + ". Two wasted 0s, so shift left 2: 0.1100000. Exponent 2 − 2 = 0: " + FB("01100000", "0000") + ". Both are 0.75.</p>"
                          "<p><b>Negative:</b> " + FB("11101000", "0011") + ". Two wasted 1s, so shift left 2: 1.0100000. Exponent 3 − 2 = 1: " + FB("10100000", "0001") + ". Both are −1.5.</p>"
                          "<p>Shifting the mantissa left makes it bigger, so the exponent must go <b>down</b> by the same amount to keep the value the same. Fill the right-hand end with 0s.</p>"},
    {"t": "mistake", "html": "adding the shift to the exponent. Shifting left doubles the mantissa each place; the exponent has to halve it back. AQA's June 2024 report named a wrong exponent as one of the commonest errors."},
    {"t": "tip", "html": "if the exponent would go below its smallest value (−8 in 4 bits), the number can't be normalised in this format. That is <b>underflow</b>, which comes up in Lesson 10."}],
   "checks": [
    {"type": "order", "q": "Normalise " + T("00001100", "0101") + ".", "steps": ["Three leading 0s after the sign bit's 0", "Shift the mantissa left 3: 0.1100000", "Exponent 5 − 3 = 2", "Answer 0.1100000 0010, which is 3"]},
    {"type": "choice", "q": "Normalise " + T("11110100", "0000") + ".", "options": [T("10100000", "1101"), T("10100000", "0011"), T("01000000", "1101"), T("11010000", "1110")], "answer": 0,
     "right": "Correct. Shift left 3 to 1.0100000 and take 3 off the exponent: 0 − 3 = −3 = 1101.", "wrong": "Shift until the first two bits differ, then subtract the same number from the exponent."},
    {"type": "input", "q": "After normalising " + T("00101000", "0011") + ", what is the new exponent in denary?", "accept": [2], "right": "Correct. One leading 0 to remove: 3 − 1 = 2.", "wrong": "Count the 0s between the sign bit and the first 1.",
     "hints": [[4, "The exponent goes down when the mantissa shifts left."], [1, "Only one place of shift is needed: 0.0101 becomes 0.101."]]}]},
  {"tab": "Small numbers", "heading": "Storing numbers below 1", "sub": "Negative exponents, normalised from the start.",
   "learn": [
    {"t": "read", "html": "<p>0.15625 = 0.00101 in binary. To get 0.1 at the start the point moves <b>right</b> 2 places, so the exponent is <b>−2</b> = 1110: " + FB("01010000", "1110") + ".</p>"
                          "<p>−0.15625: write +0.00101, make it two's complement (1.11011), then remove the wasted 1s by shifting left 2: 1.011, exponent −2: " + FB("10110000", "1110") + ".</p>"},
    {"t": "compare", "h": "Which way is the exponent", "cols": [["Point moved left to normalise", "⬅️", ["number was 1 or more", "exponent positive", "6.75 → 0.11011, exponent 3"]],
                                                                 ["Point moved right to normalise", "➡️", ["number was below ½", "exponent negative", "0.15625 → 0.101, exponent −2"]]]}],
   "checks": [
    {"type": "choice", "q": "What is the normalised form of 0.15625?", "options": [T("01010000", "1110"), T("00101000", "0000"), T("01010000", "0010"), T("10110000", "1110")], "answer": 0,
     "right": "Correct. 0.101 × 2<sup>−2</sup>.", "wrong": "0.00101 needs the point to move 2 places right to start 0.1, so the exponent is −2."}]}],
 "labs": [
  {"kind": "fp", "title": "Normalising bench", "icon": "📐", "m": 8, "e": 4,
   "intro": "<p>Build each number as a <b>normalised</b> value: the first two mantissa bits must differ. The \"Normalise it for me\" button shows what a computer does, so try each one yourself first.</p>",
   "challenges": [
    {"text": "Store 0.75, normalised.", "result": "make", "value": 0.75, "norm": True},
    {"text": "Store −1.5, normalised.", "result": "make", "value": -1.5, "norm": True},
    {"text": "Store 3, normalised.", "result": "make", "value": 3, "norm": True},
    {"text": "Store −3/32 (−0.09375), normalised.", "result": "make", "value": -0.09375, "norm": True},
    {"text": "Store 0.15625, normalised.", "result": "make", "value": 0.15625, "norm": True},
    {"text": "Store −0.5, normalised. It does not start 1.1.", "result": "make", "value": -0.5, "norm": True}],
   "explain": [{"q": "Build 1.1000000 0000 and then −0.5 normalised. Explain why the normalised version has exponent −1 even though the value is the same.", "m": 2,
                "scheme": "1.1000000 has a wasted leading 1 / is not normalised, so the mantissa is shifted left 1 place to 1.0000000, which is −1 (1). Shifting left doubles the mantissa, so 1 is taken off the exponent: 0 − 1 = −1, and −1 × 2^−1 = −0.5 (1)."}]}],
 "sort": {"heading": "Sort it: normalised or not?", "sub": "Look at the first two mantissa bits.",
  "a": "✅ Normalised", "b": "❌ Not normalised", "hint": "0.1 and 1.0 are normalised. 0.0 and 1.1 are not.",
  "cards": [[T("01010000", "1110"), "A", "0 then 1."], [T("10110000", "0010"), "A", "1 then 0."], [T("10000000", "1111"), "A", "−0.5, correctly normalised."], [T("01110000", "0110"), "A", "0 then 1."],
            [T("00011000", "0010"), "B", "Two wasted 0s."], [T("11101000", "0011"), "B", "Two wasted 1s."], [T("11000000", "0000"), "B", "−0.5 with a wasted 1."], [T("00101000", "0011"), "B", "One wasted 0."]]},
 "quiz": [
  ["A normalised positive mantissa starts", ["0.1", "0.0", "1.0", "1.1"], "The first two bits differ."],
  ["A normalised negative mantissa starts", ["1.0", "1.1", "0.1", "0.0"], "The first two bits differ."],
  ["To normalise, the mantissa is shifted", ["left", "right", "either way", "not at all"], "The wasted bits are at the front."],
  ["Shifting the mantissa left 2 places changes the exponent by", ["−2", "+2", "×2", "0"], "The value must stay the same."],
  ["Which has no normalised form?", ["Zero", "−1", "0.5", "−0.5"], "No shifting turns 0.0000000 into 0.1."],
  ["One reason to normalise is", ["maximum precision in the bits available", "to make numbers positive", "to make the exponent positive", "to stop rounding errors entirely"], "No bits are wasted on leading 0s or 1s."],
  ["Another reason to normalise is", ["each number has a unique representation", "it doubles the range", "it removes the exponent", "it makes arithmetic exact"], "Equality tests become simpler."],
  ["Normalised −0.5 in an 8-bit/4-bit system is", ["1.0000000 1111", "1.1000000 0000", "0.1000000 1111", "1.0000000 0001"], "−1 × 2^−1."],
  ["0.15625 normalised has exponent", ["−2", "2", "−3", "0"], "0.00101 → 0.101."],
  ["The leading 1s in 1.1101000 are wasted because", ["extra leading 1s don't change a two's complement value", "1s are always wasted", "the exponent is negative", "the number is zero"], "1101 and 101 are both −3."]],
 "exam": [
  {"m": 1, "q": "State one reason why values stored using a floating point representation are usually normalised.",
   "scheme": "Any one (1): there is a unique representation for each number, so testing for equality is simpler; maximises the precision for the number of bits / no bits wasted on leading 0s or 1s. (AQA June 2025 12.3.)"},
  {"m": 2, "q": "Normalise the floating point number with mantissa 11110100 and exponent 0000 (8-bit mantissa, 4-bit exponent, both two's complement). Show your working.",
   "scheme": "Mantissa 10100000 (1); exponent 1101 (1). Working: shifted left 3 places, so 3 subtracted from the exponent."},
  {"m": 3, "q": "Write the normalised floating point representation of −0.15625 using an 8-bit mantissa and 4-bit exponent, both two's complement. Show your working.",
   "scheme": "Mantissa 10110000, exponent 1110 (3). If wrong, up to 2: +0.15625 = 0.00101 (1); −0.15625 = 1.11011 (1); exponent −2 / point moved 2 places / 1110 (1)."},
  {"m": 2, "q": "A student normalises 0.0101000 with exponent 0011 and writes 0.1010000 with exponent 0100. Explain the error and give the correct exponent.",
   "scheme": "Shifting the mantissa left doubles it, so the exponent must be reduced, not increased / they added 1 instead of subtracting (1). Correct exponent 0010 (2) (1)."}],
 "flips": [["Normalised", "First two mantissa bits differ: 0.1 or 1.0."],
           ["Wasted bits", "Leading 0s in a positive mantissa, leading 1s in a negative one."],
           ["To normalise", "Shift the mantissa left and subtract the same number from the exponent."],
           ["Why normalise (1)", "Maximum precision for the number of bits."],
           ["Why normalise (2)", "Each number has one unique representation, so equality tests are simpler."],
           ["−0.5 normalised", "1.0000000 × 2^−1, not 1.1000000 × 2^0."],
           ["Zero", "Has no normalised form."],
           ["Exponent can't go low enough", "Underflow (Lesson 10)."]],
 "think": {"q": "Two programs store the same value. One stores 0.0011000 0010 and the other 0.1100000 0000. In two or three sentences, explain why a computer comparing the two bit patterns would get the wrong answer, and how normalising fixes it.",
           "keys": ["different", "bits", "same", "value", "unique", "equal", "compare", "normalis"]}
}
