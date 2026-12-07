# Prep notes sheet: Normalisation to third normal form (AQA 7517 4.10.3). Year 12 Paper 2, Term 3 Lesson 2.
# Sections follow the prep page tabs. Tip and questions from AQA 7517/2 June 2022 7.1, June 2023 5.1, June 2024 8.5.
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 2"
KICKER = "A Level · AQA 7517 · 4.10.3 Database design and normalisation"
SPEC = "4.10.3"
TITLE = "Normalisation: 1NF, 2NF and 3NF"

SECTIONS = [
 ("Why normalise?", "The four problems an unnormalised database causes. Describe what goes wrong in each, with an example, rather than just naming it."),
 ("First normal form (1NF)", "What a repeating group is, how it is removed, and why the key often becomes composite."),
 ("Second normal form (2NF)", "Functional dependency (A → B) and partial dependency. How to remove one, and which key must stay behind as a foreign key."),
 ("Third normal form (3NF)", "Non-key dependency, one example and its fix. The rule: the key, the whole key and nothing but the key."),
]
SUMMARY = "Why storing each fact in only one place matters"

TERMS = ["Repeating group", "Atomic value", "Functional dependency", "Partial dependency", "Non-key (transitive) dependency", "Third normal form"]

EXAMPLE_TITLE = "Worked example: normalise an order table"
EXAMPLE_NOTE = "Underline each primary key"
EXAMPLE = """<p class="mono" style="margin:.5mm 0 1mm">Order(OrderID, OrderDate, CustomerID, CustomerName, {ProductID, ProductName, Price, Qty})</p>
<p style="color:#444a55">The braces show a repeating group: one order can have many products.</p>
<table class="g">
<tr><th style="width:16%">Step</th><th>Relations after this step</th></tr>
<tr><td>1NF <small>remove the repeating group</small></td><td class="mono">Order(<u>OrderID, ProductID</u>, OrderDate, CustomerID, CustomerName, ProductName, Price, Qty)</td></tr>
<tr><td>2NF <small>remove partial dependencies</small></td><td class="w" style="height:13mm"></td></tr>
<tr><td>3NF <small>remove non-key dependencies</small></td><td class="w" style="height:13mm"></td></tr>
</table>"""

QUESTIONS = [
 ("State what is meant by a repeating group.", 1, 1),
 ("Result(<u>StudentID, TestID</u>, Score, StudentName). Explain why this relation is not in second normal form.", 2, 1),
 ("Employee(<u>EmployeeID</u>, Name, DeptID, DeptName). Explain why this is not in 3NF and write the relations that fix it.", 3, 3),
 ("Describe one problem that can occur with a database that is not normalised.", 2, 2),
]
TIP = "\"Data inconsistency\" or \"update anomalies\" on their own scored nothing in June 2024. Describe what happens: the same data stored twice can end up with two different values."
