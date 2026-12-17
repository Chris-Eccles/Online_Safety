# A Level worksheet: Normalisation to 3NF (AQA 7517 4.10.3). Year 12 Paper 2, Term 3 Lesson 2.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l02
# Misconceptions targeted (AQA 7517/2): naming problems instead of describing them (June 2024 8.5, NE for 'data
# inconsistency', 'update anomalies', 'harder to query'); stating a property of normalised data without the problem it causes
# (June 2024 8.5); thinking a 3NF key must be one attribute (June 2022 7.1); losing the foreign key when splitting;
# confusing partial and non-key dependencies. Interleaving (SoW: ER modelling returns from L1): keys, link entities.
# EEF feedback: follow-up tasks on every 3+ mark answer; detective tasks ask students to find their own error.
COURSE = "alevel"
TITLE = "Normalisation: 1NF, 2NF and 3NF"
SPEC = "AQA 7517 4.10.3 Database design and normalisation"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 2"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.10.3. Normalise relations to third normal form and know why databases are normalised. A functional "
    "dependency A -> B means each value of A always has the same value of B. 1NF: no repeating groups, every attribute atomic. 2NF: 1NF and no "
    "partial dependencies (a non-key attribute depending on only part of a composite primary key); a 1NF relation with a single-attribute key is "
    "automatically 2NF. 3NF: 2NF and no non-key (transitive) dependencies (a non-key attribute depending on another non-key attribute). Slogan: "
    "the key, the whole key and nothing but the key. When an attribute is moved to a new relation its determinant stays behind as a foreign key. "
    "A composite primary key is allowed in 3NF (June 2022 7.1). Why normalise (June 2024 8.5 mark scheme): redundant data wastes storage; if data "
    "is stored more than once the copies could hold different values; every copy must be updated when it changes; it may not be possible to store "
    "data about one entity without creating a record for another (insertion); deleting a record for one entity may delete data about another "
    "(deletion). Not enough on their own: 'data redundancy', 'data inconsistency', 'update anomalies', 'harder to query', 'uses more space'. "
    "Trade-off: a normalised design needs joins in queries. Earlier: entity identifiers, foreign keys, link entities (Lesson 1).")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Show the key of each relation by writing <b>(key)</b> after it. "
          "When you describe a problem, say what goes wrong in the question's context: a label on its own scores nothing.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["A relation in 3NF can have a composite primary key.", True, "AQA June 2022 7.1: a single-attribute key is not a rule."],
     ["A partial dependency can happen in a relation whose primary key is a single attribute.", False, "There is no part of a single-attribute key to depend on."],
     ["A non-key dependency is removed when moving from 2NF to 3NF.", True, "Nothing but the key."],
     ["When you move an attribute into a new relation, its determinant is deleted from the original relation.", False, "The determinant stays as a foreign key, or the link is lost."],
     ["Writing 'data inconsistency' on its own describes a problem with unnormalised data.", False, "It names the problem. Describe it: two copies could hold different values."],
     ["ProductID → Price means each ProductID always comes with the same Price.", True, "That's a functional dependency."]]},
   {"type": "match", "q": "Match each normal form to what it removes.",
    "pairs": [["1NF", "Repeating groups"], ["2NF", "Partial dependencies"], ["3NF", "Non-key (transitive) dependencies"]]},
   {"type": "mcq", "q": "Entry(RunnerID, RaceID (composite key), Time, RaceDate). Which attribute is partially dependent?",
    "options": ["RaceDate", "Time", "RunnerID", "None of them"], "answer": 0,
    "why": "A race's date is the same for every runner: it depends on RaceID alone. Time needs both the runner and the race."},
   {"type": "cloze", "q": "Complete the slogan and what it means.",
    "text": "Every non-key attribute depends on the {{key}} (1NF), the {{whole}} key (2NF) and {{nothing}} but the key (3NF). "
            "An attribute that depends on another non-key attribute is a {{transitive}} dependency.",
    "bank": ["foreign", "part", "partial", "first"],
    "why": "Whole key rules out partial dependencies; nothing but the key rules out non-key ones."}]},

  {"stage": "challenge", "title": "Spot it and split it", "qs": [
   {"type": "sort", "q": "Which rule does each relation break? Keys are marked (key).",
    "bins": ["1NF", "2NF", "3NF"],
    "items": [["Pupil(PupilID (key), Name, Phone1, Phone2, Phone3)", 0, "A repeating group of phones."],
              ["Lesson(Room, Period (composite key), Teacher, RoomCapacity)", 1, "RoomCapacity depends on Room alone."],
              ["Book(ISBN (key), Title, PublisherID, PublisherName)", 2, "PublisherName depends on PublisherID."],
              ["Order(OrderID (key), Items) with Items = 'Pen, Glue'", 0, "A list in one cell."],
              ["Result(StudentID, TestID (composite key), Score, TestName)", 1, "TestName depends on TestID alone."],
              ["Car(Reg (key), ModelID, ModelName)", 2, "ModelName depends on ModelID."]]},
   {"type": "quick", "tag": "binary", "tagText": "🧩 Dependency", "marks": 1,
    "q": "Pupil(PupilID (key), Name, Form, FormTutor). Type the attribute that FormTutor depends on.", "accept": ["Form"], "why": "Form → FormTutor, a non-key dependency."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Hire(HireID (key), HireDate, BikeID, BikeModel, CustomerID, CustomerPhone). Normalise this relation to third normal form.",
    "scheme": "Hire(HireID (key), HireDate, BikeID, CustomerID) with both foreign keys kept (1). Bike(BikeID (key), BikeModel) (1). Customer(CustomerID (key), CustomerPhone) (1).",
    "followup": [("Check your Hire relation. Does it still say which bike and which customer each hire was for? If not, add what's missing and explain why it has to stay.", 2,
                  "Hire keeps BikeID and CustomerID (1). They are foreign keys: without them the link between a hire and its bike / customer is lost (1)."),
                 ("Normalise this similar relation: Loan(LoanID (key), LoanDate, BookID, BookTitle, MemberID, MemberEmail).", 3,
                  "Loan(LoanID (key), LoanDate, BookID, MemberID) (1). Book(BookID (key), BookTitle) (1). Member(MemberID (key), MemberEmail) (1).")]},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "Describe <b>two</b> problems that can occur with databases that are not fully normalised.",
    "scheme": "Any two described (AQA 7517/2 June 2024 8.5): storing data more than once wastes storage (1); copies of the same data could hold different values (1); every copy must be updated when the data changes (1); "
              "data about one entity can't be stored without creating a record for another (1); deleting a record for one entity may delete data about another (1). NE: 'data redundancy', 'data inconsistency', 'update anomaly', 'harder to query' on their own."},
   {"type": "mcq", "q": "Result(StudentID, TestID (composite key), Score, StudentName). After removing the partial dependency, which design is right?",
    "options": ["Result(StudentID, TestID (composite key), Score) and Student(StudentID (key), StudentName)", "Result(TestID (key), Score) and Student(StudentID (key), StudentName)",
                "Result(StudentID, TestID (composite key), Score, StudentName) and Student(StudentID (key))", "Result(StudentID (key), Score) and Test(TestID (key), StudentName)"], "answer": 0,
    "why": "StudentName moves out to a relation keyed on StudentID; Result keeps its composite key."}]},

  {"stage": "apply", "title": "Normalise, judge and explain", "qs": [
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "A gym records class bookings in one table: Booking(MemberID, ClassID (composite key), MemberName, ClassName, InstructorID, InstructorName, Room). Each class has one instructor and one room. Normalise it to 3NF.",
    "scheme": "Booking(MemberID, ClassID (composite key)) (1). Member(MemberID (key), MemberName) (1). Class(ClassID (key), ClassName, InstructorID, Room) (1). Instructor(InstructorID (key), InstructorName) (1).",
    "followup": [("One of your relations probably still has a non-key dependency. Find the attribute that depends on a non-key attribute, name its determinant, and write the relation that fixes it.", 2,
                  "InstructorName depends on InstructorID, which is not the key of Class (1). Instructor(InstructorID (key), InstructorName), with InstructorID kept in Class (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Describe two problems that can occur with databases that are not fully normalised.", "origMarks": 2,
    "candidate": "Problem 1: Data inconsistency.\nProblem 2: If a customer's address is stored in every order, changing it means updating every order or the orders will show different addresses.",
    "shown": "Any two described: data stored more than once wastes storage; copies could hold different values; every copy must be updated; can't store one entity without another; deleting one record deletes another entity's data. NE: names of problems alone.",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/2. Marks for the explanation: credits Problem 2 because it describes what goes wrong in context (1). Withholds Problem 1 because it only names the problem (1).",
    "comment": "Problem 2 scores: it says what happens and why. Problem 1 is a label; AQA's examiners gave 'data inconsistency' NE in June 2024."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This explanation has three mistakes. Find each one and write the correct version.",
    "text": "Car(Reg, ModelID, ModelName) is not in 2NF because ModelName depends on ModelID, which is a partial dependency. "
            "To fix it, ModelName and ModelID are both moved to Model(ModelID, ModelName) and removed from Car. "
            "This is better because a normalised database always runs queries faster.",
    "scheme": "Car has a single-attribute key, so it is in 2NF; ModelName depending on ModelID is a non-key (transitive) dependency, so it breaks 3NF (1). "
              "ModelID must stay in Car as a foreign key, or each car's model is lost (1). Normalisation doesn't make queries faster (joins can make them slower); the benefit is each fact stored once, so no copies that disagree (1).",
    "followup": [("Detective task: one of your corrections may still mix up 2NF and 3NF. Explain, using the word 'part', why a single-attribute key rules out partial dependencies.", 2,
                  "A partial dependency means depending on part of a composite key (1). A single-attribute key has no parts, so any dependency on a non-key attribute must be a non-key (transitive) dependency, breaking 3NF (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · E-R modelling (Lesson 1)", "marks": 2,
    "q": "After normalising OrderLine(OrderID, ProductID (composite key), Qty, ProductName) you get Product(ProductID (key), ProductName) and OrderLine(OrderID, ProductID (composite key), Qty). "
         "State the degree of the relationship between Product and OrderLine and explain which attribute makes the link.",
    "scheme": "One-to-many: one product appears on many order lines, each order line is for one product (1). ProductID in OrderLine is a foreign key referencing Product (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Does A determine B", "marks": 3,
    "q": "Complete this C# program. It reads n, then n rows of two values a,b (for example P1,0.50). It prints <b>Holds</b> if every value of a always comes with the same b, "
         "otherwise <b>Fails</b> and the a value that breaks it.",
    "starter": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        int n = Convert.ToInt32(Console.ReadLine());\n"
               "        Dictionary<string, string> seen = new Dictionary<string, string>();\n        for (int i = 0; i < n; i++)\n        {\n            string[] parts = Console.ReadLine().Split(',');\n"
               "            string a = parts[0], b = parts[1];\n            // if seen has a, and its stored value isn't b, print \"Fails \" + a and stop\n            // if seen doesn't have a, store b against a\n        }\n"
               "        Console.WriteLine(\"Holds\");\n    }\n}\n",
    "tests": [["4\nP1,0.50\nP2,1.20\nP1,0.50\nP3,2.00", "Holds"], ["3\nC1,Asha\nC2,Ben\nC1,Ana", "Fails C1"], ["2\nO1,10\nO1,2", "Fails O1"]],
    "scheme": "Uses the dictionary to look up a, e.g. seen.ContainsKey(a) (1). Compares the stored value with b and prints Fails with a when they differ, then stops (1). Stores new pairs and prints Holds when no clash is found (1).",
    "followup": [("Your program says ProductID → Price holds for this week's orders. Explain why that isn't enough to prove the dependency, and what the designer should check instead.", 2,
                  "Sample data can't prove a dependency for all future data (1). The designer checks the real-world rule, e.g. each product has one current price (1).")]}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Make up an unnormalised table of your own (at least six attributes) about something you know: a sports league, a playlist or a games library. Give it a repeating group, a partial dependency and a non-key dependency, "
         "then normalise it to 3NF and label each step.",
    "criteria": ["The starting table really has a repeating group, a partial dependency and a non-key dependency", "Each step is labelled 1NF, 2NF or 3NF with the reason",
                 "Every final relation has a key and keeps the foreign keys it needs", "No fact is stored twice in the final design"],
    "placeholder": "Starting table: ...",
    "scheme": "Starting table contains all three problems (1). Each step labelled with the dependency removed (1). Final relations have keys and foreign keys (1). Final design is in 3NF with no redundancy (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can state the rules for 1NF, 2NF and 3NF and spot which rule a relation breaks',
 'Students can normalise a relation to third normal form, keeping the foreign keys',
 'Students can describe the problems that normalisation prevents']
CORE = {1: [1, 2, 3, 4, 5, 6], 2: [7, 9, 10], 3: [8, 13]}
HELP = {
 7: ['The key is HireID. For each other attribute, ask: does it depend on HireID itself, or on something else in the table?', 'BikeModel depends on BikeID, and CustomerPhone depends on CustomerID. Those are transitive dependencies, so each moves to a new relation.', '<pre>Hire(HireID (key), HireDate, ___, ___)\nBike(BikeID (key), ___)\nCustomer(___ (key), CustomerPhone)</pre>'],
 10: ['The key is MemberID + ClassID. For each attribute, ask: does it need the whole key, part of it, or a non-key attribute?', 'MemberName needs only MemberID and ClassName needs only ClassID (partial dependencies). InstructorName depends on InstructorID (transitive).', '<pre>Booking(MemberID, ClassID (composite key))\nMember(MemberID (key), ___)\nClass(ClassID (key), ___, ___, Room)\nInstructor(___ (key), ___)</pre>'],
 5: ["1NF: repeating groups or lists. 2NF: depends on only part of a composite key. 3NF: depends on another non-key attribute.", "If the key is a single attribute, it can't break 2NF. Check those for 3NF instead."],
 6: ["Ask: if you knew one other attribute, would you know the tutor?", "Every pupil in the same form has the same form tutor."],
 8: ["Think about the same fact stored in many places.", "Wasted storage, copies that disagree after an update, or deleting one thing also deletes another.", "Problem 1: data is stored more than once, so ... Problem 2: ..."],
 11: ["The scheme says the name of a problem alone doesn't score. Check each one for a description.", "\"Data inconsistency\" is only a name. Problem 2 describes what happens.", "Problem 1 gets ___ because ... Problem 2 gets ___ because ... Total: ___ / 2"],
 12: ["Check the name of the dependency, what is moved, and the claim about speed.", "Car has a single key, so this is a non-key (3NF) dependency. ModelID stays in Car as a foreign key. Normalised databases often need joins, which can be slower.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Ask how many order lines one product can appear on, and how many products one order line has.", "ProductID is in both relations. In OrderLine it's part of the key and a foreign key.", "The relationship is ___ because ... The link is made by ..."],
 14: ["Use the dictionary to remember the first b seen for each a.", "If seen already has a and the stored value is different from b, print Fails and a, then stop. Otherwise add it.", "<pre>if (seen.ContainsKey(a) && seen[a] != b)\n{\n    Console.WriteLine(\"Fails \" + a);\n    return;\n}\nseen[a] = b;</pre>"],
 15: ["Pick a topic first, then build the table so it breaks each rule on purpose.", "Repeating group: several songs in one row. Partial dependency: a composite key where one attribute depends on half of it. Non-key: something that depends on another non-key attribute.", "Starting table: ... 1NF: removed the repeating group by ... 2NF: ... 3NF: ..."],
}
