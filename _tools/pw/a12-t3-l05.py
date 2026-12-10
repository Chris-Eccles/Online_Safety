# Prep notes sheet: De Morgan's laws (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 5.
# Sections follow the prep page tabs. Every Boolean claim is checked by truth table (labcheck.same).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from labcheck import same
assert same("¬(A·B + C)", "¬(A·B)·¬C") and same("¬(A·B)·¬C", "(¬A + ¬B)·¬C")
assert same("¬(A + B + C)", "¬A·¬B·¬C") and same("¬(¬A·B)", "A + ¬B") and same("¬A·¬B·¬C", "¬(A + B + C)")
assert not same("¬(A·B)", "¬A·¬B")
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 5"
KICKER = "A Level · AQA 7517 · 4.6.5.1 Using Boolean algebra"
SPEC = "4.6.5.1"
TITLE = "De Morgan's laws"

SECTIONS = [
 ("Break the line, change the sign", "Both laws, written with ¬ and as they look on the exam paper. What happens to each letter and each sign."),
 ("NAND and NOR, rewritten", "The laws with three letters and with whole terms. Using them backwards to save an operator."),
 ("Precedence survives De Morgan", "Why brackets are needed once ANDs become ORs. Copy the three steps for ¬(A·B + C)."),
 ("Only a matching pair cancels", "When two NOTs cancel and when they don't. The June 2023 mistake and the correct result."),
]
SUMMARY = "How to remove a NOT from a whole bracket safely"

TERMS = ["De Morgan's laws", "NAND", "NOR", "Precedence", "Double NOT"]

EXAMPLE_TITLE = "Worked example: ¬(A·B + C)"
EXAMPLE_NOTE = "The first line is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:8%">Line</th><th style="width:46%">Expression</th><th>What I did</th></tr>
<tr><td>1</td><td class="mono">¬((A·B) + C)</td><td>Bracketed the AND term so it stays together</td></tr>
<tr><td>2</td><td class="w"></td><td></td></tr>
<tr><td>3</td><td class="w"></td><td></td></tr>
</table>
<p style="margin-top:1.5mm;color:#444a55">Test your answer with A = 1, B = 1, C = 0. Both sides should give the same output.</p>"""

QUESTIONS = [
 ("Write ¬(A + B + C) so that every NOT is on a single letter.", 1, 1),
 ("Use De Morgan's laws to rewrite ¬(¬A·B). Show your working.", 2, 2),
 ("A student writes ¬(A·B) = ¬A·¬B. Use values of A and B to show this is wrong.", 2, 2),
 ("Rewrite ¬A·¬B·¬C using fewer logical operators.", 1, 1),
]
TIP = "Students who used De Morgan on the whole expression first, without brackets, lost every later mark in June 2025. Do the easy identities first."
