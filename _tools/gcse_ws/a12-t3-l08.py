# A Level worksheet: normalising floating point (AQA 7517 4.5.4.8). Year 12 Paper 2, Term 3 Lesson 8.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l08
# Misconceptions targeted (AQA 7517/2): wrong exponent after normalising and the point not moved the right number of places
# (June 2024 4.3 report); not knowing why values are normalised, about a quarter scored (June 2025 12.3 report); a
# normalised negative mantissa thought to start 1.1; adding the shift to the exponent. Interleaving: Term 1 two's
# complement (sign extension); L7 representation. EEF: follow-ups on every 3+ mark answer.
# Every value and bit pattern is checked by labcheck.fp_is when the worksheet is built.
from labcheck import fp_is
COURSE = "alevel"
TITLE = "Normalising floating point"
SPEC = "AQA 7517 4.5.4.8 Normalisation of floating point form"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 8"
MINUTES = 50
EEF = True

def FB(m, e): return f'<span class="fbx">{m[0]}.{m[1:]}</span> <span class="fbx">{e}</span>'
def T(m, e): return f"{m[0]}.{m[1:]} {e}"
PAIRS = [(("00011000", "0010"), ("01100000", "0000"), 0.75), (("11101000", "0011"), ("10100000", "0001"), -1.5), (("00001100", "0101"), ("01100000", "0010"), 3),
         (("11110100", "0000"), ("10100000", "1101"), "-3/32"), (("11000000", "0000"), ("10000000", "1111"), -0.5), (("00101000", "0011"), ("01010000", "0010"), 2.5)]
