# Prep notes sheet: Floating point representation (AQA 7517 4.5.4.4). Year 12 Paper 2, Term 3 Lesson 7.
# Sections follow the prep page tabs. Every value is checked by labcheck.fp_is / fp_closest, so the build stops if one is wrong.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from labcheck import fp_is, fp_closest
fp_is("01011000", "0011", 5.5); fp_is("01010000", "0010", 2.5); fp_is("01100000", "1111", 0.375); fp_is("10100000", "0001", -1.5)
fp_is("01110000", "0010", 3.5); fp_closest(5.25, "01010100", "0011")
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 7"
KICKER = "A Level · AQA 7517 · 4.5.4.4 Floating point"
SPEC = "4.5.4.4"
TITLE = "Floating point representation"

SECTIONS = [
 ("A binary point that moves", "What the mantissa and exponent are, where the binary point sits, and what the exponent tells you."),
 ("Mantissa and exponent", "The place values of an 8-bit mantissa and a 4-bit exponent, with one example of each."),
 ("Floating point to denary", "The three steps. One example each with a positive exponent, a negative exponent and a negative mantissa."),
 ("Denary to floating point", "The steps for a positive number, then how a negative number is done. The −23.25 trap."),
]
SUMMARY = "How a mantissa and an exponent store a number"

TERMS = ["Mantissa", "Exponent", "Two's complement", "Binary point", "Sign bit", "Fixed point"]

EXAMPLE_TITLE = "Worked example: floating point to denary"
EXAMPLE_NOTE = "8-bit mantissa, 4-bit exponent, both two's complement"
EXAMPLE = """<table class="g">
<tr><th style="width:26%">Mantissa · exponent</th><th style="width:16%">Exponent</th><th style="width:30%">Point moved</th><th>Denary</th></tr>
<tr><td class="mono">0.1011000 · 0011</td><td>3</td><td class="mono">0101.1</td><td>5.5</td></tr>
<tr><td class="mono">0.1010000 · 0010</td><td class="w"></td><td></td><td></td></tr>
<tr><td class="mono">0.1100000 · 1111</td><td class="w"></td><td></td><td></td></tr>
<tr><td class="mono">1.0100000 · 0001</td><td class="w"></td><td></td><td></td></tr>
</table>"""

QUESTIONS = [
 ("State which bit shows whether a floating point number is positive or negative.", 1, 1),
 ("Calculate the denary value of mantissa 01110000, exponent 0010. Show your working.", 2, 2),
 ("Write the normalised floating point representation of 5.25 using an 8-bit mantissa and a 4-bit exponent.", 3, 2),
 ("Explain why an exponent of 1110 does not make the number negative.", 2, 2),
]
TIP = "Work out the exponent first. A negative exponent moves the point left. In June 2023 many students moved it right and got 6.5 for 13/128."
