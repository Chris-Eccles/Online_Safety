# Prep notes sheet: Data modelling exam practice (AQA 7517 4.10.1 to 4.10.3). Year 12 Paper 2, Term 3 Lesson 3.
# Sections follow the prep page tabs. Tip from AQA 7517/2 examiners' reports (limitation answers need a concrete situation).
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 3"
KICKER = "A Level · AQA 7517 · 4.10.1 to 4.10.3 Data modelling"
SPEC = "4.10.1 to 4.10.3"
TITLE = "Data modelling: exam practice"

SECTIONS = [
 ("Designing from a scenario", "The four-step method: nouns, one-to-many both ways, lists, redundancy. Write each step with a short example."),
 ("Completing a normalised design", "The three missing relations in the cinema example, keys underlined. Why the seats need their own relation."),
 ("Limits, assumptions and diagrams", "How to word a key limitation, how to read an assumption from a foreign key, and the crow's foot rule."),
 ("Turning knowledge into marks", "A 0-mark and a 2-mark answer to the same question. What the full-mark answer does that the other doesn't."),
]
SUMMARY = "How to turn a written scenario into a set of relations"

TERMS = ["Relation", "Foreign key", "Composite key", "Redundant attribute", "Design assumption", "Limitation of a key"]

EXAMPLE_TITLE = "Worked example: a vet surgery"
EXAMPLE_NOTE = "The first row is done for you"
EXAMPLE = """<p style="margin:.5mm 0 1mm;color:#444a55">Each owner can have several pets. Each pet can have many appointments. Each appointment is with one vet.</p>
<table class="g">
<tr><th style="width:24%">Entities</th><th style="width:30%">Which side is the many?</th><th>Foreign key goes…</th></tr>
<tr><td>Owner, Pet</td><td>Pet</td><td class="mono">OwnerID in Pet</td></tr>
<tr><td>Pet, Appointment</td><td class="w"></td><td></td></tr>
<tr><td>Vet, Appointment</td><td class="w"></td><td></td></tr>
</table>
<p style="margin-top:1.5mm">Write the Appointment relation in the exam format and underline its key:</p><div class="wl"></div>"""

QUESTIONS = [
 ("Loan(<u>MemberID, BookID</u>, LoanDate). Describe a limitation of this entity identifier.", 1, 1),
 ("Pet(<u>PetID</u>, Name, OwnerID). State the assumption this design makes about pets and owners.", 1, 1),
 ("A student can go on many trips. Explain why the trips should not be stored as a field in the Student relation.", 2, 2),
 ("Explain why a Customer relation should use a CustomerID as its key, and not the customer's telephone number.", 2, 2),
]
TIP = "\"It might not be unique\" scores nothing for a limitation. Give a situation from the question: \"a member couldn't borrow the same book twice\"."
