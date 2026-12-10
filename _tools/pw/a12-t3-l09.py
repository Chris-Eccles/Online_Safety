# Prep notes sheet: Range, precision and rounding (AQA 7517 4.5.4.5, 4.5.4.7). Year 12 Paper 2, Term 3 Lesson 9.
# Sections follow the prep page tabs. Every value is checked by labcheck, so the build stops if one is wrong.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fractions import Fraction as Fr
from labcheck import fp_extremes, fp_closest
for mb, eb, mx, mn, sp in [(8, 4, 127, -128, Fr(1, 512)), (9, 3, Fr(255, 32), -8, Fr(1, 32)), (10, 2, Fr(511, 256), -2, Fr(1, 8))]:
    x = fp_extremes(mb, eb); assert (x["max"], x["mostneg"], x["minpos"]) == (mx, mn, sp), (mb, eb, x)
assert fp_extremes(8, 5)["mostneg"] == -32768
fp_closest(Fr(33, 10), "01101010", "0010")
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 9"
KICKER = "A Level · AQA 7517 · 4.5.4.5 Rounding errors · 4.5.4.7 Range and precision"
SPEC = "4.5.4.5, 4.5.4.7"
TITLE = "Range, precision and rounding"

SECTIONS = [
 ("Twelve bits, two jobs", "What precision and range mean, which part of the number controls each, and what a rounding error is."),
 ("The biggest and smallest values", "The largest, most negative and smallest positive values for 8-bit/4-bit, and the bit patterns that give them."),
 ("Trading range for precision", "What changes when bits move between mantissa and exponent. The two ways to gain precision. Fixed v floating point."),
 ("The closest value that fits", "Why 0.1 can't be stored exactly. The four steps for the closest value, using 12.765625."),
]
SUMMARY = "How the split between mantissa and exponent affects range and precision"

TERMS = ["Precision", "Range", "Rounding error", "Implied bit", "Most negative value", "Smallest positive value"]

EXAMPLE_TITLE = "Worked example: three ways to split 12 bits"
EXAMPLE_NOTE = "Normalised, two's complement. The first row is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:22%">Mantissa / exponent</th><th>Largest</th><th>Most negative</th><th>Smallest positive</th></tr>
<tr><td>8 / 4</td><td>127</td><td>−128</td><td>1/512</td></tr>
<tr><td>9 / 3</td><td class="w"></td><td></td><td></td></tr>
<tr><td>10 / 2</td><td class="w"></td><td></td><td></td></tr>
</table>
<p style="margin-top:1.5mm">Which split gives the most precision, and which the most range?</p><div class="wl"></div>"""

QUESTIONS = [
 ("State what is meant by the precision of a floating point number.", 1, 1),
 ("A normalised format has an 8-bit mantissa and a 5-bit exponent, both two's complement. Calculate the most negative value it can store.", 2, 2),
 ("Write the closest normalised representation of 3.3 using an 8-bit mantissa and a 4-bit exponent. Show your working.", 3, 3),
 ("State one advantage of fixed point over floating point when both use the same number of bits.", 1, 1),
]
TIP = "The most negative value uses the largest exponent, not the most negative one. Just under half got this right in June 2024."
