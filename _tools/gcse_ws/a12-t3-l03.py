# A Level worksheet: Normalisation and data modelling exam practice (AQA 7517 4.10.1 to 4.10.3). Year 12 Paper 2, Term 3 Lesson 3.
# Build with: python3 _tools/build_gcse_ws.py a12-t3-l03
# Exam practice built on AQA 7517/2 June 2023 5.1 (complete a normalised design: relatively few got 5/5; redundant
# ScreenNumber in Booking; bookings for several seats squeezed into one relation), June 2025 6.1 and 6.2, June 2024 8.1 and 8.5,
# June 2022 7.1 and 7.5 (denormalising for speed: redundancy and inconsistency). Interleaving: T2 L2-3 parity and check digits,
# T2 L11 encryption (keys of a different kind).
# EEF feedback: follow-up tasks on every 3+ mark answer; the worksheet ends with a self-check against the method.
COURSE = "alevel"
TITLE = "Data modelling: exam practice"
SPEC = "AQA 7517 4.10.1 to 4.10.3"
LESSON = "Year 12 · Paper 2 · Term 3 · Lesson 3"
MINUTES = 50
EEF = True

CONTEXT = (
    "AQA A Level Computer Science 7517 4.10.1 to 4.10.3: E-R modelling, relational databases and normalisation to 3NF. Exam method for design "
    "questions: each noun that needs data stored becomes a relation; ask one-to-many both ways; the foreign key goes on the many side; anything that "
    "can happen several times for one record (several seats in one booking) needs its own relation; remove any attribute that can already be found "
    "through a key in the same relation; give each relation a made-up identifier unless a composite key is natural. June 2023 5.1 answer: "
    "Customer(CustomerID, FirstName, LastName, TelephoneNumber), Booking(BookingID, ShowingID, CustomerID), AssignedSeat(BookingID, SeatNumber); "
    "names or phone numbers rejected as identifiers; ScreenNumber in Booking is redundant. Composite key limitation: the key values can't repeat, so "
    "describe a concrete situation that can't be stored. Assumption: each foreign key means each record has exactly one of that thing. E-R diagrams: "
    "draw only relationships the relations store. Problems with unnormalised data must be described, not named (June 2024 8.5). Denormalising (adding "
    "a redundant attribute) can make lookups quicker but adds redundancy, more updates and possible inconsistency (June 2022 7.5).")

