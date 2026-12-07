# A Level prep: E-R modelling, relationships and keys (AQA 7517 4.10.1, 4.10.2). Year 12 Paper 2, Term 3 Lesson 1.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l01
# Misconceptions from AQA 7517/2 papers and examiners' reports: drawing many-to-many links that the database doesn't
# model directly (June 2025 6.2); not seeing what a composite entity identifier rules out, e.g. a teacher can't give the
# same student two merits on the same day (June 2025 6.1, under half got it); not seeing the assumption a one-to-many
# link makes, e.g. each product has only one supplier (June 2024 8.1); a name used as an identifier (rejected, June 2023
# 5.1); a foreign key put on the "one" side of a relationship.
COURSE = "alevel"
SPEC = "AQA 7517 4.10.1 and 4.10.2"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 1"
VIDEO = "/gcse/video/a12-t3-l01.mp4"
MINUTES = 8

PAGE = {
 "title": "E-R modelling, relationships and keys", "tint": "#E8EEF6",
 "ranks": ["Spreadsheet", "Table Maker", "Key Holder", "Modeller", "Database Designer"],
 "watch": {
  "heading": "From a messy list to linked tables", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A school keeps every merit in one long list: student name, form, tutor, teacher name, date and reason. A student changes form. How many rows might need changing?",
              "options": ["Every row for that student", "Exactly one row", "None: the list updates itself", "Only the newest row"], "answer": 0,
              "right": "Correct. The form is copied into every merit row for that student, so every copy has to change. Miss one and the data contradicts itself.",
              "wrong": "The student's form is written into every one of their merit rows. Think about how many copies there are."},
  "definition": "<p>A <b>relational database</b> stores data in several <b>relations</b> (tables). Each relation is about one kind of thing, called an <b>entity</b>, "
                "and the relations are linked by shared values rather than by copying data.</p><ul>"
                "<li><b>Entity:</b> a thing we store data about, e.g. Student, Teacher, Merit.</li>"
                "<li><b>Attribute:</b> one property of an entity, e.g. DateOfBirth.</li>"
                "<li><b>Entity identifier / primary key:</b> the attribute(s) whose value is unique to each record.</li>"
                "<li><b>Composite primary key:</b> a primary key made of two or more attributes together.</li>"
                "<li><b>Foreign key:</b> an attribute that is the primary key of another relation, used to link the two.</li></ul>"
                "<p>The exam writes entities as <b>Entity(Attribute1, Attribute2, ...)</b> and <u>underlines</u> the entity identifier.</p>",
  "defcheck": {"q": "In Merit(<u>MeritID</u>, StudentID, TeacherID, DateAwarded), what is StudentID?", "options": ["A foreign key", "The primary key", "A composite key", "An entity"], "answer": 0,
               "right": "Correct. StudentID is the primary key of the Student relation, so here it is a foreign key that links each merit to a student.",
               "wrong": "MeritID is underlined, so it is the primary key. StudentID is there to link to another relation."}},
 "ideas": [
  {"tab": "Entities and keys", "heading": "One relation per entity, one key per relation", "sub": "The key must be unique for every record that could ever exist.",
   "learn": [
    {"t": "read", "html": "<p>Each relation stores one entity, and each record (row) is one instance of it. The <b>primary key</b> picks out exactly one record. "
                          "It must be unique for every record that <i>could</i> be stored, including ones that don't exist yet.</p>"
                          "<p>Names are a poor choice: two students can share a name. AQA's mark scheme rejects FirstName + LastName as an identifier for a customer. "
                          "Most designs add a made-up ID such as StudentID or MeritID.</p>"},
    {"t": "compare", "h": "Three kinds of key", "cols": [["Primary key", "🔑", ["One attribute", "Unique in every record", "e.g. StudentID"]],
                                                            ["Composite key", "🔑🔑", ["Two or more attributes together", "No single one is unique", "e.g. BookingID + SeatNumber"]],
                                                            ["Foreign key", "🔗", ["The primary key of another relation", "Links the two relations", "Values can repeat"]]]},
    {"t": "mistake", "html": "thinking a composite key costs nothing. If Merit is keyed on StudentID + TeacherID + DateAwarded, the same teacher can never give the same student two merits on the same day, "
                             "because the second would have the same key. AQA June 2025: under half of students saw this."}],
   "checks": [
    {"type": "choice", "q": "Which is the best primary key for a Student relation?", "options": ["StudentID", "Surname", "FirstName + Surname", "DateOfBirth"], "answer": 0,
     "right": "Correct. A made-up ID is guaranteed to be unique. Names and dates of birth can be shared.", "wrong": "Could two students ever share this value? If they could, it can't be the key."},
    {"type": "choice", "q": "Booking(<u>BookingID</u>, ShowingID, CustomerID). AQA's examiners said many students also added ScreenNumber. Why is that wrong?",
     "options": ["ScreenNumber can already be found from the ShowingID, so it would be stored twice", "A booking has no screen", "ScreenNumber is a primary key", "Relations can have only three attributes"], "answer": 0,
     "right": "Correct. Each showing is in one screen, so Showing already stores it. Storing it again is redundant data.", "wrong": "Look at what the Showing relation already stores about each showing."}]},
  {"tab": "Relationships", "heading": "One-to-one, one-to-many, many-to-many", "sub": "Read a relationship both ways before you draw it.",
   "learn": [
    {"t": "flow", "h": "Work out the degree by asking two questions", "steps": [["1️⃣", "<b>One teacher</b><br>can award how many merits? Many"], ["2️⃣", "<b>One merit</b><br>is awarded by how many teachers? One"], ["➡️", "<b>Teacher to Merit</b><br>is one-to-many"]]},
    {"t": "read", "html": "<p>On an E-R diagram the <b>crow's foot</b> (a three-pronged end) marks the <i>many</i> side. A plain end marks the <i>one</i> side.</p><ul>"
                          "<li><b>One-to-one:</b> e.g. Student and Locker, if each student has one locker.</li>"
                          "<li><b>One-to-many:</b> e.g. Teacher and Merit. The foreign key goes in the relation on the <b>many</b> side: Merit stores TeacherID.</li>"
                          "<li><b>Many-to-many:</b> e.g. Student and Club. A relational database can't store this directly, so it is split with a <b>link entity</b> "
                          "(Membership) into two one-to-many relationships.</li></ul>"},
    {"t": "mistake", "html": "putting the foreign key on the 'one' side. Teacher can't hold a MeritID, because one teacher has many merits and an attribute holds one value. The foreign key always goes on the many side."},
    {"t": "tip", "html": "draw only the relationships the database actually stores. In June 2025 many students added Student to Teacher. It is true in real life, but the database links them only through Merit."}],
   "checks": [
    {"type": "choice", "q": "Each order is placed by one customer; a customer can place many orders. Where does the foreign key go?", "options": ["CustomerID goes in Order", "OrderID goes in Customer", "Both relations get each other's key", "Neither: use a link entity"], "answer": 0,
     "right": "Correct. Order is on the many side, so each order stores the one customer who placed it.", "wrong": "An attribute holds one value. Which side can hold just one value for the link?"},
    {"type": "choice", "q": "Students can join many clubs and clubs have many students. How is this stored in a relational database?",
     "options": ["A link entity, Membership(StudentID, ClubID), with two one-to-many relationships", "Put a list of ClubIDs in Student", "Put StudentID in Club", "It can't be stored"], "answer": 0,
     "right": "Correct. Membership has one record per student per club, so each side is one-to-many.", "wrong": "An attribute can't hold a list. What extra relation would turn many-to-many into two one-to-many links?"}]},
  {"tab": "Reading a design", "heading": "What a design assumes, and what it rules out", "sub": "AQA asks you to read designs as well as write them.",
   "learn": [
    {"t": "read", "html": "<p>Every key and every relationship is a <b>rule</b> about the real world. Exam questions ask what the rule assumes or prevents:</p><ul>"
                          "<li>Product(<u>ProductID</u>, Name, SupplierID): each product stores one SupplierID, so the design assumes each product has <b>only one supplier</b> (AQA June 2024).</li>"
                          "<li>Merit(<u>StudentID, TeacherID, DateAwarded</u>, Reason): the key rules out a second merit from the same teacher to the same student on the same day (AQA June 2025).</li>"
                          "<li>Showing(<u>ShowingID</u>, ScreenNumber, ...): each showing is in only one screen.</li></ul>"},
    {"t": "tip", "html": "to find an assumption, read each foreign key as a sentence: 'each <i>record</i> has exactly one <i>thing</i>'. Then ask whether real life could break it."}],
   "checks": [
    {"type": "choice", "q": "Animal(<u>AnimalID</u>, Name, Species, ZooName). What does this design assume?", "options": ["Each animal is at only one zoo", "Each zoo has only one animal", "No two animals share a name", "Each species lives in one zoo"], "answer": 0,
     "right": "Correct. Each animal record stores one ZooName, so it can't record an animal at two zoos (or the zoos it lived at before).", "wrong": "Read the foreign key as a sentence: each animal has exactly one..."},
    {"type": "order", "q": "Put these steps in order for designing a database from a description.", "steps": ["Pick out the entities (the nouns that need data stored)", "List each entity's attributes", "Choose an entity identifier for each one", "Decide the degree of each relationship", "Add foreign keys on the many side and split any many-to-many with a link entity"],
     "done": "Correct. Keys come before relationships, because the foreign keys you add are other relations' primary keys."}]}],
 "labs": [
  {"kind": "table", "title": "Hunt for a key", "icon": "🔑",
   "intro": "<p>Here is part of a school's Merit table. The school first planned to key it on other attributes and only later added MeritID. Tap column headings to choose attributes, then press <b>Is this a key</b>. "
            "The lab checks the rows: red rows show a clash.</p>",
   "table": {"cols": ["MeritID", "StudentID", "TeacherID", "DateAwarded", "Reason"],
             "rows": [["M101", "S12", "T4", "03/03/2027", "Homework"], ["M102", "S12", "T7", "03/03/2027", "Effort"], ["M103", "S15", "T4", "03/03/2027", "Homework"],
                      ["M104", "S12", "T4", "05/03/2027", "Kindness"], ["M105", "S20", "T7", "05/03/2027", "Homework"], ["M106", "S12", "T4", "05/03/2027", "Quiz win"]]},
   "challenges": [
    {"text": "Show that StudentID on its own can't be the key.", "result": "notkey", "cols": ["StudentID"]},
    {"text": "Show that StudentID + TeacherID can't be the key either.", "result": "notkey", "cols": ["StudentID", "TeacherID"]},
    {"text": "Show that StudentID + TeacherID + DateAwarded fails too, once a teacher gives the same student two merits in a day.", "result": "notkey", "cols": ["StudentID", "TeacherID", "DateAwarded"]},
    {"text": "Find a key that works.", "result": "key", "cols": ["MeritID"]}],
   "explain": [{"q": "The original design used StudentID, TeacherID and DateAwarded together as the entity identifier. Describe the limitation this caused.", "m": 1,
                "scheme": "The same teacher could not award the same student more than one merit on the same day (because the second record would have the same key) (1). AQA 7517/2 June 2025 6.1."}]}],
 "sort": {"heading": "Sort it: primary key, foreign key or neither?", "sub": "In Merit(<u>MeritID</u>, StudentID, TeacherID, DateAwarded, Reason), and the Student and Teacher relations.",
  "a": "🔑 Primary key", "b": "🔗 Foreign key", "c": "➖ Neither", "hint": "Is it underlined here? Is it the primary key of a different relation?",
  "cards": [["MeritID in Merit", "A", "Underlined: it identifies each merit."], ["StudentID in Student", "A", "The Student relation's own key."],
            ["StudentID in Merit", "B", "Links each merit to one student."], ["TeacherID in Merit", "B", "Links each merit to one teacher."],
            ["Reason in Merit", "C", "Just a property of the merit."], ["DateAwarded in Merit", "C", "Not a key once MeritID is added."],
            ["Surname in Student", "C", "Not unique, so it can't be a key."]]},
 "quiz": [
  ["A thing we store data about is called an…", ["Entity", "Attribute", "Key", "Index"], "e.g. Student, Teacher, Merit."],
  ["The attribute(s) that uniquely identify a record are the…", ["Primary key", "Foreign key", "Attribute list", "Relationship"], "Also called the entity identifier."],
  ["A primary key made of two attributes together is a…", ["Composite key", "Foreign key", "Double key", "Secondary key"], "Neither attribute is unique on its own."],
  ["In a one-to-many relationship, the foreign key goes in the relation on the…", ["Many side", "One side", "Both sides", "Neither side"], "An attribute holds one value."],
  ["A many-to-many relationship is stored using…", ["A link entity", "A list in one attribute", "Two primary keys in one relation", "A bigger key"], "It becomes two one-to-many links."],
  ["On an E-R diagram, the crow's foot shows the…", ["Many side", "One side", "Primary key", "Foreign key"], "Three prongs = many."],
  ["Why is Surname a poor primary key?", ["Two people can share a surname", "Surnames are too long", "It is text, not a number", "Keys must be dates"], "A key must be unique for every possible record."],
  ["Product(<u>ProductID</u>, Name, SupplierID) assumes each product has…", ["Only one supplier", "Many suppliers", "No supplier", "One product per supplier"], "One foreign key value per product."],
  ["A foreign key is…", ["The primary key of another relation", "Any attribute that isn't a key", "A key that has been deleted", "The first attribute in a relation"], "It links two relations."],
  ["Each person has one passport and each passport belongs to one person. This is…", ["One-to-one", "One-to-many", "Many-to-many", "Many-to-one only"], "One each way."]],
 "exam": [
  {"m": 1, "q": "Explain why a name is not a suitable entity identifier for a Customer relation.",
   "scheme": "Two (or more) customers could have the same name, so the name would not uniquely identify each customer (1)."},
  {"m": 1, "q": "Merit(<u>StudentID, TeacherID, DateAwarded</u>, Reason). Describe the limitation of this composite entity identifier.",
   "scheme": "The same teacher could not award the same student more than one merit on the same day (1). AQA 7517/2 June 2025 6.1."},
  {"m": 2, "q": "A library lends books. Each loan is of one book to one member; a member can have many loans and a book can be lent many times. "
               "Write entity descriptions for Member, Book and Loan, underlining the entity identifiers.",
   "scheme": "Member(<u>MemberID</u>, ...) and Book(<u>BookID</u>, ...) with sensible attributes and IDs underlined (1). "
             "Loan(<u>LoanID</u>, MemberID, BookID, DateOut, ...) with MemberID and BookID as attributes (foreign keys) (1). Accept a composite key such as BookID + DateOut for Loan. "
             "Reject names as identifiers."},
  {"m": 2, "q": "Explain why a many-to-many relationship between Student and Club cannot be stored directly in a relational database, and how it is resolved.",
   "scheme": "An attribute can only hold a single value, so neither relation can hold a list of the other's keys (1). "
             "A link entity / new relation, e.g. Membership(<u>StudentID, ClubID</u>), is created, giving two one-to-many relationships (1)."}],
 "flips": [["Entity", "A thing we store data about. One relation per entity."],
           ["Attribute", "One property of an entity: a column."],
           ["Primary key / entity identifier", "The attribute(s) unique to each record that could ever be stored."],
           ["Composite key", "A primary key made of two or more attributes together."],
           ["Foreign key", "The primary key of another relation, used to link them. On the many side."],
           ["One-to-many", "One A has many B; each B has one A. Crow's foot on the B end."],
           ["Many-to-many", "Split with a link entity into two one-to-many relationships."],
           ["Entity description", "Entity(Attribute1, Attribute2, ...) with the identifier underlined."]],
 "think": {"q": "A gym stores Member(<u>MemberID</u>, Name, ClassID) so that it knows which class each member goes to. In two or three sentences, explain what this design assumes and how you would change it if members can go to several classes.",
           "keys": ["one", "class", "many", "link", "attendance", "foreign", "key", "MemberID"]}
}
