# Prep notes sheet: Normalising floating point (AQA 7517 4.5.4.8). Year 12 Paper 2, Term 3 Lesson 8.
# Sections follow the prep page tabs. Every value is checked by labcheck.fp_is, so the build stops if one is wrong.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from labcheck import fp_is, fp_value, normalised
for (um, ue), (nm, ne) in [(("00011000", "0010"), ("01100000", "0000")), (("00101000", "0011"), ("01010000", "0010")),
                           (("11110100", "0001"), ("10100000", "1110")), (("00001100", "0000"), ("01100000", "1101")),
                           (("00010110", "0101"), ("01011000", "0011"))]:
    assert not normalised(um) and normalised(nm) and fp_value(um, ue) == fp_value(nm, ne), (um, ue, nm, ne)
fp_is("01100000", "1111", 0.375)
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 8"
KICKER = "A Level · AQA 7517 · 4.5.4.8 Normalisation of floating point form"
SPEC = "4.5.4.8"
TITLE = "Normalising floating point"

SECTIONS = [
 ("Same number, wasted bits", "What normalised means, and the two reasons for normalising."),
 ("Normalised or not", "How the first two mantissa bits show it, for positive and negative numbers. Why zero has no normalised form."),
 ("Shift left, take off the exponent", "The four steps, with the positive and negative examples. Why the exponent goes down."),
 ("Storing numbers below 1", "Normalising 0.15625 and −0.15625. Which way the exponent goes when the point moves right."),
]
SUMMARY = "Why and how a floating point number is normalised"

TERMS = ["Normalised", "Wasted bits", "Precision", "Unique representation", "Underflow"]

EXAMPLE_TITLE = "Worked example: normalise each number"
EXAMPLE_NOTE = "8-bit mantissa, 4-bit exponent. The first row is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:26%">Mantissa · exponent</th><th style="width:14%">Shift left</th><th style="width:16%">New exponent</th><th>Normalised</th></tr>
<tr><td class="mono">0.0011000 · 0010</td><td>2</td><td class="mono">0000</td><td class="mono">0.1100000 · 0000</td></tr>
<tr><td class="mono">0.0101000 · 0011</td><td class="w"></td><td></td><td></td></tr>
<tr><td class="mono">1.1110100 · 0001</td><td class="w"></td><td></td><td></td></tr>
<tr><td class="mono">0.0001100 · 0000</td><td class="w"></td><td></td><td></td></tr>
</table>
<p style="margin-top:1.5mm;color:#444a55">Decode one row before and after. Both should give the same value.</p>"""

QUESTIONS = [
 ("State how you can tell that a mantissa is normalised.", 1, 1),
 ("Give two reasons why floating point numbers are normalised.", 2, 2),
 ("Normalise mantissa 00010110, exponent 0101. Show your working.", 2, 2),
 ("Write the normalised representation of 0.375 using an 8-bit mantissa and a 4-bit exponent.", 2, 2),
]
TIP = "Shifting the mantissa left makes it bigger, so subtract the shift from the exponent. A wrong exponent was one of the commonest errors in June 2024."
