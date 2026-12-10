# Prep notes sheet: Boolean identities (AQA 7517 4.6.5.1). Year 12 Paper 2, Term 3 Lesson 4.
# Sections follow the prep page tabs. Every Boolean claim is checked by truth table (labcheck.same).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from labcheck import same
assert same("A·B·C + A·B·¬C", "A·B·(C + ¬C)") and same("A·B·(C + ¬C)", "A·B")
assert same("A·(A + B)", "A") and same("A·B + A·¬B + A·C", "A") and not same("¬A·B + A·¬C", "B + ¬C")
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 4"
KICKER = "A Level · AQA 7517 · 4.6.5.1 Using Boolean algebra"
SPEC = "4.6.5.1"
TITLE = "Boolean identities"

SECTIONS = [
 ("Fewer gates, same output", "What AQA means by a simpler expression. How ¬ and · are written on the site and on the exam paper. The order NOT, AND, OR."),
 ("Rules with one variable", "The four AND rules and the four OR rules, plus the double NOT. Note which OR rule does not behave like adding."),
 ("Expanding, factorising and absorption", "The distributive rule both ways, both absorption rules, and the A·B + A·¬B pattern step by step."),
 ("How AQA marks a simplification", "How the 4 marks are split, when marking stops, and why one line per step matters."),
]
SUMMARY = "How to make a Boolean expression simpler without changing its output"

TERMS = ["Logically equivalent", "Precedence", "Absorption", "Distributive rule", "Factorising", "Double NOT"]

EXAMPLE_TITLE = "Worked example: simplify A·B·C + A·B·¬C"
EXAMPLE_NOTE = "One rule per line. The first line is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:8%">Line</th><th style="width:46%">Expression</th><th>Rule used</th></tr>
<tr><td>1</td><td class="mono">A·B·(C + ¬C)</td><td>Factorise out A·B</td></tr>
<tr><td>2</td><td class="w"></td><td></td></tr>
<tr><td>3</td><td class="w"></td><td></td></tr>
</table>
<p style="margin-top:1.5mm;color:#444a55">Check your answer with a truth table for A = 1, B = 1 and both values of C.</p>"""

QUESTIONS = [
 ("State the result of X + ¬X and of X·¬X.", 2, 1),
 ("Simplify A·(A + B) and name the rule you used.", 2, 1),
 ("Using the rules of Boolean algebra, simplify A·B + A·¬B + A·C. Show your working.", 3, 3),
 ("Explain why ¬A·B + A·¬C can't be simplified using X + ¬X = 1.", 2, 2),
]
TIP = "AND is done before OR. The June 2023 examiners named cancelling B + ¬B across two different AND terms as the commonest error."