WS = {
 "intro": "This lesson is exam practice. For every design question, use the method: nouns, one-to-many both ways, lists get their own relation, remove redundancy, keys. "
          "Show keys by writing <b>(key)</b> after them. Tick off the method as you go.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["A booking for several seats should store the seat numbers as a list in the Booking relation.", False, "Seats are a repeating group: AssignedSeat(BookingID, SeatNumber)."],
     ["If Booking stores ShowingID, storing ScreenNumber in Booking as well is redundant.", True, "Showing already says which screen each showing is in."],
     ["Every foreign key in a relation tells you an assumption the design makes.", True, "Each record has exactly one of that thing."],
     ["An E-R diagram should show every relationship that exists in real life, even if the database doesn't store it.", False, "Draw only the relationships the relations store."],
     ["A relation in 3NF can't have a composite key.", False, "Composite keys are allowed (June 2022 7.1)."]]},
   {"type": "mcq", "q": "AnimalLocation(AnimalID, ZooName (composite key), DateArrived, DateLeft). Which situation can't be stored?",
    "options": ["An animal returning to a zoo it lived at before", "An animal moving to a new zoo", "Two animals at one zoo", "An animal staying at one zoo all its life"], "answer": 0,
    "why": "The second stay at the same zoo would repeat the key AnimalID + ZooName. Adding DateArrived to the key would fix it."},
   {"type": "match", "q": "Match each exam answer to the topic it belongs to.",
    "pairs": [["Each product has only one supplier", "A design assumption"], ["A teacher can't give the same student two merits in one day", "A key's limitation"],
              ["ScreenNumber can be found from ShowingID", "A redundant attribute"], ["Copies of an address could disagree", "A problem with unnormalised data"]]}]},

  {"stage": "challenge", "title": "Short exam questions", "qs": [
   {"type": "written", "tag": "exam", "marks": 1,
    "q": "Booking(MemberID, ClassID (composite key), BookingDate) is used by a gym. Describe the limitation of this entity identifier.",
    "scheme": "A member could not book the same class more than once / on different dates (1)."},
   {"type": "written", "tag": "exam", "marks": 1,
    "q": "Student(StudentID (key), Name, TutorID). State an assumption made in the design of this relation.",
    "scheme": "Each student has only one tutor (1)."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "A zoo database could store each animal's current zoo in the Animal relation, as well as in AnimalLocation. State one advantage and one disadvantage of doing this.",
    "scheme": "Advantage: the current location can be found more quickly / by searching one relation, without querying AnimalLocation (1). "
              "Disadvantage: redundant data / extra storage / the two copies could disagree / more updates when an animal moves (1). AQA 7517/2 June 2022 7.5. Reject 'easier' without a reason."},
   {"type": "mcq", "q": "Merit stores StudentID and TeacherID. Which E-R diagram is right?",
    "options": ["Student one-to-many Merit, Teacher one-to-many Merit", "Student many-to-many Teacher", "Merit one-to-many Student, Merit one-to-many Teacher", "Student one-to-one Merit, Teacher one-to-one Merit"], "answer": 0,
    "why": "Merit holds both foreign keys, so Merit is on the many side of both. A Student–Teacher line isn't stored directly."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "Describe <b>two</b> problems that can occur with databases that are not fully normalised.",
    "scheme": "Any two described: storing data more than once wastes storage (1); copies of the same data could hold different values (1); every copy must be updated (1); "
              "data about one entity can't be stored without a record for another (1); deleting one record may delete data about another entity (1). NE: names alone."}]},

  {"stage": "apply", "title": "Full design questions", "qs": [
   {"type": "written", "tag": "exam", "marks": 5,
    "q": "A cinema already has Screen(ScreenNumber (key), Capacity), Seat(SeatNumber, ScreenNumber (composite key), SeatType), Film(FilmID (key), FilmName, Duration, Certificate) and "
         "Showing(ShowingID (key), ScreenNumber, FilmID, ShowTime, ShowDate). A customer, with a first name, last name and phone number, books one or more specific seats for a showing. "
         "List the three other relations needed for a fully normalised design and show the keys.",
    "scheme": "Customer(CustomerID (key), FirstName, LastName, TelephoneNumber) with no other attributes (1). Booking(BookingID (key), ShowingID, CustomerID); accept a NumberOfSeats count (1). "
              "AssignedSeat(BookingID, SeatNumber) (1). Correct identifiers in one or two relations (1), in all three (2): Customer CustomerID; Booking BookingID or ShowingID + CustomerID; AssignedSeat BookingID + SeatNumber or ShowingID + SeatNumber. "
              "Reject names or phone numbers as identifiers; reject ScreenNumber in Booking. AQA 7517/2 June 2023 5.1.",
    "followup": [("Detective task: one of your relations probably stores something that can already be found through a key. Check each attribute of Booking against Showing, name anything redundant, and rewrite Booking.", 2,
                  "ScreenNumber (or FilmID / ShowDate) is redundant because it can be found from ShowingID (1). Booking(BookingID (key), ShowingID, CustomerID) (1)."),
                 ("Your design may store a booking's seats in one place. Explain why a booking for three seats needs three records in its own relation, and write that relation with its key.", 2,
                  "An attribute holds one value, so several seats are a repeating group (1). AssignedSeat(BookingID, SeatNumber) with the composite key (1).")]},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered the cinema question above (5 marks) like this:",
    "original": "List the three other relations needed for a fully normalised design for the cinema bookings, showing the keys.", "origMarks": 5,
    "candidate": "Customer(Name (key), Phone)\nBooking(BookingID (key), ShowingID, CustomerName, ScreenNumber, Seats)",
    "shown": "Customer relation with correct attributes (1); Booking relation with correct attributes (1); AssignedSeat relation (1); correct identifiers: 1 mark for one or two relations, 2 marks for all three.",
    "exMark": 0,
    "scheme": "1 mark is given automatically for a mark within 1 of 0/5. Marks for the explanation: identifies that Name is not a valid identifier / Customer has no CustomerID (1). "
              "Identifies that Booking has redundant ScreenNumber and puts the seats in one attribute instead of a third relation (1).",
    "comment": "0 marks. Customer is keyed on Name, which the scheme rejects, and is missing first and last names. Booking includes the redundant ScreenNumber and stores Seats as a list, "
               "and there's no AssignedSeat relation, so no attribute or identifier marks can be given."},
   {"type": "written", "tag": "exam", "marks": 4,
    "q": "A sports club stores Match(MatchID (key), MatchDate, HomeTeamID, HomeTeamName, AwayTeamID, AwayTeamName, VenueID, VenueTown). Normalise this to 3NF and state the degree of each relationship in your design.",
    "scheme": "Match(MatchID (key), MatchDate, HomeTeamID, AwayTeamID, VenueID) (1). Team(TeamID (key), TeamName), used for both home and away (1). Venue(VenueID (key), VenueTown) (1). "
              "Relationships: Team to Match one-to-many (twice: home and away) and Venue to Match one-to-many (1).",
    "followup": [("You may have made separate HomeTeam and AwayTeam relations. Explain why one Team relation is better and how Match still records which team was at home.", 2,
                  "The same team plays home and away, so two relations would store team names twice / could disagree (1). Match keeps two foreign keys, HomeTeamID and AwayTeamID, both referencing Team (1).")]},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Check digits (Term 2)", "marks": 2,
    "q": "A ShowingID is typed in when a booking is made. Explain two ways the database can stop a booking being linked to a showing that doesn't exist.",
    "scheme": "Referential integrity / foreign key rule: the DBMS rejects a ShowingID that isn't in the Showing relation (1). A check digit in the ID catches most typing errors before the value is used (1). Accept a lookup / drop-down list of existing showings."},
   {"type": "choose", "marks": 3, "q": "Choose the design you would use for a school's library and justify your choice.",
    "options": [["Loan(LoanID (key), BookID, MemberID, DateOut, DateBack)", "a made-up LoanID"], ["Loan(BookID, MemberID (composite key), DateOut, DateBack)", "a composite key"], ["Loan(BookID, DateOut (composite key), MemberID, DateBack)", "a composite key including the date"]],
    "scheme": "A clear choice with a reason linked to what each key allows (1). Explains that a made-up LoanID lets the same member borrow the same book more than once, or that BookID + DateOut works because a book can't be lent twice on one day (1). "
              "Explains the weakness of a rejected option, e.g. BookID + MemberID would stop a member ever borrowing the same book twice (1)."}]},

  {"stage": "create", "title": "Check your own work", "qs": [
   {"type": "create", "marks": 4, "rows": 9,
    "q": "Look back at your answer to the cinema question. Mark it against the mark scheme points you now know, then write an improved version and explain each change you made.",
    "criteria": ["Says which mark points the first answer earned and which it missed", "The improved design has three relations with correct keys",
                 "Each change has a reason (redundancy, repeating group, identifier)", "Ends with one thing to check first in the next design question"],
    "placeholder": "My first answer earned ... because ...",
    "scheme": "Accurate self-assessment against the five mark points (1). Improved Customer, Booking and AssignedSeat with correct identifiers (1). Each change justified with the right reason (1). A specific self-check for next time, e.g. 'check every attribute can't be found through a key' (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Double bookings", "marks": 3,
    "q": "Complete this C# program. A cinema must not sell the same seat twice for one showing. The program reads n, then n rows of ShowingID,SeatNumber. It prints <b>Clash</b> and the first repeated row, or <b>No clash</b>.",
    "starter": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        int n = Convert.ToInt32(Console.ReadLine());\n        HashSet<string> taken = new HashSet<string>();\n        for (int i = 0; i < n; i++)\n        {\n            string row = Console.ReadLine();   // showing and seat, e.g. S1,A4\n            // if this row is already in taken, print \"Clash \" + row and stop\n            // otherwise add it\n        }\n        Console.WriteLine(\"No clash\");\n    }\n}\n",
    "tests": [["3\nS1,A4\nS1,A5\nS2,A4", "No clash"], ["3\nS1,A4\nS2,B1\nS1,A4", "Clash S1,A4"], ["2\nS9,C2\nS9,C2", "Clash S9,C2"]],
    "scheme": "Checks whether the row is already in the set, e.g. Contains or Add returning false (1). Prints Clash with the row and stops (1). Adds new rows and prints No clash when nothing repeats (1).",
    "followup": [("Explain how a composite key in the database would stop the same seat being sold twice for one showing, and name the two attributes in it.", 2,
                  "The key must be unique, so a second record with the same values is rejected (1). ShowingID and SeatNumber (1).")]}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can answer short data modelling questions on keys, assumptions and E-R diagrams in exam style',
 'Students can complete a fully normalised design for an exam scenario, showing the keys',
 'Students can explain design decisions and the problems that normalisation prevents']
CORE = {1: [1, 2, 3, 4, 5, 7], 2: [9, 11], 3: [6, 8]}
HELP = {
 9: ["Ask what isn't stored yet: who the customer is, which booking they made, and which seats are in it.", 'You need Customer, Booking and a relation that links a booking to each seat, because one booking can have many seats.', '<pre>Customer(CustomerID (key), FirstName, LastName, TelephoneNumber)\nBooking(BookingID (key), ___, ___)\nAssignedSeat(___, ___ (composite key))</pre>'],
 11: ['Team names and venue towns are repeated in every match. What do they really depend on?', 'HomeTeamName depends on HomeTeamID, AwayTeamName on AwayTeamID and VenueTown on VenueID. Home and away teams are both teams, so one Team relation is enough.', '<pre>Match(MatchID (key), MatchDate, HomeTeamID, AwayTeamID, VenueID)\nTeam(___ (key), ___)\nVenue(___ (key), ___)\nTeam to Match: one-to-___</pre>'],
 4: ["Imagine the same member booking the same class again.", "With MemberID + ClassID as the key, a member could only ever book that class once.", "This means a member could not ..."],
 5: ["TutorID is a single value in each student record.", "That only works if each student has one tutor.", "The design assumes that each student ..."],
 6: ["Advantage: what becomes quicker? Disadvantage: what might go wrong with two copies?", "Finding an animal's zoo needs no join, but the two copies could disagree after a move.", "One advantage is ... One disadvantage is ..."],
 8: ["Think about the same fact stored in many places.", "Wasted storage, copies that disagree after an update, or deleting one thing also deletes another.", "Problem 1: ... Problem 2: ..."],
 10: ["Check each relation and its key against the scheme.", "Name isn't a suitable key, Customer is missing attributes, and the third relation (seats) is missing.", "Customer: ... Booking: ... Missing: ... So the mark is ___ / 5"],
 12: ["One way is built into the database itself. One happens when the ID is typed in.", "Referential integrity: a foreign key must match an existing key. Validation: a check digit or a lookup check.", "First, ... Second, ..."],
 13: ["For each design, ask what it would stop you storing.", "A composite of BookID + MemberID stops the same member borrowing the same book twice. Adding the date fixes some of this.", "I would use design ___ because ... Design ___ would not work because ..."],
 14: ["Put your first answer next to the mark scheme and tick each point.", "Check: three relations, a sensible key for each, no repeated data, no repeating groups.", "My first answer earned ... because ... It missed ... My improved design: ... I changed ... because ..."],
 15: ['The set remembers every row you have already seen.', 'taken.Add(row) gives false when the row is already there.', 'if (!taken.Add(row)) { ___ }'],
}