for a, b, v in PAIRS: fp_is(*a, v); fp_is(*b, v)
fp_is("01010000", "1110", 0.15625); fp_is("10110000", "1110", -0.15625); fp_is("11010000", "0010", -1.5); fp_is("11100000", "1001", "-1/512")
fp_is("01010000", "0100", 10)  # the examiner task's wrong answer: exponent increased instead of decreased

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.5.4.8: why floating point numbers are normalised and how to normalise them. Format: mantissa and exponent both "
    "two's complement, point after the first mantissa bit, value = mantissa x 2^exponent. Normalised means the first two mantissa bits differ: 0.1 for "
    "positive, 1.0 for negative (so normalised -0.5 is 1.0000000 x 2^-1, not 1.1000000 x 2^0). To normalise: shift the mantissa left until the first two "
    "bits differ, filling with 0s on the right, and subtract the number of places shifted from the exponent; the value does not change. Leading 0s (positive) "
    "or leading 1s (negative) are wasted bits, like sign extension in two's complement. Zero has no normalised form. If the exponent would go below its "
    "minimum the number can't be normalised (underflow). Reasons to normalise (AQA June 2025 12.3): a unique representation for each number, so testing for "
    "equality is simpler; maximum precision for the number of bits. Examples: 0.0011000 0010 -> 0.1100000 0000 (0.75); 1.1101000 0011 -> 1.0100000 0001 (-1.5); "
    "1.1110100 0000 -> 1.0100000 1101 (-3/32); -0.15625 -> 1.0110000 1110. Common errors: wrong exponent, adding instead of subtracting, wrong number of places. "
    "Code tasks are in C#.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Mantissa 8 bits and exponent 4 bits, both two's complement, unless a question says otherwise. "
          "Type bit patterns with a space between mantissa and exponent, for example 0.1100000 0000 or 01100000 0000.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["A normalised positive mantissa starts 0.1.", True, "The first two bits differ."],
     ["A normalised negative mantissa starts 1.1.", False, "It starts 1.0."],
     ["To normalise, the mantissa is shifted right.", False, "Left: the wasted bits are at the front."],
     ["Shifting the mantissa left 2 places means taking 2 off the exponent.", True, "The value must stay the same."],
     ["Zero has no normalised form.", True, "No shift turns 0.0000000 into 0.1."],
     ["Normalising changes the value that is stored.", False, "It changes the bit pattern only."]]},
   {"type": "match", "q": "Match each pattern to its normalised form.",
    "pairs": [[T(*PAIRS[0][0]), T(*PAIRS[0][1])], [T(*PAIRS[1][0]), T(*PAIRS[1][1])], [T(*PAIRS[2][0]), T(*PAIRS[2][1])],
              [T(*PAIRS[3][0]), T(*PAIRS[3][1])], [T(*PAIRS[4][0]), T(*PAIRS[4][1])]]},
   {"type": "mcq", "q": "Which is a reason that AQA accepts for normalising floating point values?",
    "options": ["Each number has a unique representation, so equality tests are simpler", "Normalised numbers are always positive", "It makes the exponent as large as possible", "It stops rounding errors happening"], "answer": 0,
    "why": "June 2025 12.3: unique representation, or maximum precision for the bits available."},
   {"type": "sort", "q": "Sort each pattern.",
    "bins": ["Normalised", "Not normalised"],
    "items": [["0.1010000 1110", 0, "0 then 1."], ["1.0110000 0010", 0, "1 then 0."], ["1.0000000 1111", 0, "−0.5, normalised."],
              ["0.0011000 0010", 1, "Two wasted 0s."], ["1.1101000 0011", 1, "Two wasted 1s."], ["1.1000000 0000", 1, "A wasted 1."]]}]},

  {"stage": "challenge", "title": "Normalise it", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "📐 Normalise", "marks": 1,
    "q": "Normalise " + FB("00101000", "0011") + ". Type the mantissa and exponent.", "accept": ["0.1010000 0010", "01010000 0010", "0.1010000, 0010", "01010000, 0010"],
    "why": "One wasted 0: shift left 1 and take 1 off the exponent: 3 − 1 = 2."},
   {"type": "quick", "tag": "binary", "tagText": "📐 Normalise", "numeric": True, "marks": 1,
    "q": "Normalise " + FB("11110100", "0000") + ". What is the new exponent in denary?", "accept": [-3, "−3", "1101"], "tol": 0,
    "why": "Shift left 3 to 1.0100000, so 0 − 3 = −3."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "State two reasons why values stored using a floating point representation are usually normalised.",
    "scheme": "Each number has a unique representation / only one way to store each value, so testing two values for equality is simpler (1). Precision is maximised for the number of bits / no bits are wasted on leading 0s or 1s (1). (AQA June 2025 12.3 accepted either for 1 mark.)"},
   {"type": "quick", "tag": "binary", "tagText": "📐 Store it", "marks": 1,
    "q": "Write 0.15625 as a normalised floating point number.", "accept": ["0.1010000 1110", "01010000 1110", "0.1010000, 1110", "01010000, 1110"],
    "why": "0.15625 = 0.00101 = 0.101 × 2<sup>−2</sup>."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Write the normalised floating point representation of −0.15625. You should show your working.",
    "scheme": "Mantissa 10110000, exponent 1110 (3). If wrong, up to 2 method marks: +0.15625 = 0.00101 (1); −0.15625 = 1.11011 (1); exponent −2 / 1110 or the point moved 2 places (1); correct mantissa 1.0110000 (1).",
    "followup": [("Detective task: count the 1s at the front of your two's complement value 1.11011. Say how many are wasted and how far the mantissa must shift, then check your exponent.", 2,
                  "Two wasted 1s after the sign bit, so shift left 2 to 1.011 (1). Exponent 0 − 2 = −2 = 1110 (1).")]},
   {"type": "mcq", "q": "Which bit pattern is <b>not</b> normalised? (AQA June 2025 12.1 style, 8-bit mantissa, 4-bit exponent.)",
    "options": ["1.1010000 0011", "1.0110000 0011", "0.1010000 1101", "0.1110000 0110"], "answer": 0, "why": "1.1 at the start: a wasted 1."}]},

  {"stage": "apply", "title": "Normalise, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "One program stores a value as " + FB("00001100", "0101") + " and another stores " + FB("01100000", "0010") + ". (a) Show that they store the same value. (b) Explain why comparing the bit patterns would say they are different, and how normalising fixes this.",
    "scheme": "(a) Both decode to 3: 0.00011 × 2^5 and 0.11 × 2^2 (1). (b) The bit patterns are different even though the values are equal, so a bit-by-bit comparison says not equal (1). If every value is normalised each value has one unique bit pattern, so equal values have equal patterns (1).",
    "followup": [("Normalise " + T("00001100", "0101") + " yourself, one step at a time, and show that you get the second program's pattern.", 2,
                  "Shift left 3 places to 0.1100000 (1). Exponent 5 − 3 = 2 = 0010 (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Normalise the floating point number with mantissa 00101000 and exponent 0011. You should show your working.", "origMarks": 2,
    "candidate": "There is one 0 to remove, so shift left 1: 0.1010000\nThe mantissa got bigger, so the exponent goes up by 1: 0100\nAnswer: 0.1010000 0100",
    "shown": "Mantissa 01010000 (1). Exponent 0010 (1).",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/2. Marks for the explanation: the mantissa is correct, so 1 mark (1). The exponent should go down, because shifting left doubled the mantissa, so the exponent mark is lost; their answer stores 10, not 2.5 (1).",
    "comment": "Mantissa correct. The exponent was increased instead of decreased, so 0.1010000 0100 is 10, not 2.5. 1 mark."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This worked answer has three mistakes. Find each one and write the correct version.",
    "text": "Normalise 1.1110100 0000.\nA normalised negative mantissa starts 1.1, so shift left 2 places: 1.1010000.\nShifting left makes the mantissa bigger, so add 2 to the exponent: 0010.\nAnswer: 1.1010000 0010, which stores the same value as before.",
    "scheme": "A normalised negative mantissa starts 1.0, so shift 3 places to 1.0100000 (1). Shifting left means subtracting from the exponent: 0 − 3 = −3 = 1101 (1). Their answer stores −1.5, not −3/32, so the value has changed; the correct answer is 1.0100000 1101 (1).",
    "followup": [("Detective task: decode the teacher's answer 1.1010000 0010 and the original 1.1110100 0000. Use the two values to explain which of your corrections matters most.", 2,
                  "1.1010000 0010 = −1.5 and the original is −3/32 (1). The exponent must go down, or the value changes / both direction and number of places matter (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Two's complement (Term 1)", "marks": 2,
    "q": "In Term 1, 11101 and 101 were both −3 in two's complement. Use this to explain why the leading 1s in the mantissa 1.1101000 can be removed when normalising.",
    "scheme": "Extra 1s at the front of a negative two's complement number don't change its value / sign extension (1). So the leading 1s carry no information; shifting them out and adjusting the exponent keeps the value and frees bits for precision (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Normalise", "marks": 3,
    "q": "Complete this C# program. It reads an un-normalised mantissa and a 4-bit exponent, for example <b>00011000 0010</b>, normalises it and prints the result, here <b>01100000 0000</b>.",
    "starter": "using System;\n\nclass Program\n{\n    // a whole number as a 4-bit two's complement string, e.g. -3 -> 1101\n    static string ToBits(int n)\n    {\n        return Convert.ToString((n + 16) % 16, 2).PadLeft(4, '0');\n    }\n\n"
               "    static void Main()\n    {\n        string[] parts = Console.ReadLine().Trim().Split(' ');\n        string m = parts[0];\n        int e = Convert.ToInt32(parts[1], 2);\n        if (e >= 8) e -= 16;   // two's complement exponent\n\n"
               "        // while the first two mantissa bits are the same: shift the mantissa left one place and change the exponent\n\n"
               "        Console.WriteLine(m + \" \" + ToBits(e));\n    }\n}\n",
    "tests": [["00011000 0010", "01100000 0000"], ["11101000 0011", "10100000 0001"], ["11110100 0000", "10100000 1101"], ["00101000 0011", "01010000 0010"]],
    "scheme": "Loop runs while the first two mantissa bits are equal (1). Each pass shifts the mantissa left one place, filling with 0 on the right (1). Each pass subtracts 1 from the exponent, giving the correct output for positive and negative mantissas (1). A loop that never ends for an all-zero mantissa loses no marks here.",
    "followup": [("Try your program on 1.1100000 1001 (the value −1/512). Explain what goes wrong and name the problem.", 2,
                  "It needs a shift of 2, taking the exponent from −7 to −9, which is below −8 / doesn't fit in 4 bits (1). The number can't be normalised in this format: underflow (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Make a card sort for next year's class: four un-normalised floating point numbers (two positive, two negative) with their normalised forms. One of them must need the exponent to become negative. Give the working for each and the denary value that proves nothing changed.",
    "criteria": ["Four un-normalised patterns: two positive and two negative", "A correct normalised form for each, with the shift counted", "One normalised exponent is negative",
                 "The denary value of each before and after, matching"],
    "placeholder": "Card 1: ...",
    "scheme": "Four un-normalised patterns, two of each sign (1). Correct normalised forms with the shift and exponent change shown (1). At least one exponent ends up negative (1). Values before and after worked out and equal (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can recognise and normalise positive and negative floating point numbers',
 'Students can explain why floating point numbers are normalised']
CORE = {1: [1, 2, 4, 5, 6, 8, 9, 10], 2: [3, 7, 11]}
HELP = {
 9: ['Start with +0.15625 in binary.', "+0.15625 = 0.00101. Its two's complement is 1.11011. A normalised negative mantissa starts 1.0, so move the point.", '<pre>−0.15625 = 1.11011\nShift it so it starts 1.0: 1.011 × 2^___\nMantissa 1.0110000   Exponent ____</pre>'],
 11: ['For (a), turn each one into denary separately.', '0.0001100 with exponent 5: move the point 5 places right. 0.1100000 with exponent 2: move the point 2 places right.', '<pre>0.0001100 × 2^5 = 00011.00 = ___\n0.1100000 × 2^2 = 011.00000 = ___</pre>'],
 4: ["A normalised mantissa starts 0.1 (positive) or 1.0 (negative).", "If the first two bits are the same, a bit is wasted, so it isn't normalised."],
 5: ["Move the point right until the mantissa starts 0.1.", "One shift left, so take 1 off the exponent: 3 − 1 = 2."],
 6: ["A negative mantissa is normalised when it starts 1.0.", "Shift left until the first two bits are different, then take that many off the exponent."],
 7: ["Think about the bits at the start of an un-normalised mantissa.", "Normalising gives the most precision for the bits available, and gives each number one representation.", "Reason 1: ... Reason 2: ..."],
 8: ["Write 0.15625 in binary first.", "0.15625 = 0.00101. Move the point so it starts 0.1 and count the places moved.", "0.00101 = 0.101 × 2^___, so mantissa 0.1010000, exponent ___"],
 12: ["Check the direction the exponent moved.", "Shifting the mantissa left makes it bigger, so the exponent must go down to keep the same value.", "The mantissa mark is ___ because ... The exponent mark is ___ because ... Total: ___ / 2"],
 13: ["Check how many places to shift, which way the exponent goes, and the claim at the end.", "1.1110100 needs 3 shifts to reach 1.0100000. The exponent goes down by 3 to 1101. The teacher's answer changes the value.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["In two's complement, adding 1s to the left of a negative number keeps its value.", "11101 and 101 are both −3, so the extra 1s at the front add no information.", "Because 11101 and 101 both mean −3, ... so the leading 1s in 1.1101000 ..."],
 15: ["Keep shifting while the first two bits are the same.", "Each shift: drop the first bit, add a 0 at the end, and take 1 off e.", "<pre>while (m[0] == m[1] && m.Contains(\"1\") && m.Contains(\"0\"))\n{\n    m = m.Substring(1) + \"0\";\n    e--;\n}\nConsole.WriteLine(m + \" \" + ToBits(e));</pre>"],
 16: ["Start from a normalised number and un-normalise it on purpose.", "Shift the mantissa right and add 1 to the exponent each time (copy the sign bit for a negative). For a negative exponent, start with a small value such as 0.0625.", "Card 1: un-normalised ... normalised ... value before ... after ..."],
}
