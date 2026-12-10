# Prep notes sheet: Boolean simplification exam practice (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 6.
# Sections follow the prep page tabs. Every Boolean claim is checked by truth table (labcheck.same).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from labcheck import same
assert same("¬(A + ¬B)·C + A·C", "¬A·B·C + A·C") and same("¬A·B·C + A·C", "C·(¬A·B + A)") and same("C·(¬A·B + A)", "C·(A + B)")
assert same("A·B + ¬(¬A + ¬B) + A·¬B", "A") and same("¬A + ¬B", "¬(A·B)") and same("¬A·B + A·¬B", "(A + B)·¬(A·B)")
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 6"
KICKER = "A Level · AQA 7517 · 4.6.5.1 Using Boolean algebra"
SPEC = "4.6.5.1"
TITLE = "Boolean simplification: exam practice"

SECTIONS = [
 ("Four marks, one answer", "How the 4 marks are split, what earns a working mark, and when marking stops."),
 ("The order of attack", "The five checks in order. The two past-paper answers that were not simple enough, and what was expected."),
 ("A·¬B + B·¬(¬A + ¬B·C)", "The trap in this expression and the route to A. Note the rule used at each step."),
 ("¬(A·B + ¬A·C + B·C + ¬B·A)", "Why the inside is simplified first. The steps that lead to ¬(A + C)."),
]
SUMMARY = "How to collect every mark on a 4-mark simplification"

TERMS = ["Working mark", "Identity", "Factorising", "De Morgan's laws", "XOR (⊕)", "Logical operator"]

EXAMPLE_TITLE = "Worked example: simplify ¬(A + ¬B)·C + A·C"
EXAMPLE_NOTE = "Name the rule on every line. The first line is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:8%">Line</th><th style="width:46%">Expression</th><th>Rule used</th></tr>
<tr><td>1</td><td class="mono">¬A·B·C + A·C</td><td>De Morgan, then ¬¬B = B</td></tr>
<tr><td>2</td><td class="w"></td><td></td></tr>
<tr><td>3</td><td class="w"></td><td></td></tr>
</table>
<p style="margin-top:1.5mm;color:#444a55">Count the operators in your last line. Could it have fewer?</p>"""

QUESTIONS = [
 ("State how the marks are split in a 4-mark simplification question.", 2, 1),
 ("Write ¬A·B + A·¬B using a single logical operator.", 1, 1),
 ("Using the rules of Boolean algebra, simplify A·B + ¬(¬A + ¬B) + A·¬B. Show your working.", 3, 3),
 ("A student's last line is ¬A + ¬B. Rewrite it with fewer logical operators.", 1, 1),
]
TIP = "Count operators at the end. In June 2025, ¬A·¬C was rejected because ¬(A + C) uses one fewer."
