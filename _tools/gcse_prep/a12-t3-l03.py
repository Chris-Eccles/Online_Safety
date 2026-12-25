# A Level prep: Normalisation and data modelling exam practice (AQA 7517 4.10.1 to 4.10.3). Year 12 Paper 2, Term 3 Lesson 3.
# Build with: python3 _tools/build_gcse_prep.py a12-t3-l03
# Built around AQA 7517/2 June 2023 Q5.1 (complete a normalised cinema design: relatively few got 5/5; common errors were a
# redundant ScreenNumber in Booking and trying to store a booking for several seats in one relation), June 2025 6.1/6.2
# (composite key limitation; extra many-to-many link drawn), June 2024 8.1 (design assumption) and 8.5 (describe, not name).
COURSE = "alevel"
VIDEO = "/gcse/video/a12-t3-l03.mp4?v=1"
SPEC = "AQA 7517 4.10.1 to 4.10.3"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 3"
MINUTES = 9

PAGE = {
 "title": "Data modelling: exam practice", "tint": "#E8EEF6",
 "ranks": ["Reader", "Spotter", "Splitter", "Designer", "Examiner"],
 "watch": {
  "heading": "Designing from a scenario", "sub": "Make a prediction, then read the method.",
  "predict": {"q": "A cinema customer books three seats for one showing. How many records does a fully normalised design store for that booking's seats?",
              "options": ["Three: one record per seat, linked to one booking record", "One: the three seat numbers go in one field", "Three booking records, each repeating the customer's details", "None: seats are worked out from the screen"], "answer": 0,
              "right": "Correct. One Booking record, then three AssignedSeat records (BookingID, SeatNumber). This is exactly the AQA June 2023 design.",
              "wrong": "A field can't hold a list, and customer details shouldn't be repeated. Think: one booking, many seats."},
  "definition": "<p>Exam design questions give a scenario and some relations already written. A reliable method:</p><ul>"
                "<li><b>Nouns:</b> underline the things that need data stored. Each becomes a relation.</li>"
                "<li><b>One-to-many:</b> for each pair, ask 'one X has how many Y?' both ways. The foreign key goes on the many side.</li>"
                "<li><b>Lists:</b> anything that can happen several times for one record (several seats in one booking) needs its own relation.</li>"
                "<li><b>Redundancy check:</b> for every attribute, ask 'can I already find this from a key in this relation?' If yes, remove it.</li>"
                "<li><b>Keys:</b> underline the identifier of every relation, including composite ones.</li></ul>",
  "defcheck": {"q": "Showing(<u>ShowingID</u>, ScreenNumber, FilmID, ShowTime, ShowDate) exists. Should Booking also store ScreenNumber?", "options": ["No: it can be found from ShowingID, so it would be redundant", "Yes: every booking needs a screen", "Yes: it makes Booking's key composite", "No: screens aren't stored anywhere"], "answer": 0,
               "right": "Correct. This was the commonest mistake in June 2023 5.1.", "wrong": "Booking stores ShowingID. What does Showing already tell you?"}},
 "ideas": [
  {"tab": "Build the design", "heading": "Completing a normalised design", "sub": "Worked through the cinema question (AQA June 2023 5.1).",
   "learn": [
    {"t": "read", "html": "<p>Given: Screen(<u>ScreenNumber</u>, Capacity), Seat(<u>SeatNumber, ScreenNumber</u>, SeatType), Film(<u>FilmID</u>, ...), Showing(<u>ShowingID</u>, ScreenNumber, FilmID, ShowTime, ShowDate). "
                          "A customer (name, phone) books one or more specific seats for a showing. The three missing relations:</p><ul>"
                          "<li>Customer(<u>CustomerID</u>, FirstName, LastName, TelephoneNumber)</li>"
                          "<li>Booking(<u>BookingID</u>, ShowingID, CustomerID)</li>"
                          "<li>AssignedSeat(<u>BookingID, SeatNumber</u>)</li></ul>"
                          "<p>Customer needs a made-up ID: the mark scheme rejects names or phone numbers as identifiers.</p>"},
    {"t": "mistake", "html": "storing the seats in Booking. A booking can be for several seats, so seats are a repeating group: they need their own relation keyed on BookingID + SeatNumber."}],
   "checks": [
    {"type": "choice", "q": "Why is AssignedSeat keyed on BookingID + SeatNumber, not SeatNumber alone?", "options": ["The same seat number is booked for many different showings", "Seat numbers are text", "BookingID is a foreign key, so it must be in the key", "Composite keys are always better"], "answer": 0,
     "right": "Correct. Seat B7 is sold again for every showing, so SeatNumber alone repeats.", "wrong": "Would seat B7 appear only once across every booking ever made?"},
    {"type": "choice", "q": "Which of these is the best entity identifier for Customer?", "options": ["CustomerID", "TelephoneNumber", "FirstName + LastName", "LastName + TelephoneNumber"], "answer": 0,
     "right": "Correct. AQA rejected names and identifiers based on the phone number: numbers change and can be shared.", "wrong": "Could two customers, or one customer over time, break each of the others?"}]},
  {"tab": "Read a design", "heading": "Limits, assumptions and diagrams", "sub": "The short questions that most students drop.",
   "learn": [
    {"t": "read", "html": "<p>Three question types come up again and again:</p><ul>"
                          "<li><b>Limitation of a key:</b> say which real situation the key makes impossible. Merit(<u>StudentID, TeacherID, DateAwarded</u>, ...) can't store two merits from one teacher to one student on one day.</li>"
                          "<li><b>Assumption:</b> read each foreign key as 'each X has exactly one Y'. Product(..., SupplierID) assumes each product has one supplier.</li>"
                          "<li><b>E-R diagram:</b> draw only the relationships the relations store, with the crow's foot on the side that holds the foreign key.</li></ul>"},
    {"t": "tip", "html": "in a 1-mark 'describe the limitation' answer, give a concrete situation in the question's context. 'It might not be unique' scores nothing; 'a teacher couldn't give the same student two merits on the same day' scores."}],
   "checks": [
    {"type": "choice", "q": "AnimalLocation(<u>AnimalID, ZooName</u>, DateArrived, DateLeft). Which situation can't be stored?", "options": ["An animal leaving a zoo and later returning to the same zoo", "An animal living at two different zoos", "Two animals at the same zoo", "An animal that has never left a zoo"], "answer": 0,
     "right": "Correct. The second stay would have the same AnimalID + ZooName as the first.", "wrong": "Which situation would repeat the key values exactly?"},
    {"type": "choice", "q": "Student, Teacher and Merit, where Merit stores StudentID and TeacherID. Which E-R diagram is right?", "options": ["Student 1–many Merit and Teacher 1–many Merit", "Student many–many Teacher only", "Merit 1–many Student and Merit 1–many Teacher", "Student 1–1 Merit and Teacher 1–1 Merit"], "answer": 0,
     "right": "Correct. Merit holds the foreign keys, so Merit is on the many side of both.", "wrong": "Which relation holds the foreign keys? That one is on the many side."}]},
  {"tab": "Write it up", "heading": "Turning knowledge into marks", "sub": "Describe the problem, link the reason.",
   "learn": [
    {"t": "compare", "h": "Describe two problems with unnormalised data [2]", "cols": [["0 marks", "❌", ["Data redundancy.", "Data inconsistency."]], ["2 marks", "✅", ["The same data is stored many times, wasting storage space.", "If one copy is changed and another isn't, the two copies disagree."]]]},
    {"t": "read", "html": "<p>For 'normalise this relation' questions, write every final relation in full with keys underlined and foreign keys kept. Check each one against the slogan: "
                          "every non-key attribute depends on the key, the whole key and nothing but the key.</p>"},
    {"t": "tip", "html": "after you've split a relation, check every relation still joins to another through a shared key. A relation that links to nothing has lost data."}],
   "checks": [
    {"type": "order", "q": "Put the steps for normalising a flat table in order.", "steps": ["Remove repeating groups and choose a key (1NF)", "Find attributes that depend on part of a composite key", "Move them to a relation keyed on that part (2NF)", "Find non-key attributes that depend on another non-key attribute", "Move them to a relation keyed on that attribute (3NF)"],
     "done": "Correct. 1NF, then the whole key, then nothing but the key."},
    {"type": "choice", "q": "Which answer would score for 'explain why the database should be normalised'?", "options": ["Each fact is stored once, so a change only has to be made in one place and copies can't disagree", "Normalised databases are faster", "It removes anomalies", "Normalised data is more secure"], "answer": 0,
     "right": "Correct. It gives a reason and its consequence.", "wrong": "Which one says what happens, rather than giving a label?"}]}],
 "labs": [
  {"kind": "table", "title": "Normalise a trips list", "icon": "🚌",
   "intro": "<p>A school keeps its trip list in one table. Find the key and the dependencies, then write the 3NF design underneath.</p>",
   "table": {"cols": ["TripID", "Destination", "TripDate", "StudentID", "StudentName", "Form", "FormTutor"],
             "rows": [["T1", "Science Museum", "12/05", "S3", "Ali Khan", "12A", "Mr Hart"], ["T1", "Science Museum", "12/05", "S8", "Bea Roy", "12C", "Ms Lee"],
                      ["T2", "Bletchley Park", "19/06", "S3", "Ali Khan", "12A", "Mr Hart"], ["T2", "Bletchley Park", "19/06", "S5", "Cal Webb", "12A", "Mr Hart"],
                      ["T3", "Science Museum", "02/07", "S8", "Bea Roy", "12C", "Ms Lee"]]},
   "challenges": [
    {"text": "Show that Destination can't identify a trip.", "result": "notkey", "cols": ["Destination"]},
    {"text": "Find the composite key.", "result": "key", "cols": ["TripID", "StudentID"]},
    {"text": "Find a partial dependency on TripID.", "result": "dep", "from": ["TripID"], "to": "TripDate"},
    {"text": "Find a partial dependency on StudentID.", "result": "dep", "from": ["StudentID"], "to": "Form"},
    {"text": "Find the non-key dependency.", "result": "dep", "from": ["Form"], "to": "FormTutor"}],
   "explain": [{"q": "Write this data as relations in third normal form, underlining each key.", "m": 4,
                "scheme": "Trip(<u>TripID</u>, Destination, TripDate) (1). Student(<u>StudentID</u>, StudentName, Form) (1). Form(<u>Form</u>, FormTutor) (1). "
                          "TripPlace / Attendance(<u>TripID, StudentID</u>) (1). Accept other names; keys must be right."}]}],
 "sort": {"heading": "Sort the answers: does it score?", "sub": "Each is an answer to 'Describe a problem with a database that is not fully normalised [1]'.",
  "a": "✅ Scores", "b": "❌ Not enough", "hint": "A scoring answer says what goes wrong and why.",
  "cards": [["Two copies of a customer's address could hold different values", "A", "Describes the inconsistency."], ["Changing a price means updating every row it is copied into", "A", "Describes the update problem."],
            ["A new product can't be stored until someone orders it", "A", "Describes the insertion problem in context."], ["Data inconsistency", "B", "Names it without describing it."],
            ["Update anomalies", "B", "A label, not a description."], ["Not every attribute depends on the primary key", "B", "A property, with no problem stated."], ["It is harder to query", "B", "AQA: not enough."]]},
 "quiz": [
  ["A booking for several seats needs…", ["A separate relation for the seats", "A list of seats in Booking", "One Booking record per seat with the customer repeated", "A bigger SeatNumber field"], "Seats are a repeating group."],
  ["Booking stores ShowingID. Storing ScreenNumber in Booking too is…", ["Redundant", "Required", "A composite key", "A foreign key that's needed"], "Showing already holds it."],
  ["Product(<u>ProductID</u>, SupplierID) assumes…", ["Each product has one supplier", "Each supplier has one product", "Suppliers have no products", "Products have no suppliers"], "One value per product."],
  ["The many side of a relationship holds the…", ["Foreign key", "Only primary key", "Link entity", "Index"], "One value per record."],
  ["'Data redundancy' on its own for a 1-mark describe question gets…", ["No mark", "One mark", "Half a mark", "Full marks if spelt right"], "Describe it."],
  ["Which relation is in 3NF?", ["Form(<u>Form</u>, FormTutor)", "Pupil(<u>PupilID</u>, Form, FormTutor)", "Entry(<u>RunnerID, RaceID</u>, RaceDate)", "Order(<u>OrderID</u>, Items)"], "Only one fact type each."],
  ["A good identifier for a new Customer relation is…", ["CustomerID", "TelephoneNumber", "Email + Name", "Postcode"], "Made up, guaranteed unique."],
  ["When you split a relation, the moved attribute's key…", ["Stays behind as a foreign key", "Is deleted", "Becomes the new primary key of the old relation", "Is added to every relation"], "Keeps the link."],
  ["'Describe' in a mark scheme wants…", ["What happens, in context", "One word", "A diagram only", "A definition copied out"], "Labels are NE."],
  ["Merit(<u>StudentID, TeacherID, DateAwarded</u>) can't store…", ["Two merits from one teacher to one student on one day", "Two merits for one student", "Merits from two teachers", "A merit on a weekend"], "AQA June 2025."]],
 "exam": [
  {"m": 5, "q": "A hairdresser books appointments. Each appointment is for one customer with one stylist at a date and time, and can include several services (cut, colour, wash). "
               "Stylist(<u>StylistID</u>, Name) and Service(<u>ServiceID</u>, ServiceName, Price) already exist. List the other relations needed for a fully normalised design, underlining the entity identifiers.",
   "scheme": "Customer(<u>CustomerID</u>, Name, Phone) with a made-up ID (1). Appointment(<u>AppointmentID</u>, CustomerID, StylistID, Date, Time) (1). "
             "AppointmentService(<u>AppointmentID, ServiceID</u>) (1). Correct identifiers in one or two relations (1), in all three (2). "
             "Reject Price or ServiceName copied into AppointmentService; reject names or phone numbers as identifiers."},
  {"m": 1, "q": "A gym stores Booking(<u>MemberID, ClassID</u>, BookingDate). Describe the limitation of this entity identifier.",
   "scheme": "A member could not book the same class more than once (e.g. on different dates / weeks) (1)."},
  {"m": 2, "q": "Describe <b>two</b> problems that can occur with databases that are not fully normalised.",
   "scheme": "Any two described problems: wasted storage from storing data more than once (1); copies of the same data could hold different values (1); every copy must be updated when it changes (1); "
             "can't store data about one entity without a record for another (1); deleting one record may delete the only data about another entity (1). NE: names such as 'data inconsistency' or 'update anomaly' alone."}],
 "flips": [["Method", "Nouns → relations; ask one-to-many both ways; lists get their own relation; remove redundancy; underline keys."],
           ["Repeating group", "Something that can happen several times for one record. Give it its own relation."],
           ["Redundant attribute", "One you can already find through a key in the same relation."],
           ["Limitation of a key", "A concrete situation the key makes impossible to store."],
           ["Design assumption", "Read each foreign key as 'each X has exactly one Y'."],
           ["E-R diagram rule", "Draw only stored relationships; crow's foot on the side with the foreign key."],
           ["Describe a problem", "Say what goes wrong: 'two copies could disagree', not 'inconsistency'."],
           ["Customer identifier", "A made-up ID. Names and phone numbers are rejected."]],
 "think": {"q": "Look at your 3NF design for the trips list. In two or three sentences, explain one situation that the original single table couldn't handle but your design can.",
           "keys": ["trip", "student", "store", "delete", "tutor", "form", "once", "record"]}
}
