# Prep notes sheet: E-R modelling, relationships and keys (AQA 7517 4.10.1, 4.10.2). Year 12 Paper 2, Term 3 Lesson 1.
# Sections follow the prep page tabs. Tip and questions from AQA 7517/2 June 2023 5.1, June 2024 8.1, June 2025 6.1/6.2.
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 1"
KICKER = "A Level · AQA 7517 · 4.10.1 and 4.10.2 Relational databases"
SPEC = "4.10.1 · 4.10.2"
TITLE = "E-R modelling, relationships and keys"

SECTIONS = [
 ("Relational databases", "Define entity, attribute and relation. Why does one long list cause problems when a student changes form?"),
 ("Keys", "Primary key, composite primary key and foreign key: what each one is, with an example. Why is a name a poor key?"),
 ("Relationships and E-R diagrams", "The two questions that find the degree. Draw the crow's foot. Where the foreign key goes, and how a many-to-many link is split."),
 ("Reading a design", "What a foreign key assumes about the real world, and what a composite key rules out. One example of each."),
]
SUMMARY = "How keys link relations without copying data"

TERMS = ["Entity", "Attribute", "Primary key (entity identifier)", "Composite primary key", "Foreign key", "Link entity"]

EXAMPLE_TITLE = "Worked example: find the degree and place the foreign key"
EXAMPLE_NOTE = "The first row is done for you"
EXAMPLE = """<table class="g">
<tr><th style="width:22%">Entities</th><th>One A has how many B?</th><th>One B has how many A?</th><th style="width:15%">Degree</th><th style="width:24%">Foreign key goes…</th></tr>
<tr><td>Teacher, Merit</td><td>Many</td><td>One</td><td>One-to-many</td><td class="mono">TeacherID in Merit</td></tr>
<tr><td>Customer, Order</td><td class="w"></td><td></td><td></td><td></td></tr>
<tr><td>Student, Locker</td><td class="w"></td><td></td><td></td><td></td></tr>
<tr><td>Student, Club</td><td class="w"></td><td></td><td></td><td></td></tr>
</table>
<p style="margin-top:1.5mm">For Student and Club, write the link entity in the exam format and underline its key:</p><div class="wl"></div>"""

QUESTIONS = [
 ("Explain why FirstName + LastName is not a suitable entity identifier for a Customer relation.", 1, 1),
 ("Product(<u>ProductID</u>, Name, SupplierID). State an assumption this design makes about products and suppliers.", 1, 1),
 ("Merit(<u>StudentID, TeacherID, DateAwarded</u>, Reason). Explain one thing this composite key prevents.", 2, 2),
 ("Students can join many clubs and each club has many students. Explain how this is represented in a relational database.", 3, 2),
]
TIP = "Only draw the relationships the database actually stores. In June 2025 many students linked Student to Teacher: true in real life, but the database links them only through Merit, so no mark."
