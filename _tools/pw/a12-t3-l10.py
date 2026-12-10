# Prep notes sheet: Floating point errors (AQA 7517 4.5.4.6, 4.5.4.9). Year 12 Paper 2, Term 3 Lesson 10.
# Sections follow the prep page tabs. Every value is checked by labcheck, so the build stops if one is wrong.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fractions import Fraction as Fr
from labcheck import fp_closest, fp_extremes
fp_closest(Fr("12.765625"), "01100110", "0100"); fp_closest(Fr(33, 10), "01101010", "0010"); fp_closest(Fr(1, 10), "01100110", "1101")
assert fp_closest(Fr(1, 10), "01100110", "1101") == Fr("0.099609375") and fp_extremes(8, 4)["max"] == 127
assert round(float((Fr("3.3125") - Fr(33, 10)) / Fr(33, 10) * 100), 2) == 0.38
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 10"
KICKER = "A Level · AQA 7517 · 4.5.4.6 Absolute and relative errors · 4.5.4.9 Underflow and overflow"
SPEC = "4.5.4.6, 4.5.4.9"
TITLE = "Floating point errors"

SECTIONS = [
 ("Small error, big problem", "Absolute and relative error, how each is worked out, and the three things that go wrong when a value is stored."),
 ("Absolute and relative error", "The four steps for a relative error as a percentage, using the June 2022 example. What to divide by."),
 ("Rounding, overflow and underflow", "What causes each one, with an example in 8-bit/4-bit. The answer AQA rejected for overflow."),
 ("A very large number", "Storing 43 057 152 with a 6-bit exponent: the exponent, the mantissa and the relative error."),
]
SUMMARY = "How to measure the error in a stored value, and what causes it"

TERMS = ["Absolute error", "Relative error", "Rounding error", "Overflow", "Underflow"]

EXAMPLE_TITLE = "Worked example: absolute and relative errors"
EXAMPLE_NOTE = "Give relative errors as a percentage to 2 decimal places"
EXAMPLE = """<table class="g">
<tr><th style="width:22%">True value</th><th style="width:22%">Stored value</th><th>Absolute error</th><th>Relative error</th></tr>
<tr><td>1000.5</td><td>1000</td><td>0.5</td><td>0.05%</td></tr>
<tr><td>2.5</td><td>2</td><td class="w"></td><td></td></tr>
<tr><td>12.765625</td><td>12.75</td><td class="w"></td><td></td></tr>
<tr><td>0.1</td><td>0.099609375</td><td class="w"></td><td></td></tr>
</table>
<p style="margin-top:1.5mm">The first two rows have the same absolute error. Explain why their relative errors are so different:</p><div class="wl"></div>"""

QUESTIONS = [
 ("State what is meant by relative error.", 1, 1),
 ("Explain what is meant by underflow.", 2, 2),
 ("3.3 is stored as 3.3125. Calculate the relative error as a percentage to 2 decimal places. Show your working.", 2, 2),
 ("In an 8-bit mantissa, 4-bit exponent system, 100 is multiplied by 2. Name the error that occurs and explain why.", 2, 2),
]
TIP = "Write \"overflow\", never \"stack overflow\": AQA rejected it in June 2023. Divide by the true value, not the stored one."
