# A Level worksheet: E-R modelling, relationships and keys (AQA 7517 4.10.1, 4.10.2). Year 12 Paper 2, Term 3 Lesson 1.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l01
# Misconceptions targeted (AQA 7517/2 mark schemes and examiners' reports): names as identifiers (June 2023 5.1, rejected);
# redundant attributes such as ScreenNumber in Booking (June 2023 5.1); composite key limitation (June 2025 6.1, under half
# scored); extra many-to-many link drawn on an E-R diagram (June 2025 6.2); design assumption from a foreign key (June 2024
# 8.1); foreign key on the one side. Interleaving (SoW: new thread, recall how data is represented): ASCII codes as
# identifiers (T2 L1), check digits on IDs (T2 L3).
# EEF feedback: every 3+ mark answer has teacher-written follow-up tasks aimed at the likeliest missed point, so the
# feedback ends in something the student does (detective tasks, a similar question in a new context, correct a flawed answer).
COURSE = "alevel"
TITLE = "E-R modelling, relationships and keys"
SPEC = "AQA 7517 4.10.1 and 4.10.2"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 1"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517, 4.10.1 Conceptual data models and E-R modelling, 4.10.2 Relational databases. An entity is a thing "
    "data is stored about; an attribute is a property of an entity; an entity description is written Entity(Attribute1, Attribute2, ...) with "
    "the entity identifier underlined. A relational database stores data in relations (tables) linked by shared key values. Primary key / entity "
    "identifier: attribute(s) whose value is unique for every record that could be stored. Composite primary key: two or more attributes together. "
    "Foreign key: an attribute that is the primary key of another relation, used to link them; in a one-to-many relationship it goes in the relation "
    "on the many side. Many-to-many relationships cannot be stored directly (an attribute holds one value) and are resolved with a link entity, "
    "giving two one-to-many relationships. E-R diagrams use a crow's foot for the many end. Names, phone numbers and dates of birth are poor "
    "identifiers because they can be shared or change (AQA rejects FirstName + LastName as a Customer identifier). Exam points: a composite key "
    "StudentID + TeacherID + DateAwarded means the same teacher cannot award the same student more than one merit on the same day (June 2025); "
    "Product(ProductID, ..., SupplierID) assumes each product has only one supplier (June 2024); a redundant attribute is one that can already be "
    "found through a key in the relation, e.g. ScreenNumber in Booking when ShowingID is stored (June 2023); draw only relationships the database "
    "stores. Earlier topics: ASCII character codes; check digits.")

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Write entity descriptions as Entity(Attribute1, Attribute2) and show the entity identifier "
          "by putting it first and writing <b>(key)</b> after it, because you can't underline here. Before each written answer, reread the question's context.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["A primary key must be unique for every record that could be stored, not only the records stored now.", True, "A key that happens to be unique today can clash tomorrow."],
     ["In a one-to-many relationship the foreign key goes in the relation on the 'one' side.", False, "It goes on the many side: an attribute can only hold one value."],
     ["A composite primary key is made of two or more attributes together.", True, "No single one of them is unique on its own."],
     ["A relational database can store a many-to-many relationship directly between two relations.", False, "It needs a link entity, giving two one-to-many relationships."],
     ["FirstName + LastName is a suitable identifier for a Customer relation.", False, "Two customers can share a name. AQA's mark scheme rejects it."],
     ["A foreign key's values can repeat within a relation.", True, "Many merits can store the same TeacherID."]]},
   {"type": "match", "q": "Match each term to its meaning.",
    "pairs": [["Entity", "A thing we store data about"], ["Attribute", "One property of an entity"], ["Foreign key", "The primary key of another relation, used to link to it"],
              ["Link entity", "A relation that resolves a many-to-many relationship"]]},
   {"type": "mcq", "q": "Each order is for one customer, and a customer can place many orders. Which relation holds the foreign key?",
    "options": ["Order holds CustomerID", "Customer holds OrderID", "Both hold each other's key", "A link entity holds both"], "answer": 0,
    "why": "The many side holds the foreign key. Customer can't hold OrderID: one customer has many orders, and an attribute holds one value."},
   {"type": "cloze", "q": "Complete the description of resolving a many-to-many relationship.",
    "text": "Students join many clubs and clubs have many students. An attribute can only hold {{one}} value, so a new {{link}} entity, Membership, is created. "
            "Its entity identifier is the {{composite}} key StudentID + ClubID, and each of those attributes is also a {{foreign}} key.",
    "bank": ["many", "primary", "single-attribute", "repeating"],
    "why": "Membership has one record per student per club, so each side becomes one-to-many."}]},

  {"stage": "challenge", "title": "Keys and relationships", "qs": [
   {"type": "sort", "q": "Merit(MeritID (key), StudentID, TeacherID, DateAwarded, Reason) and Student(StudentID (key), Surname, Form). Sort each attribute.",
    "bins": ["Primary key", "Foreign key", "Neither"],
    "items": [["MeritID in Merit", 0, "It identifies each merit."], ["StudentID in Student", 0, "Student's own key."], ["StudentID in Merit", 1, "Links each merit to one student."],
              ["TeacherID in Merit", 1, "Links each merit to one teacher."], ["Surname in Student", 2, "Not unique."], ["Reason in Merit", 2, "A property of the merit."]]},
   {"type": "quick", "tag": "binary", "tagText": "🔗 Degree", "marks": 1,
    "q": "A Locker relation stores StudentID. Each student has exactly one locker and each locker belongs to one student. Type the degree of the relationship (one-to-one, one-to-many or many-to-many).",
    "accept": ["one-to-one", "one to one", "1:1", "1-1", "1 to 1"], "why": "One each way."},
   {"type": "quick", "tag": "binary", "tagText": "🔗 Degree", "marks": 1,
    "q": "Each film can be shown in many showings; each showing is of one film. Type the degree of the Film to Showing relationship.",
    "accept": ["one-to-many", "one to many", "1:m", "1:many", "1-m", "1 to many"], "why": "Ask it both ways: one film has many showings, one showing has one film."},
   {"type": "written", "tag": "exam", "marks": 1,
    "q": "Merit(StudentID, TeacherID, DateAwarded, Reason) uses StudentID + TeacherID + DateAwarded together as its entity identifier. Describe the limitation this causes.",
    "scheme": "The same teacher could not award the same student more than one merit on the same day (1). AQA 7517/2 June 2025 6.1. NE: 'it might not be unique' without a situation."},
   {"type": "written", "tag": "exam", "marks": 1,
    "q": "Product(ProductID (key), ProductName, Price, SupplierID). State an assumption that has been made in the design of this relation.",
    "scheme": "Each product is supplied by only one supplier (1). AQA 7517/2 June 2024 8.1. Accept: a product can't be bought from two suppliers."},
   {"type": "multi", "q": "Booking(BookingID (key), ShowingID, CustomerID, ScreenNumber, CustomerPhone). Showing(ShowingID (key), ScreenNumber, FilmID, ShowDate) and Customer(CustomerID (key), Name, Phone) exist. Tick the attributes in Booking that are redundant.",
    "options": ["ScreenNumber", "CustomerPhone", "ShowingID", "CustomerID", "BookingID"], "correct": [0, 1],
    "why": "ScreenNumber can be found from ShowingID and the phone from CustomerID. The ShowingID and CustomerID foreign keys are needed for those links."},
   {"type": "order", "q": "Put the steps for designing a database from a description in order.", "first": "the first step",
    "items": ["Pick out the entities that need data stored", "List each entity's attributes", "Choose an entity identifier for each entity",
              "Decide the degree of each relationship", "Add foreign keys on the many side and resolve many-to-many with link entities"],
    "why": "Foreign keys are other relations' primary keys, so the keys have to be chosen first."}]},

  {"stage": "apply", "title": "Design and judge", "qs": [
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "A music school runs lessons. Each lesson is taught by one teacher to one pupil on one instrument at a date and time. Teachers can teach several instruments and pupils can learn several instruments. "
         "Write entity descriptions for a design that stores this, showing each entity identifier and the foreign keys.",
    "scheme": "Pupil(PupilID (key), Name, ...) and Teacher(TeacherID (key), Name, ...) with made-up IDs (1). Instrument(InstrumentID (key), Name) (1). "
              "Lesson(LessonID (key), PupilID, TeacherID, InstrumentID, Date, Time), or a composite key such as TeacherID + Date + Time (1). "
              "A link entity for the teacher-instrument many-to-many, e.g. TeacherInstrument(TeacherID, InstrumentID (composite key)) (1). Reject names as identifiers.",
    "followup": [("Your design stores lessons but not which instruments each teacher can teach. Write the extra relation needed, show its key, and say which two relationships it creates.", 2,
                  "TeacherInstrument(TeacherID, InstrumentID) with the composite key (1). Two one-to-many relationships: Teacher to TeacherInstrument and Instrument to TeacherInstrument (1)."),
                 ("A student used Name as the key of Pupil. Find the problem and fix it: give a situation where Name fails as a key, then write the corrected relation.", 2,
                  "Two pupils could share a name, so the key wouldn't identify one record (1). Pupil(PupilID (key), Name, ...) (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Merit(StudentID, TeacherID, DateAwarded, Reason) uses StudentID, TeacherID and DateAwarded together as its entity identifier. Describe the limitation that this causes.", "origMarks": 1,
    "candidate": "The key might not be unique so there could be errors in the database.",
    "shown": "The same teacher could not award the same student more than one merit on the same day.",
    "exMark": 0,
    "scheme": "1 mark is given automatically for choosing 0/1. Marks for the explanation: says the answer is too vague / doesn't give a situation that can't be stored (1). "
              "Says what a scoring answer needs: a teacher giving the same student two merits on one day (1).",
    "comment": "No mark. 'Might not be unique' restates what a key is and names no situation. The answer needed the concrete limitation: the same teacher couldn't give the same student two merits on the same day."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This explanation has three mistakes. Find each one and write the correct version.",
    "text": "In the school database, Teacher has a one-to-many relationship with Merit, so the foreign key MeritID is stored in the Teacher relation. "
            "Students and clubs have a many-to-many relationship, which is stored by putting a list of ClubIDs in the Student relation. "
            "The best primary key for Student is Surname + DateOfBirth because no two students will ever share both.",
    "scheme": "The foreign key goes on the many side: TeacherID is stored in Merit, not MeritID in Teacher (1). A many-to-many relationship needs a link entity such as Membership(StudentID, ClubID); a list breaks atomic values (1). "
              "Surname + DateOfBirth can be shared (e.g. twins), so a made-up StudentID should be used (1).",
    "followup": [("One step of the club explanation is wrong. Write the link entity with its key, and explain why an attribute can't hold a list of ClubIDs.", 2,
                  "Membership(StudentID, ClubID) with a composite key (1). An attribute must hold a single atomic value / a list can't be searched or linked (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Check digits (Term 2)", "marks": 2,
    "q": "Many StudentIDs include a check digit as their last digit. Explain how this helps when a StudentID is typed in as a foreign key.",
    "scheme": "The check digit is calculated from the other digits, so the computer can recalculate it when the ID is typed in (1). A typing error (e.g. a wrong or swapped digit) is likely to give a different check digit, so the error is detected before a wrong link is stored (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Is it a key", "marks": 3,
    "q": "Complete this C# program. It reads a number n, then n rows of key values (for example S12,T4,05/03). It prints <b>Unique</b> if no two rows are the same, "
         "otherwise <b>Duplicate</b> and the number of the first row that repeats an earlier one (rows count from 1).",
    "starter": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        int n = Convert.ToInt32(Console.ReadLine());\n"
               "        HashSet<string> seen = new HashSet<string>();\n        for (int row = 1; row <= n; row++)\n        {\n            string key = Console.ReadLine();\n"
               "            // if seen already contains key, print \"Duplicate \" + row and stop (return)\n            // otherwise add key to seen\n        }\n"
               "        Console.WriteLine(\"Unique\");\n    }\n}\n",
    "tests": [["3\nS12,T4,03/03\nS12,T7,03/03\nS15,T4,03/03", "Unique"], ["4\nS12,T4,05/03\nS20,T7,05/03\nS12,T4,05/03\nS12,T4,05/03", "Duplicate 3"], ["2\nM1\nM1", "Duplicate 2"]],
    "scheme": "Checks whether the key is already in the set, e.g. seen.Contains(key) (1). Prints Duplicate with the right row number and stops (1). Adds each new key to the set and prints Unique only when no row repeats (1).",
    "followup": [("Your program checks the rows you have. Explain why passing this check doesn't prove that StudentID + TeacherID + DateAwarded is a suitable primary key.", 2,
                  "The key must be unique for every record that could ever be stored, not just today's data (1). E.g. a teacher could later award the same student a second merit on the same day (1).")]},
   {"type": "odd", "marks": 2, "q": "Which is the odd one out? Explain your choice.",
    "items": ["StudentID in Merit", "TeacherID in Merit", "ClubID in Membership", "MeritID in Merit"], "answer": 3,
    "why": "MeritID is Merit's own primary key. The other three are foreign keys linking to another relation.",
    "scheme": "Chooses MeritID in Merit (1, with a reason). Reason: it is the primary key of its own relation, whereas the others are foreign keys / primary keys of other relations used to link. Credit noting ClubID is also part of Membership's composite key."}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 10,
    "q": "Design a database for the school's Year 12 trip system: trips, students, the staff leading each trip (a trip can have several staff, and staff lead several trips) and the payments each student makes for a trip (a student can pay in instalments). "
         "Write the entity descriptions with keys, then list each relationship and its degree.",
    "criteria": ["Every entity has a sensible made-up identifier", "Foreign keys are on the many side", "Every many-to-many is resolved with a link entity", "Payments are stored so a student can pay several times for one trip"],
    "placeholder": "Trip(TripID (key), ...",
    "scheme": "Trip(TripID (key), ...), Student(StudentID (key), ...), Staff(StaffID (key), ...) (1). TripStaff(TripID, StaffID) composite key resolving the many-to-many (1). "
              "Payment(PaymentID (key), StudentID, TripID, Amount, Date) or equivalent so a student can pay several instalments (1). Relationships listed with correct degrees, foreign keys on the many side (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can identify the degree of a relationship and resolve a many-to-many relationship with a link entity',
 'Students can choose entity identifiers, including composite keys, and explain their limitations',
 'Students can write entity descriptions with primary and foreign keys from a written scenario']
CORE = {1: [1, 3, 4, 6, 7], 2: [2, 5, 8, 9, 10], 3: [11, 12]}
HELP = {
 12: ['Underline the nouns in the description: each thing the school stores data about is an entity.', 'You need Pupil, Teacher, Instrument and Lesson. Teachers and instruments are many-to-many, so they also need a link entity.', '<pre>Pupil(PupilID (key), Name)\nTeacher(TeacherID (key), Name)\nInstrument(InstrumentID (key), Name)\nLesson(LessonID (key), ___, ___, ___, Date, Time)\nTeacherInstrument(___, ___ (composite key))</pre>'],
 16: ['Look at the starter: seen remembers every key read so far.', 'A HashSet has Contains(key) to check and Add(key) to remember. return stops Main straight away.', '<pre>if (seen.Contains(key))\n{\n    Console.WriteLine("Duplicate " + row);\n    return;\n}\n___</pre>'],
 5: ["A primary key identifies a record in its own relation. A foreign key points at a record in another relation.", "If an attribute is the key somewhere else but not here, it's a foreign key. Ordinary details like Surname are neither."],
 6: ["Ask how many lockers one student has, then how many students one locker has.", "One on each side gives one-to-one."],
 7: ["Ask how many showings one film has, then how many films one showing has.", "Many showings to one film: the film is the 'one' side."],
 8: ["Imagine the same three values coming up twice.", "Think about the same teacher giving the same student a second merit on the same day.", "This identifier means that ... could not ... because ..."],
 9: ["Look at SupplierID. It's a single value.", "One SupplierID per product means the designer has assumed something about how many suppliers a product has.", "The design assumes that each product ..."],
 11: ["You can't choose keys until you know what the entities are.", "Entities first, then their attributes, then keys, then how they link."],
 13: ["Compare the answer with the mark scheme. It wants a concrete situation that can't be stored.", "\"Might not be unique\" just repeats what a key is. Does it name a real case?", "I would give ___ / 1 because ... A better answer would say ..."],
 14: ["Check where the foreign key goes, how many-to-many is stored, and whether the key is really unique.", "The foreign key goes on the many side (Merit). Many-to-many needs a link entity. Two students can share a surname and birthday.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 15: ["A check digit is worked out from the other digits.", "When a mistyped ID is entered, the check digit won't match, so the error is caught before a wrong link is stored.", "The check digit helps because ... so the foreign key ..."],
 17: ["Three of these point to another relation. One identifies its own record.", "MeritID is the primary key of Merit. The others are foreign keys.", "The odd one out is ___ because ..."],
 18: ["List the entities first: Trip, Student, Staff and Payment. Then look at each pair.", "Staff to Trip is many-to-many, so it needs a link entity. A student paying in instalments means many payments for one student on one trip.", "<pre>Trip(TripID (key), ...)\nStudent(StudentID (key), ...)\nStaff(StaffID (key), ...)\nTripLeader(TripID, StaffID (composite key))\nPayment(PaymentID (key), ...)\nRelationships: ...</pre>"],
}
