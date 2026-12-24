# A Level prep: Normalisation to third normal form (AQA 7517 4.10.3). Year 12 Paper 2, Term 3 Lesson 2.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l02
# Misconceptions from AQA 7517/2: naming a problem ("data inconsistency", "update anomalies") instead of describing it
# earns nothing (June 2024 8.5: under half scored; NE. data redundancy / inconsistency); stating a property of
# normalised data ("not all attributes depend on the key") without saying why it is a problem (June 2024 8.5); believing a
# normalised relation's key must be one attribute (June 2022 7.1, option C); redundant attributes kept in a relation
# (June 2023 5.1: ScreenNumber in Booking).
COURSE = "alevel"
SPEC = "AQA 7517 4.10.3 Database design and normalisation"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 2"
VIDEO = "/gcse/video/a12-t3-l02.mp4?v=3"
MINUTES = 9

PAGE = {
 "title": "Normalisation: 1NF, 2NF and 3NF", "tint": "#E8EEF6",
 "ranks": ["Flat File", "Splitter", "Dependency Spotter", "Normaliser", "Third Normal Form"],
 "watch": {
  "heading": "Every fact stored once", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A shop stores every order line in one table, including the product's price. The price of pens goes up. What has to happen?",
              "options": ["Every row that mentions pens must be changed", "One row is changed", "Nothing: old orders keep their price", "The table is deleted and rebuilt"], "answer": 0,
              "right": "Correct. The price is copied into every row with a pen. Miss one and the table holds two different prices for the same pen.",
              "wrong": "The price is stored in every row about pens. Count the copies."},
  "definition": "<p><b>Normalisation</b> is splitting relations so that each fact is stored in exactly one place. A relation in <b>third normal form (3NF)</b> has:</p><ul>"
                "<li><b>1NF:</b> no repeating groups: every attribute holds one atomic value.</li>"
                "<li><b>2NF:</b> 1NF, and every non-key attribute depends on the <b>whole</b> primary key (no partial dependencies).</li>"
                "<li><b>3NF:</b> 2NF, and every non-key attribute depends on <b>nothing but</b> the key (no dependencies between non-key attributes).</li></ul>"
                "<p>The short version: each attribute depends on <b>the key, the whole key and nothing but the key</b>.</p>",
  "defcheck": {"q": "Which statement does a fully normalised database NOT have to meet?", "options": ["Every primary key is a single attribute", "There are no repeating groups", "Every attribute depends on the primary key", "No attribute depends on another non-key attribute"], "answer": 0,
               "right": "Correct (AQA June 2022 7.1). Composite keys are fine in 3NF, e.g. OrderLine(OrderID, ProductID, Qty).",
               "wrong": "Three of these are the 1NF, 2NF and 3NF rules. Which one is about how many attributes the key has?"}},
 "ideas": [
  {"tab": "1NF", "heading": "No repeating groups", "sub": "One value in each cell, one record for each fact.",
   "learn": [
    {"t": "read", "html": "<p>A <b>repeating group</b> is a set of attributes that can occur several times for one key value: a cell holding a list, or columns Product1, Product2, Product3.</p>"
                          "<p>To reach 1NF, remove the repeating group so each row holds one value per attribute. Usually the key becomes composite: an order with three products becomes three rows keyed on OrderID + ProductID.</p>"},
    {"t": "compare", "h": "Before and after 1NF", "cols": [["Not 1NF", "❌", ["Order 7: Pen, Ruler, Glue", "One cell holds a list", "Hard to search or count"]],
                                                         ["1NF", "✅", ["(7, Pen) (7, Ruler) (7, Glue)", "One value per cell", "Key: OrderID + ProductID"]]]},
    {"t": "tip", "html": "a 1NF relation whose primary key is a <b>single</b> attribute is automatically in 2NF: there is no 'part' of the key for anything to depend on."}],
   "checks": [
    {"type": "choice", "q": "Student(<u>StudentID</u>, Name, Subjects) stores 'Maths, Physics, CS' in Subjects. Which rule does it break?", "options": ["1NF: Subjects is a repeating group", "2NF: a partial dependency", "3NF: a non-key dependency", "None: it is normalised"], "answer": 0,
     "right": "Correct. One cell holds a list, so it isn't atomic.", "wrong": "Look at what one Subjects cell holds."},
    {"type": "choice", "q": "Which relation is certain to be in 2NF if it is in 1NF?", "options": ["Customer(<u>CustomerID</u>, Name, Town)", "OrderLine(<u>OrderID, ProductID</u>, Qty, ProductName)", "Result(<u>StudentID, TestID</u>, Score, StudentName)", "Lesson(<u>Room, Period</u>, Teacher, Subject)"], "answer": 0,
     "right": "Correct. With a one-attribute key there is no part of the key for anything to depend on.", "wrong": "A partial dependency needs a composite key. Which one has a single-attribute key?"}]},
  {"tab": "2NF", "heading": "The whole key", "sub": "Remove partial dependencies.",
   "learn": [
    {"t": "read", "html": "<p>A <b>functional dependency</b> A → B means each value of A always comes with the same value of B: ProductID → Price.</p>"
                          "<p>A <b>partial dependency</b> is a non-key attribute that depends on only <i>part</i> of a composite key. In "
                          "OrderLine(<u>OrderID, ProductID</u>, Qty, Price), Qty needs both, but Price depends on ProductID alone.</p>"
                          "<p>To reach 2NF, move the partially dependent attributes into a new relation keyed on the part they depend on: Product(<u>ProductID</u>, Price). "
                          "ProductID stays in OrderLine as a foreign key.</p>"},
    {"t": "flow", "h": "Fixing a partial dependency", "steps": [["🔍", "<b>Spot it</b><br>Price depends on ProductID only"], ["✂️", "<b>Move it</b><br>Product(<u>ProductID</u>, Price)"], ["🔗", "<b>Keep the link</b><br>ProductID stays in OrderLine"]]},
    {"t": "mistake", "html": "moving the attribute but forgetting to keep the foreign key. Without ProductID in OrderLine, nothing says which product each line was for."}],
   "checks": [
    {"type": "choice", "q": "Result(<u>StudentID, TestID</u>, Score, StudentName). Which attribute is partially dependent?", "options": ["StudentName", "Score", "TestID", "None"], "answer": 0,
     "right": "Correct. A student's name doesn't change from test to test: it depends on StudentID alone.", "wrong": "Which attribute would stay the same whichever test you looked at?"},
    {"type": "choice", "q": "After removing that partial dependency, which relations do you have?", "options": ["Result(<u>StudentID, TestID</u>, Score) and Student(<u>StudentID</u>, StudentName)", "Result(<u>StudentID, TestID</u>, Score, StudentName) and Student(<u>StudentID</u>)", "Result(<u>TestID</u>, Score) and Student(<u>StudentID</u>, StudentName)", "Result(<u>StudentID</u>, Score, StudentName)"], "answer": 0,
     "right": "Correct. StudentName moves out; StudentID stays in Result as part of the key and as a foreign key.", "wrong": "The key of Result shouldn't change, and StudentName should be stored once per student."}]},
  {"tab": "3NF and why", "heading": "Nothing but the key, and why it matters", "sub": "Remove non-key dependencies, then describe the problems they cause.",
   "learn": [
    {"t": "read", "html": "<p>A <b>non-key (transitive) dependency</b> is a non-key attribute that depends on another non-key attribute. In "
                          "Order(<u>OrderID</u>, OrderDate, CustomerID, CustomerName), CustomerName depends on CustomerID, which isn't the key. "
                          "Move it out: Customer(<u>CustomerID</u>, CustomerName).</p>"
                          "<p>Why normalise? AQA wants each problem <b>described</b>:</p><ul>"
                          "<li>Data stored more than once wastes storage space.</li>"
                          "<li>If data is stored more than once, every copy must be updated when it changes; miss one and two copies hold different values.</li>"
                          "<li>It may be impossible to store data about one entity without a record for another, e.g. a new product can't be added until someone orders it.</li>"
                          "<li>Deleting a record for one entity may delete the only data about another, e.g. deleting a customer's only order deletes the customer.</li></ul>"},
    {"t": "mistake", "html": "writing 'data inconsistency' or 'update anomalies' on their own. AQA June 2024 marked these NE (not enough). Say what goes wrong: two copies of the same data can end up with different values."}],
   "checks": [
    {"type": "choice", "q": "Which answer would earn the mark for 'describe a problem with a database that is not fully normalised'?",
     "options": ["If a price is stored in many rows, every row must be changed when it changes, or the rows will disagree", "Data inconsistency", "It has update anomalies", "Not all attributes depend on the primary key"], "answer": 0,
     "right": "Correct. It says what happens and why. The others only name the problem or state a property.", "wrong": "Three of these name a problem or a property. Which one describes what goes wrong?"},
    {"type": "choice", "q": "Employee(<u>EmployeeID</u>, Name, DeptID, DeptName). Which normal form is it in?", "options": ["2NF, not 3NF: DeptName depends on DeptID", "3NF", "1NF only: it has a partial dependency", "Not even 1NF"], "answer": 0,
     "right": "Correct. Single-attribute key, so it's 2NF; DeptName depends on a non-key attribute, so it isn't 3NF.", "wrong": "The key is one attribute, so partial dependencies are impossible. Check for non-key dependencies."}]}],
 "labs": [
  {"kind": "table", "title": "Find the dependencies", "icon": "🧩",
   "intro": "<p>A stationery shop's order lines, all in one table. Find the key, then use <b>What does this determine</b> to find the partial and non-key dependencies that normalisation removes.</p>",
   "table": {"cols": ["OrderID", "OrderDate", "CustomerID", "CustomerName", "ProductID", "ProductName", "Price", "Qty"],
             "rows": [["O1", "01/03", "C1", "Asha Patel", "P1", "Pen", "0.50", "10"], ["O1", "01/03", "C1", "Asha Patel", "P2", "Ruler", "1.20", "2"],
                      ["O2", "02/03", "C2", "Ben Cole", "P1", "Pen", "0.50", "5"], ["O3", "02/03", "C1", "Asha Patel", "P3", "Glue", "2.00", "1"],
                      ["O3", "02/03", "C1", "Asha Patel", "P1", "Pen", "0.50", "3"], ["O4", "04/03", "C3", "Cara Lin", "P2", "Ruler", "1.20", "1"]]},
   "challenges": [
    {"text": "Show that OrderID alone isn't a key.", "result": "notkey", "cols": ["OrderID"]},
    {"text": "Find the composite key.", "result": "key", "cols": ["OrderID", "ProductID"]},
    {"text": "Find a partial dependency on ProductID (part of the key).", "result": "dep", "from": ["ProductID"], "to": "Price"},
    {"text": "Find a partial dependency on OrderID.", "result": "dep", "from": ["OrderID"], "to": "OrderDate"},
    {"text": "Find the non-key dependency (one non-key attribute determining another).", "result": "dep", "from": ["CustomerID"], "to": "CustomerName"}],
   "explain": [{"q": "Using what you found, write this data as relations in third normal form. Underline each primary key.", "m": 3,
                "scheme": "Order(<u>OrderID</u>, OrderDate, CustomerID) (1). Customer(<u>CustomerID</u>, CustomerName) (1). Product(<u>ProductID</u>, ProductName, Price) and "
                          "OrderLine(<u>OrderID, ProductID</u>, Qty) (1). All three marks need the keys right; accept other sensible relation names."}]}],
 "sort": {"heading": "Sort it: which rule does it break?", "sub": "Each relation breaks exactly one rule.",
  "a": "1️⃣ 1NF", "b": "2️⃣ 2NF", "c": "3️⃣ 3NF", "hint": "Lists break 1NF. Part of a composite key breaks 2NF. A non-key attribute determining another breaks 3NF.",
  "cards": [["Pupil(<u>PupilID</u>, Name, Phone1, Phone2, Phone3)", "A", "A repeating group of phone numbers."], ["Order(<u>OrderID</u>, Items) where Items is 'Pen, Ruler'", "A", "A list in one cell."],
            ["OrderLine(<u>OrderID, ProductID</u>, Qty, ProductName)", "B", "ProductName depends on ProductID only."], ["Entry(<u>RunnerID, RaceID</u>, Time, RaceDate)", "B", "RaceDate depends on RaceID only."],
            ["Book(<u>ISBN</u>, Title, PublisherID, PublisherName)", "C", "PublisherName depends on PublisherID."], ["Pupil(<u>PupilID</u>, Name, Form, FormTutor)", "C", "FormTutor depends on Form."]]},
 "quiz": [
  ["1NF means…", ["No repeating groups: every value is atomic", "No partial dependencies", "No non-key dependencies", "Every key is one attribute"], "The first step."],
  ["2NF removes…", ["Partial dependencies", "Repeating groups", "All foreign keys", "Composite keys"], "Attributes that depend on part of the key."],
  ["3NF removes…", ["Non-key (transitive) dependencies", "Composite keys", "Foreign keys", "Repeating groups"], "Nothing but the key."],
  ["A partial dependency can only happen when the key is…", ["Composite", "A single attribute", "A foreign key", "Text"], "There must be a part to depend on."],
  ["ProductID → Price means…", ["Each ProductID always has the same Price", "Each Price has one ProductID", "Price is the key", "ProductID is a foreign key"], "A functional dependency."],
  ["The 3NF slogan is: depend on the key, the whole key and…", ["Nothing but the key", "Every foreign key", "The first attribute", "The table name"], "Whole key = 2NF, nothing but = 3NF."],
  ["Which earns the mark for a problem with unnormalised data?", ["Two copies of the same data can hold different values", "Data inconsistency", "Update anomaly", "It isn't normalised"], "Describe, don't just name."],
  ["After normalisation, the attribute you moved out also…", ["Leaves its key behind as a foreign key", "Is deleted from the database", "Becomes a composite key", "Is stored in every relation"], "The link must stay."],
  ["Is a composite primary key allowed in 3NF?", ["Yes", "No, never", "Only in 1NF", "Only with three attributes"], "AQA June 2022 7.1."],
  ["Employee(<u>EmpID</u>, DeptID, DeptName) breaks…", ["3NF", "1NF", "2NF", "No rule"], "DeptName depends on DeptID."]],
 "exam": [
  {"m": 2, "q": "Describe <b>two</b> problems that can occur with databases that are not fully normalised.",
   "scheme": "Any two described problems (AQA 7517/2 June 2024 8.5): redundant data wastes storage (1); if data is stored more than once the copies could hold different values / be inconsistent (1); "
             "every copy must be updated when the data changes (1); it may not be possible to store data about one entity without a record for another (1); deleting a record for one entity may delete data about another (1). "
             "NE: 'data redundancy', 'data inconsistency', 'update/insertion/deletion anomalies' named without description; NE: 'harder to query'."},
  {"m": 3, "q": "Hire(<u>HireID</u>, HireDate, BikeID, BikeModel, CustomerID, CustomerPhone). Normalise this relation to third normal form.",
   "scheme": "Hire(<u>HireID</u>, HireDate, BikeID, CustomerID) (1). Bike(<u>BikeID</u>, BikeModel) (1). Customer(<u>CustomerID</u>, CustomerPhone) (1). Foreign keys must stay in Hire."},
  {"m": 1, "q": "Explain why a relation in first normal form with a single-attribute primary key must also be in second normal form.",
   "scheme": "A partial dependency means depending on part of a composite key; with a single-attribute key there is no part of the key to depend on (1)."},
  {"m": 2, "q": "A school stores Pupil(<u>PupilID</u>, Name, Form, FormTutor). Explain why this is not in third normal form and what problem this could cause.",
   "scheme": "FormTutor depends on Form, a non-key attribute / there is a transitive dependency (1). The form tutor is stored for every pupil in the form, so if the tutor changes every pupil's record must be updated, or the records will disagree (1)."}],
 "flips": [["Functional dependency", "A → B: each value of A always comes with the same value of B."],
           ["1NF", "No repeating groups: every attribute holds one atomic value."],
           ["2NF", "1NF and no partial dependencies on part of a composite key."],
           ["3NF", "2NF and no non-key attribute depends on another non-key attribute."],
           ["Partial dependency", "Depends on only part of a composite key."],
           ["Non-key / transitive dependency", "A non-key attribute determined by another non-key attribute."],
           ["Why normalise", "Each fact once: no wasted space, no copies that disagree, no insert or delete problems."],
           ["After splitting", "Keep the moved key behind as a foreign key."]],
 "think": {"q": "A teacher says: 'Normalisation makes queries slower because you have to join tables back together.' In two or three sentences, explain whether a database designer should still normalise.",
           "keys": ["join", "copies", "inconsistent", "update", "storage", "consistent", "once", "trade"]}
}
