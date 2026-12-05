"""Full-lesson teacher-board decks for Year 12 Paper 2 Term 3 (AQA 7517), built to the lesson template
(_tools/lesson_template.md) from each lesson's prep, worksheet and the AQA 7517/2 papers, mark schemes and examiners' reports.
    python3 _tools/build_board_a12_t3.py [lesson id ...]      (no ids = every deck in this file)
writes _tools/board_decks/<id>.json and a migration per deck, then runs the teacher laptop's checker and template warnings.
EEF feedback guidance in the routes: each reteach says why the wrong idea feels right and exactly where it breaks (task
and subject feedback, never about the student), and every route ends with a check question so students act on it."""
import sys
from board_lib import tf, finish
DECKS = {}
def deck(f): DECKS[f.__name__.replace("_", "-")] = f; return f

def hinge(title, mode, prompt, routes, script, **kw):
    d = {"section": "hinge", "title": title, "mode": mode, "prompt": prompt, "script": script, "routes": routes}; d.update(kw); return d
def r_ok(label, script): return {"trigger": {"type": "correct", "min": 80}, "label": label, "script": script}
def r_mis(mis, label, script, check, minimum=25): return {"trigger": {"type": "wrong", "misconception": mis, "min": minimum}, "label": label, "script": script, "check": check}
def r_split(label, script, check): return {"trigger": {"type": "split", "max": 40}, "label": label, "script": script, "check": check}
def shapes(prompt, options, title="Check question", mis=None):
    q = {"title": title, "mode": "shapes", "prompt": prompt, "options": options, "correct": 0}
    if mis: q["misconceptions"] = mis
    return q
def typed(prompt, accept, wrong=None, title="Check question"):
    q = {"title": title, "mode": "type", "prompt": prompt, "accept": accept}
    if wrong: q["wrong"] = [{"answers": a, "misconception": m} for a, m in wrong]
    return q
def explain(title, prompt, model, script, media=None):
    d = {"section": "deeper", "title": title, "mode": "type", "long": True, "prompt": prompt, "steps": ["Model answer: " + model], "script": script}
    if media: d["media"] = media
    return d

# =====================================================================================================================
@deck
def a12_t3_l01():
    S = []
    S.append({"section": "hinge", "title": "Entities, relationships and keys", "mode": "display",
      "media": {"type": "text", "value": "One relation per entity.\nOne key per relation.\nForeign keys on the many side.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    M1 = ["Puts the foreign key on the 'one' side", "Treats every relationship as many-to-many", "Thinks a foreign key must be part of the primary key"]
    S.append(hinge("Hinge 1: where the foreign key goes", "shapes",
      "Each order is placed by one customer and a customer can place many orders. Where does the foreign key go.",
      [r_ok("Skip ahead to Hinge 2", "Nearly everyone put CustomerID in Order. The many side holds the foreign key."),
       r_mis(M1[0], "Reteach: one value per attribute", "Customer feels like the important relation, so it seems the natural home for the link. But a customer has many orders, and one attribute can hold only one OrderID. Order can hold its one customer. The foreign key goes on the many side.",
             shapes("Each merit is given by one teacher; a teacher gives many merits. Where does the foreign key go.", ["TeacherID in Merit", "MeritID in Teacher", "A link entity with both IDs", "TeacherID in Merit's primary key"])),
       r_mis(M1[1], "Reteach: link entities are for many-to-many only", "Link entities came up in the prep, so they're fresh in your mind. They're only needed when both sides are many. Ask it both ways: one order has one customer. So this is one-to-many and needs no extra relation.",
             tf("A one-to-many relationship needs a link entity.", 1)),
       r_mis(M1[2], "Reteach: foreign key and primary key are separate jobs", "Both are called keys, so it's easy to merge them. The primary key picks out the record; OrderID does that alone. CustomerID is just an attribute that links to Customer. Its values repeat, which a key's can't.",
             tf("A foreign key's values can repeat within a relation.", 0)),
       r_split("Full reteach: a fresh example", "New example: Driver and Car hire. One driver makes many hires; each hire is by one driver. Write Hire(HireID, Date, DriverID). DriverID sits in Hire because each hire has exactly one driver to point at.",
             typed("Each match is played at one stadium; a stadium hosts many matches. Type the relation that holds the foreign key: Match or Stadium.", ["Match", "the match relation", "match table"],
                   [(["Stadium", "the stadium relation"], "Puts the foreign key on the 'one' side")]))],
      "Foreign key placement. Say why each wrong option fails: one attribute, one value.",
      options=["CustomerID goes in the Order relation", "OrderID goes in the Customer relation", "A link entity holds both of the IDs", "CustomerID goes in Order's primary key"],
      correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: storing many-to-many", "type",
      "Students join many clubs and each club has many students. Type the name for the extra relation needed to store this.",
      [r_ok("Skip ahead to Hinge 3", "Link entity. It turns one many-to-many into two one-to-many relationships."),
       r_mis("Thinks an attribute can hold a list", "Reteach: atomic values", "A list in one field feels efficient, like a spreadsheet cell. But a relational attribute holds one atomic value, and a list can't be searched or linked. Membership(StudentID, ClubID) stores one row per student per club.",
             tf("Student(StudentID, Name, ClubIDs) with ClubIDs = '3, 7, 9' is a correct relational design.", 1), 20),
       r_mis("Names a key instead of the extra relation", "Reteach: the relation, then its key", "Composite and foreign keys are both part of the answer, so they come to mind first. The question asks what you add: a whole new relation, the link entity. Its key happens to be composite, and both parts are foreign keys.",
             typed("Type the key of Membership(StudentID, ClubID).", ["StudentID and ClubID", "StudentID + ClubID", "StudentID, ClubID", "composite key", "a composite key", "both", "StudentID ClubID"]), 20),
       r_split("Full reteach: the register", "Fresh example: actors and films. An actor is in many films and a film has many actors. Neither relation can hold a list, so add Casting(ActorID, FilmID). Each row says one actor was in one film. Actor to Casting is one-to-many, Film to Casting is one-to-many.",
             shapes("Doctors see many patients and patients see many doctors. What is added.", ["A link entity, Appointment(DoctorID, PatientID)", "A list of PatientIDs inside the Doctor relation", "A PatientID foreign key in the Doctor relation", "A composite key added to the Patient relation"]))],
      "Typed, so it's recall. Accept link entity, link table, junction table or associative entity.",
      accept=["link entity", "link table", "linking table", "link relation", "junction table", "associative entity", "joining table", "join table", "linking entity", "a link entity", "link"],
      wrong=[{"answers": ["foreign key", "a foreign key", "foreign keys"], "misconception": "Names a key instead of the extra relation"},
             {"answers": ["composite key", "a composite key", "composite"], "misconception": "Names a key instead of the extra relation"},
             {"answers": ["list", "array", "a list", "an array"], "misconception": "Thinks an attribute can hold a list"}]))
    M3 = ["Thinks no attribute in a composite key may repeat", "Misreads the key as limiting a teacher's dates", "Thinks every attribute must be unique on its own"]
    S.append(hinge("Hinge 3: what a composite key rules out", "shapes",
      "Merit(StudentID, TeacherID, DateAwarded, Reason) is keyed on StudentID + TeacherID + DateAwarded. What can this design never store.",
      [r_ok("Skip ahead to Hinge 4", "You found the limitation AQA asked for in June 2025, which under half of students got."),
       r_mis(M3[0], "Reteach: the combination is unique", "Each attribute in the key looks like it has to be unique, because that's what keys do. Only the combination has to be unique. StudentID can repeat, as long as the teacher or the date is different. The clash only comes when all three match.",
             tf("In a composite key, each attribute must be unique on its own.", 1)),
       r_mis(M3[1], "Reteach: test with a row", "It's easy to read 'TeacherID + DateAwarded' as a rule about teachers. Test it with two rows: T4 gives S12 a merit on Monday and S15 a merit on Monday. The keys are different, so both are stored. The only clash is the same student, same teacher, same day.",
             shapes("Which pair of merits clashes on this key.", ["S12 from T4 on 05/03, then S12 from T4 on 05/03", "S12 from T4 on 05/03, then S15 from T4 on 05/03", "S12 from T4 on 05/03, then S12 from T7 on 05/03", "S12 from T4 on 05/03, then S12 from T4 on 06/03"])),
       r_mis(M3[2], "Reteach: key versus attribute", "Keys feel like 'unique things', so every part seems to need to be unique. A student has lots of merits, so StudentID repeats in Merit, and that's fine. The key works on the three values together.",
             tf("A student can have many merits stored in this design.", 0)),
       r_split("Full reteach: the gym booking", "Fresh example: Booking(MemberID, ClassID) keyed on both. Member 5 books yoga. Next week member 5 books yoga again: same MemberID, same ClassID, so the second booking is rejected. That's the limitation: a member can't book the same class twice.",
             typed("Booking(MemberID, ClassID) is keyed on MemberID + ClassID. Type what a member can never do (a few words).", ["book the same class twice", "book the same class again", "book a class twice", "book the same class more than once", "rebook the same class", "book the same class on different dates"]))],
      "AQA June 2025 6.1. The answer must be a concrete situation in context.",
      options=["A second merit from the same teacher to the same student on one day", "Merits for one student from two different teachers on the same day", "Merits from one teacher to several different students on one day", "More than one merit for a student who already has a merit"],
      correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: choosing an identifier", "type",
      "Customer(?, FirstName, LastName, TelephoneNumber, Email). Type the best entity identifier to add.",
      [r_ok("Skip ahead to Hinge 5", "A made-up ID. AQA rejects names and identifiers based on the phone number."),
       r_mis("Thinks names are unique", "Reteach: names repeat", "Names identify people in everyday life, so they feel like a key. But two customers can share a name, and the key has to be unique for every record that could ever be stored. One shared name breaks it.",
             tf("FirstName + LastName will always be unique if the shop is small.", 1), 20),
       r_mis("Thinks contact details are permanent and never shared", "Reteach: details change", "A phone number or email feels personal and unique. People change numbers, share family emails, and numbers get reused. A key should never need to change, so use a made-up CustomerID.",
             tf("A customer's telephone number is a suitable primary key because it never changes.", 1), 20),
       r_split("Full reteach: what makes a good key", "A good key is unique for every possible record, never changes and is always known. Test each candidate: name fails unique, phone fails never changes, email fails both. A made-up CustomerID passes all three.",
             typed("Type the best identifier to add to Pet(Name, Species, OwnerID).", ["PetID", "pet id", "pet_id", "petid"],
                   [(["Name", "pet name", "name + species", "name and species"], "Thinks names are unique")]))],
      "Typed recall. Accept CustomerID or another made-up ID.",
      accept=["CustomerID", "customer id", "customer_id", "custid", "cust id", "customer number", "customernumber", "customerno", "customer no"],
      wrong=[{"answers": ["name", "firstname + lastname", "firstname and lastname", "first name and last name", "lastname", "full name", "firstname lastname"], "misconception": "Thinks names are unique"},
             {"answers": ["telephonenumber", "telephone number", "phone", "phone number", "email", "email address"], "misconception": "Thinks contact details are permanent and never shared"}]))
    M5 = ["Thinks a foreign key is redundant data", "Thinks a made-up ID adds nothing", "Thinks every link needs both foreign keys in one place"]
    S.append(hinge("Hinge 5: redundancy", "shapes",
      "Booking(BookingID, ShowingID, CustomerID, ScreenNumber). Showing(ShowingID, ScreenNumber, FilmID, ShowDate) already exists. Which attribute of Booking is redundant.",
      [r_ok("Skip ahead to Going Deeper", "ScreenNumber. It was the commonest mistake in AQA's June 2023 design question."),
       r_mis(M5[0], "Reteach: foreign keys are the links", "ShowingID also appears in Showing, so it looks like a copy. But it's the link: without it a booking doesn't know its showing. Redundant means you could already find the value through a key in this relation. ScreenNumber you can; ShowingID you can't.",
             tf("ShowingID in Booking is redundant because Showing already contains it.", 1)),
       r_mis(M5[1], "Reteach: the key is never redundant", "BookingID looks like an extra made-up number. It's the key: the one thing that picks out each booking. Removing it leaves Booking with no key, unless a composite key such as ShowingID + CustomerID is used.",
             tf("Every relation needs an entity identifier.", 0)),
       r_mis(M5[2], "Reteach: one link, one place", "It feels safe to store a link at both ends. One-to-many needs one foreign key, on the many side. CustomerID is that link for customers; removing it loses which customer made each booking.",
             tf("Removing CustomerID from Booking loses which customer made each booking.", 0)),
       r_split("Full reteach: the redundancy test", "For each attribute ask: can I already find this through a key in this relation. Booking has ShowingID. Showing gives the screen, the film and the date. So ScreenNumber, FilmID or ShowDate in Booking would all be redundant.",
             shapes("Order(OrderID, CustomerID, CustomerTown, OrderDate). Customer(CustomerID, Name, Town) exists. Which is redundant.", ["CustomerTown", "CustomerID", "OrderID", "OrderDate"]))],
      "AQA June 2023 5.1 examiners' report: ScreenNumber in Booking was the commonest error.",
      options=["ScreenNumber", "ShowingID", "BookingID", "CustomerID"], correct=0, misconceptions=[None] + M5))

    # ---- Going Deeper ----
    S.append({"section": "deeper", "title": "What if an animal comes back", "mode": "display",
      "media": {"type": "code", "value": "AnimalLocation(AnimalID, ZooName, DateArrived, DateLeft)\nkey: AnimalID + ZooName\n\nA17  Chester    2021-03-01  2023-06-30\nA17  Whipsnade  2023-07-01  2025-01-31\nA17  Chester    2025-02-01  (still there)"},
      "prompt": "Animal A17 returns to Chester. Try to store the third row.",
      "steps": ["Row 3 has the same AnimalID + ZooName as row 1: the database rejects it.", "The design assumed an animal never returns to a zoo it has left."],
      "script": "Going beyond the prep: a changed condition. The key worked until real life did something new. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the key breaks", "Explain why AnimalID + ZooName can't be the key once animals can return to a zoo.",
      "the key must be unique for every record that could be stored. A second stay at the same zoo gives a record with the same AnimalID and ZooName, so it can't be stored without losing the first stay.",
      "Everyone types first. Show a strong and a weak answer without names. Listen for 'every record that could be stored'."))
    S.append(explain("Explain why: two ways to fix it", "Give two different ways to change the key so returns can be stored, and say what each one assumes.",
      "add DateArrived to the key (AnimalID + ZooName + DateArrived), which assumes an animal never arrives at the same zoo twice on one day; or add a made-up StayID, which assumes nothing but needs the designer to stop duplicate stays some other way.",
      "Everyone types. Push for the assumption each fix makes. Every key is a rule about the real world."))
    S.append(explain("Explain why: link entities differ", "Membership(StudentID, ClubID) has the same kind of key. Explain when it is fine and when it would break.",
      "it's fine if a student joins each club once and membership has no history. If the school wants to record a student leaving and rejoining, the second membership repeats the key, so a date (or MembershipID) must be added.",
      "Everyone types, then cold call. Link back to Hinge 3: a composite key rules out exact repeats."))

    # ---- Modelled exam answer ----
    EXQ = "A vet's practice stores owners, pets and appointments. Each pet has one owner; an owner can have several pets. Each appointment is for one pet with one vet. Write entity descriptions for Owner, Pet and Appointment, showing identifiers and foreign keys. [4 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Three entities named for me: Owner, Pet, Appointment.", "Owner to Pet: one-to-many, so OwnerID goes in Pet.", "Appointment: one pet, one vet, so PetID and VetID go in Appointment.",
                "Rule out: names as identifiers.", "Rule out: a list of pets inside Owner."],
      "script": "Think aloud. Underline the relationship sentences: each pet has one owner, each appointment is for one pet. Those sentences place the foreign keys."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["1. A made-up ID for each entity.", "2. One or two sensible attributes each.", "3. Foreign keys on the many side: OwnerID in Pet, PetID in Appointment.", "4. VetID in Appointment too, because one appointment has one vet."],
      "script": "Plan the keys before the attributes. Each foreign key comes from reading a relationship sentence."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Owner(OwnerID (key), Name, Phone) [1]", "Pet(PetID (key), Name, Species, OwnerID) [1]", "Appointment(AppointmentID (key), PetID, VetID, Date, Time) [1]",
                "Every identifier is a made-up ID and every foreign key is on the many side. [1]"],
      "script": "One relation per line. On paper you underline the key. Point at each foreign key and say which sentence in the question put it there."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "A dance school stores pupils, classes and enrolments. A pupil can take several classes and a class has many pupils. Each class is run by one teacher. Write entity descriptions for Pupil, Class and the relation that stores enrolments. [4 marks]"},
      "prompt": "Your turn. Same method: relationship sentences first, then keys, then attributes.",
      "steps": ["Model answer: Pupil(PupilID (key), Name, ...) [1]; Class(ClassID (key), Style, Day, TeacherID) [1]; Enrolment(PupilID, ClassID (composite key)) [1]; the many-to-many is resolved by Enrolment and TeacherID is a foreign key in Class [1]."],
      "script": "Five minutes, on their own. Show two answers without names: one with a link entity, one with a list of classes. Then reveal the model."})

    # ---- Compare and contrast ----
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "The ProductID must be unique for every product."},
                "right": {"title": "Answer B", "value": "Each product is only supplied by one supplier."}},
      "prompt": "Question: Product(ProductID, ProductName, SupplierID). State an assumption made in the design. [1 mark] Vote: which answer scores. Then explain the key difference.",
      "options": ["Answer B scores the mark", "Answer A scores the mark", "Both answers score the mark", "Neither answer scores the mark"], "correct": 0,
      "misconceptions": [None, "Thinks a property of keys is a design assumption", "Thinks any true statement about the relation scores", "Thinks the assumption must mention the key"],
      "steps": ["Model answer: B reads the foreign key as a rule about the real world: one SupplierID per product means one supplier per product. A states what every primary key does, which is true of every design, so it isn't an assumption this design makes."],
      "script": "Vote first, then pairs for one minute, then cold call. AQA June 2024 8.1: most students got this, so push for why A fails."})

    # ---- Bridge task ----
    S.append({"section": "bridge", "title": "Bridge task: driving school", "mode": "display",
      "media": {"type": "text", "value": "A driving school: each lesson has one instructor, one learner and one car, at a date and time.\nInstructors can drive several cars and each car is used by several instructors.\nWrite the entity descriptions with keys and foreign keys."},
      "steps": ["Entities: Instructor, Learner, Car, Lesson.", "Instructor(InstructorID (key), Name), Learner(LearnerID (key), Name), Car(CarReg (key), Model).",
                "Lesson(LessonID (key), InstructorID, LearnerID, CarReg, Date, Time): three foreign keys, one per 'one'.",
                "Instructors and cars are many-to-many, so add InstructorCar(InstructorID, CarReg (composite key)).",
                "Check: every many-to-many resolved, every foreign key on the many side, no names as keys."],
      "script": "Same type as the worksheet's hardest question. Do step 1 together, take step 2 from the class, then they finish steps 3 to 5 alone before you reveal."})

    # ---- Exit check ----
    S.append({"section": "exit", "title": "Exit 1: foreign key", "mode": "type",
      "prompt": "Each film has many showings and each showing is of one film. Type the relation that holds the foreign key: Film or Showing.",
      "accept": ["Showing", "showing relation", "the showing relation", "showing table"],
      "wrong": [{"answers": ["Film", "film relation", "the film relation"], "misconception": "Puts the foreign key on the 'one' side"}],
      "script": "On your own, no discussion. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: a key's limitation", "mode": "shapes",
      "prompt": "Loan(BookID, MemberID, DateOut) is keyed on BookID + MemberID. What can this design never store.",
      "options": ["A member borrowing the same book a second time", "Two different members borrowing the same book", "One member borrowing two different books", "A book being lent out on a weekend"], "correct": 0,
      "misconceptions": [None, "Thinks no attribute in a composite key may repeat", "Thinks every attribute must be unique on its own", "Reads a limitation into an attribute outside the key"],
      "script": "On your own. If more than a fifth get this wrong, start next lesson with Hinge 3's reteach."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: E-R modelling, relationships and keys.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Spend the time on the music school design and the code task. End the board when the lesson finishes."})

    INFO = {
     "Entities, relationships and keys": "Spec 4.10.1 and 4.10.2: produce a data model and E-R diagram from a scenario; entity descriptions Entity(Attribute1, ...) with the identifier underlined; define attribute, primary key, composite primary key, foreign key. Exam designs are usually completed from relations given on the paper.",
     "Hinge 1: where the foreign key goes": "One-to-many: the foreign key goes in the relation on the many side, because an attribute holds one value. Order(OrderID, OrderDate, CustomerID). A link entity is only needed for many-to-many. A foreign key needn't be part of the primary key; its values repeat.",
     "Hinge 2: storing many-to-many": "A relational database can't store many-to-many directly. Add a link (associative) entity with one row per pairing: Membership(StudentID, ClubID). Its key is usually composite and each part is a foreign key. Student 1–M Membership M–1 Club.",
     "Hinge 3: what a composite key rules out": "Only the combination of key values must be unique. StudentID + TeacherID + DateAwarded rejects a second merit from the same teacher to the same student on the same day. AQA June 2025 6.1 (1 mark): under half of students gave this. Adding MeritID removed the problem.",
     "Hinge 4: choosing an identifier": "A key must be unique for every record that could be stored, should never change and must always be known. AQA June 2023 5.1 rejected FirstName + LastName and identifiers based on TelephoneNumber for Customer. Use CustomerID.",
     "Hinge 5: redundancy": "Redundant: an attribute that can already be found through a key in the same relation. Booking has ShowingID; Showing gives ScreenNumber. June 2023 5.1 examiners' report named ScreenNumber in Booking as the commonest mistake. Foreign keys aren't redundant: they are the links.",
     "What if an animal comes back": "Based on AQA June 2022 Q7 (zoo database). A composite key on AnimalID + ZooName assumes an animal never returns to a zoo. Real data breaks keys that 'work' on today's rows, which is why keys are chosen from the rules of the real world, not from sample data.",
     "Explain why: the key breaks": "Mark points to listen for: uniqueness applies to every possible record; the second stay repeats both key values; so it can't be inserted (or would overwrite the first). Credit 'the key would no longer be unique' only with the situation.",
     "Explain why: two ways to fix it": "Fix 1: AnimalID + ZooName + DateArrived (assumes no two arrivals of one animal at one zoo on one day: reasonable). Fix 2: a surrogate StayID (always unique, but nothing then stops two identical stays being entered by mistake). Either is acceptable in an exam with a reason.",
     "Explain why: link entities differ": "Membership(StudentID, ClubID) is fine if each pairing happens once. Any link entity that needs history (rejoining, repeat loans, repeat bookings) needs a date or its own ID in the key. Same idea as June 2025 6.1.",
     "Exam question: what I notice": "Relationship sentences in the question ('each pet has one owner') decide where foreign keys go. Typical 4-mark scheme: one mark per relation with correct attributes, one for identifiers. Names as identifiers and lists of values lose marks.",
     "Exam question: my plan": "Plan order: keys, then foreign keys from the relationship sentences, then a couple of attributes. Exam relations don't need every possible attribute, only sensible ones and the links.",
     "Exam question: the finished answer": "On paper the identifier is underlined; on the board '(key)' stands in for underlining. Accept other sensible attribute names. Appointment could also be keyed on VetID + Date + Time.",
     "Your turn": "Mark points: Pupil with PupilID (1); Class with ClassID and TeacherID (1); Enrolment(PupilID, ClassID) with composite key (1); explains the link entity resolves the many-to-many / TeacherID is a foreign key (1). Common error: ClassIDs listed inside Pupil.",
     "Two answers side by side": "AQA June 2024 8.1 mark scheme: each product is supplied by only one supplier. A is a statement true of every key, so it isn't an assumption about this business. Most students got this question right.",
     "Bridge task: driving school": "Worked design: Instructor, Learner, Car(CarReg), Lesson(LessonID, InstructorID, LearnerID, CarReg, Date, Time), InstructorCar(InstructorID, CarReg). Mirrors the worksheet's music school question (4 marks), which adds a teacher-instrument link entity.",
     "Exit 1: foreign key": "Showing holds FilmID. A wrong answer here after Hinge 1 means the 'one value per attribute' reason hasn't landed: their names are in the summary email.",
     "Exit 2: a key's limitation": "BookID + MemberID can't repeat, so a member can never borrow the same book twice. Different members, or different books, are fine. Ties to Hinge 3 and Going Deeper.",
     "Worksheet time": "The worksheet: Check (keys, degrees), Challenge (limitation, assumption, redundancy), Apply (music school design, be the examiner, spot the mistakes, check digits link, C# key checker), Create (trip system). Follow-up tasks are set automatically on any 3+ mark answer that drops marks."}
    MIN = {"Entities, relationships and keys": 1, "Hinge 1: where the foreign key goes": 3, "Hinge 2: storing many-to-many": 3, "Hinge 3: what a composite key rules out": 3,
           "Hinge 4: choosing an identifier": 3, "Hinge 5: redundancy": 3, "What if an animal comes back": 3, "Explain why: the key breaks": 3, "Explain why: two ways to fix it": 3,
           "Explain why: link entities differ": 3, "Exam question: what I notice": 2, "Exam question: my plan": 2, "Exam question: the finished answer": 2, "Your turn": 5,
           "Two answers side by side": 4, "Bridge task: driving school": 6, "Exit 1: foreign key": 2, "Exit 2: a key's limitation": 2, "Worksheet time": 7}
    finish("a12-t3-l01", "E-R modelling, relationships and keys (Y12 P2 T3 L1)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l01) and do Entities and keys, then Relationships, while the class answers the hinge questions. Then join back in.",
           "20261205130100_board_deck_a12_t3_l01.sql", seed=31)

# =====================================================================================================================
@deck
def a12_t3_l02():
    S = []
    S.append({"section": "hinge", "title": "Normalisation", "mode": "display",
      "media": {"type": "text", "value": "The key (1NF)\nthe whole key (2NF)\nand nothing but the key (3NF).\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. Five questions on the prep first. Answer on your own, then tap how sure you are."})
    M1 = ["Thinks ProductID determines everything about an order line", "Thinks OrderID determines everything about an order line", "Thinks a single attribute must always be the key"]
    S.append(hinge("Hinge 1: the key of a flat table", "shapes",
      "Order lines: OrderID, OrderDate, ProductID, ProductName, Price, Qty. An order can include many products and a product is on many orders. Which is the primary key.",
      [r_ok("Skip ahead to Hinge 2", "OrderID + ProductID. Qty needs both to be pinned down."),
       r_mis(M1[0], "Reteach: test the key with a repeat", "ProductID looks like the main thing on a line. But pens appear on lots of orders, so ProductID repeats. Only the pair OrderID + ProductID picks out one line.",
             tf("ProductID alone is unique in a table of order lines.", 1)),
       r_mis(M1[1], "Reteach: one order, many lines", "OrderID feels like the record you're storing. But one order has a row per product, so OrderID repeats across those rows. Add ProductID to make each row unique.",
             tf("An order for three products takes three rows with the same OrderID.", 0)),
       r_mis(M1[2], "Reteach: composite keys are allowed", "Most keys you've met are one attribute, so a pair feels wrong. AQA June 2022: a single-attribute key is not a normalisation rule. Here no single attribute is unique, so the key has to be a pair.",
             tf("A normalised relation can have a composite primary key.", 0)),
       r_split("Full reteach: find what Qty depends on", "Qty is the clue. How many pens on order 7 needs both the order and the product. Whatever Qty depends on is the key: OrderID + ProductID.",
             typed("Exam(StudentID, PaperID, Mark). Type the primary key.", ["StudentID + PaperID", "StudentID and PaperID", "StudentID, PaperID", "PaperID + StudentID", "StudentID PaperID", "PaperID and StudentID"],
                   [(["StudentID", "PaperID"], "Thinks a single attribute must always be the key")]))],
      "No single attribute is unique: the key is composite.",
      options=["OrderID + ProductID", "ProductID on its own", "OrderID on its own", "Price + Qty"], correct=0, misconceptions=[None] + M1[:2] + ["Thinks a single attribute must always be the key"]))
    # (Price + Qty option uses the 'single attribute' slot's text deliberately replaced below)
    S[-1]["misconceptions"][3] = "Picks attributes that change rather than identify"
    S[-1]["routes"][3]["trigger"]["misconception"] = "Picks attributes that change rather than identify"
    S[-1]["routes"][3]["label"] = "Reteach: keys identify, they don't describe"
    S[-1]["routes"][3]["script"] = "Price and Qty are the numbers you care about, so they feel important. A key has to identify a row, and two lines can easily have the same price and quantity. Identify first: which order, which product."
    S[-1]["routes"][3]["check"] = tf("Two order lines could have the same Price and Qty.", 0)
    S.append(hinge("Hinge 2: name the dependency", "type",
      "Result(StudentID, TestID, Score, StudentName) is keyed on StudentID + TestID. Type the name for the kind of dependency StudentName has.",
      [r_ok("Skip ahead to Hinge 3", "Partial: StudentName depends on part of the key."),
       r_mis("Mixes up partial and transitive dependencies", "Reteach: part of the key, or not the key at all", "Both are 'depends on the wrong thing', so they blur. Partial means part of a composite key, here StudentID. Transitive means another non-key attribute. StudentID is in the key, so this is partial.",
             tf("A transitive dependency is on another non-key attribute.", 0), 20),
       r_mis("Thinks every attribute depends fully on the key", "Reteach: ask if it changes with the other part", "Everything in the relation seems to belong to the key. Test it: does StudentName change from test to test. No. So it doesn't need TestID: it depends on part of the key.",
             tf("StudentName is the same for every test a student sits.", 0), 20),
       r_split("Full reteach: the whole key", "The 2NF test: for each non-key attribute, cover up one part of the key. If you can still work it out, it's partial. Cover TestID: StudentName is still known. Cover StudentID: Score isn't. So StudentName is partial and Score isn't.",
             typed("Entry(RunnerID, RaceID, Time, RaceDate), key RunnerID + RaceID. Type the partially dependent attribute.", ["RaceDate", "race date"],
                   [(["Time"], "Thinks every attribute depends fully on the key")]))],
      "Typed recall of the term. Accept partial, partial dependency.",
      accept=["partial", "partial dependency", "a partial dependency", "partially dependent", "partial dependence"],
      wrong=[{"answers": ["transitive", "transitive dependency", "non-key", "non-key dependency", "non key dependency"], "misconception": "Mixes up partial and transitive dependencies"},
             {"answers": ["full", "fully dependent", "functional", "functional dependency", "full dependency"], "misconception": "Thinks every attribute depends fully on the key"}]))
    M3 = ["Thinks a single-attribute key can have a partial dependency", "Misses dependencies between non-key attributes", "Thinks a foreign key breaks 1NF"]
    S.append(hinge("Hinge 3: which normal form", "shapes",
      "Employee(EmpID, Name, DeptID, DeptName), keyed on EmpID. Which is the highest normal form it reaches.",
      [r_ok("Skip ahead to Hinge 4", "2NF. One-attribute key, so no partial dependencies; DeptName depends on DeptID, so it isn't 3NF."),
       r_mis(M3[0], "Reteach: no parts, no partial", "DeptName depends on the wrong thing, and 2NF was the last rule you learned about wrong dependencies. Partial needs part of a composite key. EmpID has no parts, so it is in 2NF. The problem is a 3NF one.",
             tf("A relation with a single-attribute key in 1NF is always in 2NF.", 0)),
       r_mis(M3[1], "Reteach: look between non-key attributes", "Every attribute depends on EmpID, so it looks finished. But DeptName also depends on DeptID, which isn't the key. Change a department's name and every employee row in it must change.",
             tf("DeptName depends on DeptID.", 0)),
       r_mis(M3[2], "Reteach: foreign keys are atomic", "DeptID points elsewhere, so it can feel like it isn't a proper value. It's one atomic value per row, so 1NF is fine. Foreign keys are how normalised relations link.",
             tf("A foreign key holding one value per row breaks 1NF.", 1)),
       r_split("Full reteach: three questions in order", "Ask in order. Any lists: no, so 1NF. Composite key with a part dependency: the key is one attribute, so 2NF. Any non-key attribute depending on another: DeptName on DeptID, so it fails 3NF.",
             shapes("Car(Reg, ModelID, ModelName), keyed on Reg. Highest normal form reached.", ["2NF", "3NF", "1NF", "Below 1NF"], mis=None))],
      "Ask the three questions in order: lists, part of the key, non-key to non-key.",
      options=["2NF", "1NF", "3NF", "Below 1NF"], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: describe the problem", "shapes",
      "Which answer earns the mark for 'Describe one problem that can occur when a database stores the same data in several places'.",
      [r_ok("Skip ahead to Hinge 5", "Only the answer that says what goes wrong scores. AQA June 2024 marked the labels NE."),
       r_mis("Thinks naming the problem is enough", "Reteach: describe, don't name", "'Data inconsistency' is the right idea, so it feels like it should score. A describe question wants what happens: two copies of the same data end up holding different values. Turn every label into a sentence about what goes wrong.",
             typed("Turn 'update anomaly' into a description in a few words.", ["every copy must be updated", "all copies must be changed", "each copy has to be updated", "every row must be changed", "change every copy", "all copies need updating"])),
       r_mis("States a property instead of a problem", "Reteach: property versus consequence", "'Not every attribute depends on the key' is true of unnormalised data, so it sounds right. It describes the design, not what goes wrong. AQA wanted the consequence, such as the same price stored in many rows that could disagree.",
             tf("'Attributes don't all depend on the primary key' describes a problem caused by poor normalisation.", 1)),
       r_mis("Thinks normalised databases are faster", "Reteach: speed isn't the point", "Tidier sounds faster. Normalised designs often need joins, so queries can be slower. The benefit is each fact stored once, so copies can't disagree.",
             tf("Normalising a database always makes queries faster.", 1)),
       r_split("Full reteach: four problems, four sentences", "Write each as a sentence. Space: data stored many times wastes storage. Updates: every copy must change. Insertion: can't add a product until it's ordered. Deletion: deleting an order deletes the only record of a customer.",
             shapes("Which is a described problem.", ["A new product can't be added until it is ordered", "The design suffers from an insertion anomaly", "The relations have only reached second normal form", "Normalising the database makes its queries faster"]))],
      "AQA June 2024 8.5: under half scored. Labels on their own were NE.",
      options=["Two copies of a customer's address could hold different values", "Data inconsistency could occur in the database as a result", "Not every attribute in a relation depends on the primary key", "Unnormalised databases will always run their queries slower"],
      correct=0, misconceptions=[None, "Thinks naming the problem is enough", "States a property instead of a problem", "Thinks normalised databases are faster"]))
    S.append(hinge("Hinge 5: what stays behind", "type",
      "Hire(HireID, HireDate, BikeID, BikeModel). BikeModel moves into Bike(BikeID, BikeModel). Type the attribute that must stay in Hire to keep the link.",
      [r_ok("Skip ahead to Going Deeper", "BikeID stays as a foreign key."),
       r_mis("Thinks the moved attribute stays behind", "Reteach: the determinant stays", "BikeModel is the thing you were looking at, so it feels like the one to keep. It's the copied fact you're removing. Its determinant, BikeID, stays so each hire still knows its bike.",
             tf("After the split, Hire still stores BikeModel.", 1), 20),
       r_mis("Thinks the split needs no link", "Reteach: a split without a link loses data", "Moving data out feels like the job is done. Without BikeID in Hire, nothing says which bike was hired. Every split keeps the determinant as a foreign key.",
             tf("After splitting, Hire can still tell you which bike was hired without BikeID.", 1), 20),
       r_split("Full reteach: split and stitch", "Split: copy the determinant and its dependants into a new relation keyed on the determinant. Stitch: delete only the dependants from the old relation, leaving the determinant as a foreign key.",
             typed("Book(ISBN, Title, PublisherID, PublisherName) → Publisher(PublisherID, PublisherName). Type the attribute that stays in Book.", ["PublisherID", "publisher id"],
                   [(["PublisherName"], "Thinks the moved attribute stays behind")]))],
      "Typed. Accept BikeID.",
      accept=["BikeID", "bike id", "bike_id", "bikeid"],
      wrong=[{"answers": ["BikeModel", "bike model", "model"], "misconception": "Thinks the moved attribute stays behind"},
             {"answers": ["none", "nothing", "HireID"], "misconception": "Thinks the split needs no link"}]))
    S.append({"section": "deeper", "title": "What if we denormalise on purpose", "mode": "display",
      "media": {"type": "code", "value": "Animal(AnimalID, Name, Species, CurrentZoo)   <- CurrentZoo added\nAnimalLocation(AnimalID, ZooName, DateArrived, DateLeft)\n\nThe current zoo is now stored twice."},
      "prompt": "AQA June 2022 7.5: a zoo adds CurrentZoo to Animal on purpose. Think about why a designer would do that.",
      "steps": ["Advantage: the current zoo is found by reading one relation, with no search of AnimalLocation.", "Cost: the fact is stored twice, so a move means two updates, and the copies could disagree."],
      "script": "Going beyond the prep: breaking the rule on purpose. Real systems sometimes trade normalisation for speed. Everyone types an answer to the next three."})
    S.append(explain("Explain why: the speed gain", "Explain why adding CurrentZoo to Animal makes 'where is each animal now' quicker.",
      "without it the DBMS must search AnimalLocation for each animal's row with no DateLeft and join it to Animal; with it, the answer is read straight from Animal.",
      "Everyone types first, then show a strong and a weak answer without names. Reject 'easier' with no reason: AQA did."))
    S.append(explain("Explain why: the risk", "Explain what could go wrong when an animal moves zoo, and why.",
      "the move has to be recorded in AnimalLocation and in Animal. If one update is missed, the two copies give different current zoos, and nothing tells you which is right.",
      "Push for the mechanism: two copies, one missed update."))
    S.append(explain("Explain why: the decision", "When would a designer accept this risk, and what would they do to limit it.",
      "when the lookup is very frequent and moves are rare; limit the risk by updating both in one transaction / a trigger, or by treating AnimalLocation as the master copy and rebuilding CurrentZoo from it.",
      "Cold call after typing. There's no single right answer: credit a justified trade-off."))
    EXQ = "Normalise Booking(MemberID, ClassID, MemberName, ClassName, InstructorID, InstructorName, Room) to third normal form. The key is MemberID + ClassID; each class has one instructor and one room. [4 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Composite key, so check for partial dependencies.", "MemberName needs MemberID only: partial.", "ClassName, InstructorID, Room need ClassID only: partial.", "InstructorName needs InstructorID: a non-key dependency, which will show up after 2NF.", "Rule out: separate relations per attribute."],
      "script": "Think aloud. Cover each half of the key in turn and ask what you can still work out."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["2NF: split out Member(MemberID, ...) and Class(ClassID, ...).", "3NF: split InstructorName out of Class into Instructor(InstructorID, ...).", "Check every split left its determinant behind."],
      "script": "Plan as 2NF then 3NF. Each split is one mark in most schemes."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Booking(MemberID, ClassID (composite key)) [1]", "Member(MemberID (key), MemberName) [1]", "Class(ClassID (key), ClassName, InstructorID, Room) [1]", "Instructor(InstructorID (key), InstructorName) [1]"],
      "script": "Four relations, four marks. Point at InstructorID in Class: that's the link that stops the 3NF split losing data."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Normalise Enrol(StudentID, CourseID, StudentName, CourseTitle, TutorID, TutorRoom) to 3NF. The key is StudentID + CourseID; each course has one tutor; each tutor has one room. [4 marks]"},
      "prompt": "Your turn. 2NF first, then 3NF. Keep every determinant.",
      "steps": ["Model answer: Enrol(StudentID, CourseID (composite key)) [1]; Student(StudentID (key), StudentName) [1]; Course(CourseID (key), CourseTitle, TutorID) [1]; Tutor(TutorID (key), TutorRoom) [1]."],
      "script": "Five minutes alone. Show one answer with TutorRoom still in Course, without a name, and ask what rule it breaks."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "Problem 1: data redundancy.\nProblem 2: update anomalies."},
                "right": {"title": "Answer B", "value": "Problem 1: the same price is stored in many rows, wasting space.\nProblem 2: if one row's price is changed and another isn't, they disagree."}},
      "prompt": "Question: Describe two problems that can occur in a database that stores data more than once. [2 marks] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer B scores more marks", "Answer A scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks technical labels score more than descriptions", "Thinks naming the problem is enough", "Thinks both answers are too vague to score"],
      "steps": ["Model answer: B scores 2. Each problem says what happens and why. A scores 0: AQA's June 2024 scheme marks 'data redundancy' and 'update anomalies' as not enough on their own."],
      "script": "Vote, then pairs for one minute, then cold call. Link to Hinge 4."})
    S.append({"section": "bridge", "title": "Bridge task: the gym", "mode": "display",
      "media": {"type": "text", "value": "Visit(MemberID, VisitDate, MemberName, LockerNo, LockerBlock, BlockOpenTime)\nKey: MemberID + VisitDate. Each member has one locker; each locker is in one block; each block has one opening time.\nNormalise to 3NF."},
      "steps": ["Partial: MemberName and LockerNo depend on MemberID only.", "2NF: Visit(MemberID, VisitDate) and Member(MemberID, MemberName, LockerNo, LockerBlock, BlockOpenTime).",
                "Non-key: LockerBlock depends on LockerNo; BlockOpenTime depends on LockerBlock.", "3NF: Member(MemberID, MemberName, LockerNo), Locker(LockerNo, LockerBlock), Block(LockerBlock, BlockOpenTime).",
                "Check: every relation joins to another through a key; nothing is stored twice."],
      "script": "Same type as the worksheet's gym question, with a two-step chain. Step 1 together, step 2 from the class, then 3 to 5 alone."})
    S.append({"section": "exit", "title": "Exit 1: name the dependency", "mode": "type",
      "prompt": "Pupil(PupilID, Name, Form, FormTutor), keyed on PupilID. Type the attribute that FormTutor depends on, other than the key.",
      "accept": ["Form"], "wrong": [{"answers": ["Name", "PupilID"], "misconception": "Misses dependencies between non-key attributes"}],
      "script": "On your own. This is the 3NF test from Hinge 3."})
    S.append({"section": "exit", "title": "Exit 2: describe it", "mode": "shapes",
      "prompt": "Pick the answer that describes a problem with Pupil(PupilID, Name, Form, FormTutor).",
      "options": ["A new tutor for 12A means changing every 12A pupil's row", "The relation has a transitive dependency on Form", "The table will suffer from update anomalies later", "The relation is still only in second normal form"], "correct": 0,
      "misconceptions": [None, "States a property instead of a problem", "Thinks naming the problem is enough", "States a property instead of a problem"],
      "script": "On your own. Wrong answers here mean the describe-not-name habit needs another go next lesson."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Normalisation: 1NF, 2NF and 3NF.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at the gym question and the be-the-examiner. End the board when the lesson finishes."})
    INFO = {
     "Normalisation": "Spec 4.10.3: normalise relations to 3NF; know the properties of a 3NF relation; understand why databases are normalised. The slogan covers all three forms.",
     "Hinge 1: the key of a flat table": "Order lines: OrderID and ProductID both repeat on their own; the pair is unique. Qty needs both. A composite key is allowed in a normalised design (AQA June 2022 7.1: 'the primary key consists of only one attribute' does not have to be true).",
     "Hinge 2: name the dependency": "Partial dependency: on part of a composite key (removed in 2NF). Transitive / non-key dependency: on another non-key attribute (removed in 3NF). StudentName depends on StudentID, part of the key.",
     "Hinge 3: which normal form": "Employee has a single-attribute key, so it is automatically 2NF if 1NF. DeptID → DeptName is a non-key dependency, so it is not 3NF. Fix: Department(DeptID, DeptName), DeptID stays in Employee.",
     "Hinge 4: describe the problem": "AQA June 2024 8.5 mark scheme: redundant data wastes storage; copies could hold different values; each copy must be updated; can't store one entity without another; deleting one entity's record deletes another's data. NE: data redundancy, data inconsistency, update/insertion/deletion anomalies, harder/slower to query, uses more space.",
     "Hinge 5: what stays behind": "Splitting: the determinant moves to the new relation as its key and stays in the old relation as a foreign key. Losing it loses the link: the commonest error in normalisation answers.",
     "What if we denormalise on purpose": "AQA June 2022 7.5 mark scheme: advantage, quicker lookup of current location / only one relation searched (NE 'easier'); disadvantage, extra storage, redundancy, inconsistency, more updates, no longer normalised.",
     "Explain why: the speed gain": "Credit: fewer relations to search / no join / no need to find the AnimalLocation row with no DateLeft. Reject 'it's easier' without a reason.",
     "Explain why: the risk": "Credit: two places to update; a missed update leaves two different values; no way to know which is correct.",
     "Explain why: the decision": "Accept any justified trade-off: frequent reads and rare writes; a transaction or trigger updating both; regenerating the copy from the master data.",
     "Exam question: what I notice": "Method: cover each part of the composite key and ask what can still be determined. Partial first (2NF), then non-key to non-key (3NF).",
     "Exam question: my plan": "Most 4-mark normalisation schemes give one mark per correct relation with its key. Missing foreign keys usually costs the mark for that relation.",
     "Exam question: the finished answer": "Booking(MemberID, ClassID), Member(MemberID, MemberName), Class(ClassID, ClassName, InstructorID, Room), Instructor(InstructorID, InstructorName). Matches the worksheet's 4-mark gym question.",
     "Your turn": "Mark points: Enrol(StudentID, CourseID); Student(StudentID, StudentName); Course(CourseID, CourseTitle, TutorID); Tutor(TutorID, TutorRoom). Common error: TutorRoom left in Course.",
     "Two answers side by side": "B: 2 marks (described). A: 0 (labels are NE in the June 2024 scheme).",
     "Bridge task: the gym": "Worked chain: MemberID → LockerNo → LockerBlock → BlockOpenTime. Two non-key dependencies, so two 3NF splits.",
     "Exit 1: name the dependency": "Form → FormTutor. Names of students who type Name or PupilID go in the summary email.",
     "Exit 2: describe it": "Only the first option describes what goes wrong. Two distractors state properties and one names the anomaly.",
     "Worksheet time": "Worksheet: Check, Challenge (sort by rule broken, Hire normalisation, describe two problems), Apply (gym 3NF, be the examiner, spot the mistakes, link to E-R, C# dependency checker), Create (own table). Follow-ups are set on any 3+ mark answer that drops marks."}
    MIN = {"Normalisation": 1, "Hinge 1: the key of a flat table": 3, "Hinge 2: name the dependency": 3, "Hinge 3: which normal form": 3, "Hinge 4: describe the problem": 3, "Hinge 5: what stays behind": 3,
           "What if we denormalise on purpose": 3, "Explain why: the speed gain": 3, "Explain why: the risk": 3, "Explain why: the decision": 3, "Exam question: what I notice": 2, "Exam question: my plan": 2,
           "Exam question: the finished answer": 2, "Your turn": 5, "Two answers side by side": 4, "Bridge task: the gym": 6, "Exit 1: name the dependency": 2, "Exit 2: describe it": 2, "Worksheet time": 7}
    finish("a12-t3-l02", "Normalisation: 1NF, 2NF and 3NF (Y12 P2 T3 L2)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l02) and do 1NF and 2NF while the class answers the hinge questions. Then join back in.",
           "20261205130200_board_deck_a12_t3_l02.sql", seed=32)

# =====================================================================================================================
@deck
def a12_t3_l03():
    S = []
    S.append({"section": "hinge", "title": "Data modelling exam practice", "mode": "display",
      "media": {"type": "text", "value": "Nouns → relations\nOne-to-many both ways\nLists get their own relation\nRemove redundancy\nKeys\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. Exam practice today. Five questions first, on your own, then tap how sure you are."})
    M1 = ["Thinks an attribute can hold a list", "Repeats customer details in every row", "Thinks seats can be worked out instead of stored"]
    S.append(hinge("Hinge 1: several seats in one booking", "shapes",
      "A customer books three seats for one showing. How does a fully normalised design store the seats.",
      [r_ok("Skip ahead to Hinge 2", "One Booking row and three AssignedSeat rows. AQA June 2023 5.1."),
       r_mis(M1[0], "Reteach: lists are repeating groups", "Three seats in one field feels tidy. A relational attribute holds one value, and a list breaks 1NF: you can't search for who has seat B7. Each seat gets its own row in AssignedSeat.",
             tf("Seats = 'B6, B7, B8' in one Booking field is in first normal form.", 1)),
       r_mis(M1[1], "Reteach: one booking, many seats", "A row per seat feels natural. But each row then repeats the customer and showing, so the same facts are stored three times. Keep one Booking row and hang the seats off it.",
             tf("Repeating the customer's details on every seat row is redundant.", 0)),
       r_mis(M1[2], "Reteach: specific seats are data", "Capacity tells you how many seats exist, so it seems you could work them out. The booking is for particular seats, B6 to B8, and that choice has to be stored.",
             tf("A screen's capacity tells you which seats a customer chose.", 1)),
       r_split("Full reteach: the restaurant", "Fresh example: a restaurant order for three dishes. One Order row: who, which table, when. Three OrderItem rows: OrderID and DishID. Same shape as Booking and AssignedSeat.",
             shapes("A delivery has five parcels. How are the parcels stored.", ["One Parcel row each, holding the DeliveryID", "A list of all parcels in one Delivery field", "Five Delivery rows that repeat the address", "A ParcelCount field in the Delivery relation"]))],
      "The commonest design error in June 2023 was squeezing several seats into one relation.",
      options=["One Booking row plus one AssignedSeat row per seat", "A Seats field in Booking holding all the seat numbers", "A Booking row per seat, each with the customer's name copied", "The seats are worked out from the screen's capacity"],
      correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: read the assumption", "type",
      "Student(StudentID, Name, TutorID). Complete the assumption: each student has only one ____. Type one word.",
      [r_ok("Skip ahead to Hinge 3", "Tutor. Each foreign key is a 'has exactly one' rule."),
       r_mis("Reads the assumption from the wrong attribute", "Reteach: read the foreign key", "Name and StudentID belong to the student, so they don't tell you about anything else. The foreign key, TutorID, is the link to another entity, and it holds one value. So each student has one tutor.",
             typed("Product(ProductID, Name, SupplierID). Each product has only one ____. Type one word.", ["supplier"], [(["name", "product"], "Reads the assumption from the wrong attribute")]), 20),
       r_split("Full reteach: foreign keys as sentences", "Read each foreign key aloud: 'each student has exactly one TutorID'. Then ask if real life could break it, for example a student with two tutors after a form change. That's the assumption.",
             typed("Animal(AnimalID, Name, ZooName). Each animal is at only one ____. Type one word.", ["zoo"], [(["name", "animal"], "Reads the assumption from the wrong attribute")]))],
      "Typed, short. Accept tutor or form tutor.",
      accept=["tutor", "form tutor", "personal tutor", "tutorid", "one tutor"],
      wrong=[{"answers": ["name", "student", "studentid", "id"], "misconception": "Reads the assumption from the wrong attribute"}]))
    M3 = ["Puts the crow's foot on the wrong end", "Thinks every link is one-to-one", "Models real life rather than the stored links"]
    S.append(hinge("Hinge 3: the E-R diagram", "shapes",
      "Merit(MeritID, StudentID, TeacherID, DateAwarded). Which E-R diagram matches the database.",
      [r_ok("Skip ahead to Hinge 4", "Merit is on the many side of both. AQA June 2025 6.2."),
       r_mis(M3[0], "Reteach: the foreign key marks the many end", "The crow's foot looks like it points at the important entity. It marks the many end, and the many end is the relation holding the foreign key. Merit holds StudentID, so the crow's foot touches Merit.",
             tf("The crow's foot goes on the end of the relation that holds the foreign key.", 0)),
       r_mis(M3[1], "Reteach: ask both ways", "Each merit has one student, so it feels one-to-one. Ask the other way: one student has many merits. One-to-many.",
             tf("One student can have many merits.", 0)),
       r_mis(M3[2], "Reteach: draw what is stored", "Students and teachers do meet in real life, so a link between them feels right. The database stores that only through Merit. The question asks for the relationships the relations store.",
             tf("Student and Teacher are linked directly in these relations.", 1)),
       r_split("Full reteach: from relations to lines", "For each foreign key draw one line from its own relation to the relation it points at, with the crow's foot on the end that holds it. Merit has two foreign keys, so two lines.",
             shapes("Showing(ShowingID, ScreenNumber, FilmID). How many relationship lines does Showing need.", ["Two", "One", "Three", "None"]))],
      "AQA June 2025 6.2: well done overall; extra Student–Teacher many-to-many lines were ignored, but wrong degrees scored 0.",
      options=["Student 1–many Merit and Teacher 1–many Merit", "Merit 1–many Student and Merit 1–many Teacher", "Student 1–1 Merit and Teacher 1–1 Merit lines", "Student many–many Teacher, with no Merit lines"],
      correct=0, misconceptions=[None] + M3))
    M4 = ["Thinks redundancy stops data changing", "Thinks extra copies make searching harder", "Thinks redundancy makes lookups slower"]
    S.append(hinge("Hinge 4: denormalising", "shapes",
      "A zoo adds CurrentZoo to Animal as well as keeping AnimalLocation. Which is a valid disadvantage.",
      [r_ok("Skip ahead to Hinge 5", "Two copies of one fact can disagree. AQA June 2022 7.5."),
       r_mis(M4[0], "Reteach: copies can still change", "Duplicating data can feel like it locks it in place. Animals still move. Now each move needs two updates, and a missed one leaves two answers.",
             tf("Adding CurrentZoo to Animal stops animals being moved between zoos.", 1)),
       r_mis(M4[1], "Reteach: the other table still works", "More data sounds like more to search. AnimalLocation is unchanged and searchable. The cost is keeping two copies the same.",
             tf("AnimalLocation can still be searched after CurrentZoo is added.", 0)),
       r_mis(M4[2], "Reteach: the lookup gets faster", "Extra data sounds like extra work. The current zoo is now read straight from Animal, so that lookup is quicker. That's why designers do it; the price is the risk of inconsistency.",
             tf("Adding CurrentZoo makes finding an animal's current zoo quicker.", 0)),
       r_split("Full reteach: the trade", "Denormalising trades safety for speed. Gain: fewer relations to search. Cost: the same fact stored twice, two updates per change, copies that can disagree.",
             shapes("A shop copies each customer's town into every Order row. Which is the disadvantage.", ["A change of town must be made in many rows", "Orders can no longer be placed by customers", "The Customer relation can't be searched now", "Finding a customer's town gets much slower"]))],
      "June 2022 7.5: one advantage, one disadvantage.",
      options=["The current zoo is stored twice, so the copies could disagree", "Animals can no longer be moved from one zoo to another", "AnimalLocation can no longer be searched by the database", "Finding an animal's current zoo will now be much slower"],
      correct=0, misconceptions=[None] + M4))
    S.append(hinge("Hinge 5: how many new relations", "type",
      "Customer, Stylist and Service(ServiceID, Name, Price) exist. An appointment is for one customer with one stylist and can include several services. Type how many more relations a normalised design needs.",
      [r_ok("Skip ahead to Going Deeper", "Two: Appointment and AppointmentService."),
       r_mis("Thinks several services fit in one appointment record", "Reteach: several of something = a new relation", "One appointment feels like one record. But it can have several services, which is a repeating group. Appointment stores who, with whom, when; AppointmentService stores one row per service.",
             tf("Appointment(AppointmentID, CustomerID, StylistID, ServiceIDs) is normalised.", 1), 20),
       r_mis("Adds a relation for every pair of entities", "Reteach: only many-to-many needs a link", "Linking everything feels thorough. Customer and Stylist already link through Appointment's foreign keys. Only appointments and services are many-to-many.",
             tf("Customer to Appointment needs a link entity.", 1), 20),
       r_split("Full reteach: count the relationships", "List them. Customer to Appointment: one-to-many, a foreign key. Stylist to Appointment: one-to-many, a foreign key. Appointment to Service: many-to-many, a link entity. Appointment plus the link entity: two.",
             typed("Order and Product exist. An order has many products. Type how many more relations are needed.", ["1", "one"], [(["0", "none", "zero"], "Thinks several services fit in one appointment record")]))],
      "Typed number. Accept 2 or two.",
      accept=["2", "two"],
      wrong=[{"answers": ["1", "one"], "misconception": "Thinks several services fit in one appointment record"},
             {"answers": ["3", "three", "4", "four"], "misconception": "Adds a relation for every pair of entities"}]))
    S.append({"section": "deeper", "title": "What if a seat is sold twice", "mode": "display",
      "media": {"type": "code", "value": "AssignedSeat(BookingID, SeatNumber)   key: BookingID + SeatNumber\n\nB501  F7     <- booking 501 for showing S20\nB502  F7     <- booking 502 for showing S20\n\nBoth rows are accepted."},
      "prompt": "Two bookings for the same showing both claim seat F7.",
      "steps": ["The key only stops one booking listing F7 twice.", "Nothing stops two bookings for the same showing taking the same seat."],
      "script": "Going beyond the prep: the AQA answer is normalised, but it doesn't enforce the rule a cinema needs most. Everyone types an answer to the next three."})
    S.append(explain("Explain why: the key allows it", "Explain why BookingID + SeatNumber can't stop a seat being sold twice for one showing.",
      "the two rows have different BookingIDs, so their keys differ and both are valid. The key has no ShowingID in it, so it can't compare bookings for the same showing.",
      "Everyone types, then show a strong and a weak answer without names."))
    S.append(explain("Explain why: a better key", "AQA also accepted ShowingID + SeatNumber as the key. Explain how that stops the double sale.",
      "with ShowingID + SeatNumber as the key, a second F7 row for showing S20 repeats the key and is rejected, so each seat can be sold once per showing.",
      "Cold call after typing. This is why the mark scheme accepts both keys."))
    S.append(explain("Explain why: the price", "Storing ShowingID in AssignedSeat as well as in Booking adds a risk. Explain it.",
      "ShowingID can already be found through BookingID, so it is stored twice. If a booking is moved to another showing and AssignedSeat isn't updated, the two disagree.",
      "Link to Hinge 4: every copy is a promise to update it."))
    EXQ = "A hairdresser books appointments. Each is for one customer with one stylist and can include several services. Stylist(StylistID, Name) and Service(ServiceID, ServiceName, Price) exist. List the other relations needed, showing keys. [5 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Nouns: customer, appointment, service, stylist. Two already exist.", "Customer has no relation yet.", "'Several services' means a repeating group: its own relation.", "Rule out: Price copied into the link entity (it's in Service).", "Rule out: a customer's name as a key."],
      "script": "Think aloud with the method. Tick each step as you say it."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Customer with a made-up key.", "Appointment with CustomerID and StylistID.", "AppointmentService with a composite key.", "Redundancy check on each attribute."],
      "script": "Five marks usually means three relations plus marks for the keys. Plan the keys now."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": EXQ},
      "steps": ["Customer(CustomerID (key), Name, Phone) [1]", "Appointment(AppointmentID (key), CustomerID, StylistID, Date, Time) [1]", "AppointmentService(AppointmentID, ServiceID (composite key)) [1]",
                "Identifiers right in all three relations [2]"],
      "script": "Same shape as AQA's cinema scheme. Point out there's no Price in AppointmentService."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "A garage: each repair job is for one car, owned by one customer, and can use several parts. Part(PartID, Name, Cost) exists. List the other relations needed, showing keys. [5 marks]"},
      "prompt": "Your turn. Use the method and tick it off.",
      "steps": ["Model answer: Customer(CustomerID (key), Name, Phone) [1]; Car(Reg (key), Model, CustomerID) [1]; Job(JobID (key), Reg, Date) and JobPart(JobID, PartID (composite key), Quantity) [1]; identifiers correct throughout [2]."],
      "script": "Five minutes alone. Show one with CustomerID in Job as well as in Car, without a name, and ask whether it's redundant."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "Customer(Name (key), Phone)\nBooking(BookingID (key), ShowingID, CustomerName, ScreenNumber, Seats)"},
                "right": {"title": "Answer B", "value": "Customer(CustomerID (key), FirstName, LastName, Phone)\nBooking(BookingID (key), ShowingID, CustomerID)\nAssignedSeat(BookingID, SeatNumber (composite key))"}},
      "prompt": "The cinema question [5 marks]. Vote: which answer scores more. Then name every mark A loses.",
      "options": ["Answer B scores more marks", "Answer A scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks more attributes earn more marks", "Thinks any relations with keys score equally", "Thinks both designs are wrong"],
      "steps": ["Model answer: B scores 5. A scores 0: Name isn't a valid identifier, ScreenNumber is redundant, Seats is a list, and there's no AssignedSeat relation."],
      "script": "Vote, then pairs. Mirrors the be-the-examiner on the worksheet."})
    S.append({"section": "bridge", "title": "Bridge task: train bookings", "mode": "display",
      "media": {"type": "text", "value": "Train(TrainID, Departs, From, To) and Coach(TrainID, CoachLetter, Class) exist.\nA passenger (name, email) books one or more reserved seats on one train.\nList the other relations needed, showing keys."},
      "steps": ["Nouns still without a relation: passenger, booking, reserved seat.", "Passenger(PassengerID (key), Name, Email).", "Booking(BookingID (key), TrainID, PassengerID).",
                "ReservedSeat(BookingID, CoachLetter, SeatNumber (composite key)).", "Check: no Class or Departs copied into Booking; no names as keys."],
      "script": "Same type as the worksheet's cinema question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: redundant attribute", "mode": "type",
      "prompt": "Booking(BookingID, ShowingID, CustomerID, ...). Showing(ShowingID, ScreenNumber, FilmID, ShowDate) exists. Type one attribute that would be redundant if added to Booking.",
      "accept": ["ScreenNumber", "screen number", "FilmID", "film id", "ShowDate", "show date", "ShowTime", "show time", "screen"],
      "wrong": [{"answers": ["ShowingID", "CustomerID", "BookingID"], "misconception": "Thinks a foreign key is redundant data"}],
      "script": "On your own. This is the commonest June 2023 error."})
    S.append({"section": "exit", "title": "Exit 2: limitation", "mode": "shapes",
      "prompt": "Booking(MemberID, ClassID, BookingDate) is keyed on MemberID + ClassID. What can it never store.",
      "options": ["A member booking the same class again in a later week", "Two different members booking the same class", "One member booking two different classes", "A booking made on the same day as the class"], "correct": 0,
      "misconceptions": [None, "Thinks no attribute in a composite key may repeat", "Thinks every attribute must be unique on its own", "Reads a limitation into an attribute outside the key"],
      "script": "On your own. Names go in the summary email."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Data modelling: exam practice.\nCheck → Challenge → Apply → Check your own work."},
      "script": "Open the worksheet in admin. The cinema question and the self-check at the end matter most. End the board when the lesson finishes."})
    INFO = {
     "Data modelling exam practice": "The method on the slide is the one in the prep. Exam design questions (4.10.1 to 4.10.3) usually give some relations and ask for the rest. June 2023 5.1 (5 marks): relatively few got full marks.",
     "Hinge 1: several seats in one booking": "AQA June 2023 5.1: Customer, Booking(BookingID, ShowingID, CustomerID), AssignedSeat(BookingID, SeatNumber). Examiners: 'trying to represent a booking using just one relation' was a common mistake.",
     "Hinge 2: read the assumption": "Each foreign key: each record has exactly one of that thing. AQA June 2024 8.1 (each product has one supplier): most students got it.",
     "Hinge 3: the E-R diagram": "AQA June 2025 6.2 (1 mark): Student 1–M Merit and Teacher 1–M Merit; 0 if any incorrect relationship drawn; an added Student–Teacher many-to-many was ignored.",
     "Hinge 4: denormalising": "AQA June 2022 7.5: advantage quicker lookup / one relation searched (NE easier); disadvantage extra storage, redundancy, inconsistency, more updates, no longer normalised.",
     "Hinge 5: how many new relations": "Appointment(AppointmentID, CustomerID, StylistID, Date, Time) and AppointmentService(AppointmentID, ServiceID). Customer, Stylist and Service are given, so the answer is 2. Use Mark correct for 3 only if a student explains a valid extra relation.",
     "What if a seat is sold twice": "The AQA scheme accepts BookingID + SeatNumber or ShowingID + SeatNumber (or AssignedSeatID) for AssignedSeat. Only ShowingID + SeatNumber stops double-selling, at the price of storing ShowingID twice.",
     "Explain why: the key allows it": "Credit: different BookingIDs make different keys; ShowingID isn't in the key, so the database can't compare seats across bookings for one showing.",
     "Explain why: a better key": "Credit: a second row for the same showing and seat repeats the key and is rejected.",
     "Explain why: the price": "Credit: ShowingID is derivable from BookingID (redundant); moving a booking needs both updated or they disagree. Link to the June 2022 denormalising question.",
     "Exam question: what I notice": "Method from the prep. 'Several' or 'one or more' in a scenario is the signal for a repeating group.",
     "Exam question: my plan": "AQA's 5-mark pattern: one mark per relation with correct attributes, plus one or two marks for the identifiers.",
     "Exam question: the finished answer": "Mirrors June 2023 5.1. Reject Price in AppointmentService (it's in Service) and names as identifiers.",
     "Your turn": "Mark points: Customer (1); Car with CustomerID (1); Job and JobPart (1); identifiers (2). Quantity in JobPart is fine: it depends on the whole key. CustomerID in Job would be redundant (found through Reg).",
     "Two answers side by side": "A: 0/5. B: 5/5. Matches the worksheet's be-the-examiner, where the real examiner's mark was 0.",
     "Bridge task: train bookings": "Same structure as the cinema: Passenger, Booking, ReservedSeat. The seat key includes CoachLetter because seat numbers repeat across coaches.",
     "Exit 1: redundant attribute": "Accept any attribute of Showing other than ShowingID. A foreign key answer shows the 'foreign keys are links' idea needs revisiting.",
     "Exit 2: limitation": "MemberID + ClassID can't repeat, so the same member can't book the same class twice. AQA's style: name the concrete situation.",
     "Worksheet time": "Worksheet: Check, Challenge (limitation, assumption, denormalising, E-R, describe two problems), Apply (cinema 5-mark, be the examiner, sports club 3NF, referential integrity link, choose a Loan key), and a self-check against the method."}
    MIN = {"Data modelling exam practice": 1, "Hinge 1: several seats in one booking": 3, "Hinge 2: read the assumption": 3, "Hinge 3: the E-R diagram": 3, "Hinge 4: denormalising": 3, "Hinge 5: how many new relations": 3,
           "What if a seat is sold twice": 3, "Explain why: the key allows it": 3, "Explain why: a better key": 3, "Explain why: the price": 3, "Exam question: what I notice": 2, "Exam question: my plan": 2,
           "Exam question: the finished answer": 2, "Your turn": 5, "Two answers side by side": 4, "Bridge task: train bookings": 6, "Exit 1: redundant attribute": 2, "Exit 2: limitation": 2, "Worksheet time": 7}
    finish("a12-t3-l03", "Data modelling: exam practice (Y12 P2 T3 L3)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l03) and do Build the design while the class answers the hinge questions. Then join back in.",
           "20261205130300_board_deck_a12_t3_l03.sql", seed=33)

# ---------------------------------------------------------------------------------------------------------------------
# Block 2: Boolean algebra (4.6.5.1). NOT is written ¬ and AND · on the board. Typed answers that are expressions accept
# the usual ways of typing them (· . or nothing for AND, ¬ ~ ! for NOT, with or without spaces): see bv().
import itertools, labcheck

def bv(*exprs):
    """Accepted spellings of Boolean expressions written with ¬ · + ⊕ and spaces around + and ⊕."""
    out = []
    for e in exprs:
        for a, n, sp in itertools.product(("·", ".", ""), ("¬", "~", "!"), (True, False)):
            t = e.replace("·", a).replace("¬", n)
            if not sp: t = t.replace(" ", "")
            if t not in out: out.append(t)
        if "⊕" in e:
            for x in ("XOR", "xor", "^"):
                for sp in (True, False):
                    t = e.replace("⊕", x) if sp else e.replace(" ", "").replace("⊕", x if x == "^" else " " + x + " ")
                    if t not in out: out.append(t)
    return out

def ttable(e1, e2, vs="ABC"):
    """Truth table text comparing two expressions, worked out by labcheck (so the slide can't be wrong)."""
    a, b = labcheck.parse(e1), labcheck.parse(e2); rows = [" ".join(vs) + " | 1 | 2"]
    for bits in itertools.product((0, 1), repeat=len(vs)):
        v = dict(zip(vs, bits)); rows.append(" ".join(map(str, bits)) + " | " + str(labcheck.ev(a, v)) + " | " + str(labcheck.ev(b, v)))
    assert labcheck.same(e1, e2), (e1, e2)
    return "\n".join(rows)

def proved(*pairs):
    for a, b in pairs: assert labcheck.same(a, b), (a, b)

STD_MIN = {"hinge": 3, "deeper": 3, "modelled": 2}

@deck
def a12_t3_l04():
    proved(("A.B+1+A", "1"), ("A.B+A.¬B", "A"), ("(A+B).(A+¬B)+A.C", "A"), ("A.(B+C)+A.¬B+¬A.A", "A"), ("A.B.C+A.B.¬C+A.¬B.C+A.¬B.¬C", "A"), ("A+A.B.C", "A"), ("C.D+1", "1"))
    S = []
    S.append({"section": "hinge", "title": "Boolean identities", "mode": "display",
      "media": {"type": "text", "value": "NOT, then AND, then OR.\nX + 1 = 1    X·1 = X\nX + ¬X = 1   X·¬X = 0\nA + A·B = A\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    S.append(hinge("Hinge 1: OR with a 1", "shapes", "Simplify A·B + 1 + A.",
      [r_ok("Skip ahead to Hinge 2", "1. Anything ORed with 1 is 1, however long the rest is."),
       r_mis("Thinks X + 1 = X, like X·1 = X", "Reteach: OR isn't adding", "X·1 = X feels like it should have an OR twin. Read OR as 'either input is 1'. If one input is always 1, the output is always 1. So X + 1 = 1.",
             tf("A + 1 = A", 1)),
       r_mis("Ignores the 1 because it isn't a letter", "Reteach: constants count", "The letters look like the important part, so the 1 gets skipped. It's the most important term: OR with a 1 decides the output on its own.",
             typed("Simplify C·D + 1. Type the answer.", ["1"], [(["C·D", "C.D", "CD"], "Ignores the 1 because it isn't a letter")])),
       r_mis("Mixes up the OR and AND rules for 1", "Reteach: two rules, two gates", "X·1 = X and X + 1 = 1 look alike. Use the gate: AND needs both inputs 1, OR needs either. With a fixed 1, AND copies X and OR gives 1.",
             tf("A·1 = 1", 1)),
       r_split("Full reteach: the truth table", "Two rows. A = 0: 0 + 1 = 1. A = 1: 1 + 1 = 1. The output is 1 on both rows, so A + 1 = 1. Any expression in place of A gives the same result.",
             shapes("Simplify (A + B·C) + 1.", ["1", "A + B·C", "A", "0"]))],
      "OR rules. Watch for anyone treating + like adding numbers.",
      options=["1", "A", "A + A·B", "0"], correct=0,
      misconceptions=[None, "Thinks X + 1 = X, like X·1 = X", "Ignores the 1 because it isn't a letter", "Mixes up the OR and AND rules for 1"]))
    S.append(hinge("Hinge 2: name the rule", "type", "A + A·B = A. Type the name of the rule.",
      [r_ok("Skip ahead to Hinge 3", "Absorption. A absorbs any term that has A ANDed in it."),
       r_mis("Reaches for De Morgan whenever two terms appear", "Reteach: De Morgan needs a bar", "De Morgan is the famous rule, so it gets named for everything. It only moves a NOT across a bracket. There's no bar here: A + A·B = A is absorption.",
             tf("De Morgan's law is used in A + A·B = A.", 1), 20),
       r_split("Full reteach: why A absorbs A·B", "If A = 1, the output is 1 either way. If A = 0, A·B is 0 too, so the output is 0. B never matters. That's absorption.",
             typed("Simplify A·(A + B). Type the answer.", ["A"], [(bv("A·B"), "Thinks absorption only works with OR outside")]))],
      "Typed recall. Accept absorption or absorption law. Factorising then X + 1 = 1 is a valid route too: mark it correct by hand.",
      accept=["absorption", "absorption law", "the absorption law", "absorption rule", "absorb", "absorbtion"],
      wrong=[{"answers": ["de morgan", "de morgans", "de morgan's", "de morgan's law", "demorgan"], "misconception": "Reaches for De Morgan whenever two terms appear"}]))
    M3 = ["Cancels ¬B + B across AND terms", "Thinks a long expression must simplify", "Mixes up X·¬X and X + ¬X"]
    S.append(hinge("Hinge 3: precedence", "shapes", "A student writes A·¬B + B·C = A + C, because ¬B + B = 1. What is wrong.",
      [r_ok("Skip ahead to Hinge 4", "¬B and B sit inside separate AND terms. AQA's June 2023 report named this the commonest error."),
       r_mis(M3[0], "Reteach: put the brackets in", "Seeing ¬B and B side by side makes the cancel feel automatic. AND is done first, so it is (A·¬B) + (B·C). The + joins two AND terms, not ¬B to B. Test A = 1, B = 1, C = 0: left gives 0, right gives 1.",
             tf("A·¬B + B·C = A + C", 1)),
       r_mis(M3[1], "Reteach: some expressions are already simplest", "Questions on simplifying feel like every line must shrink. A·¬B + B·C has no pair that cancels. Leave it and say so.",
             tf("Every Boolean expression can be made shorter.", 1)),
       r_mis(M3[2], "Reteach: AND gives 0, OR gives 1", "The two complement rules look alike. X·¬X = 0 because they can't both be 1. X + ¬X = 1 because one of them always is. And neither applies here.",
             tf("B·¬B = 1", 1)),
       r_split("Full reteach: bracket every AND", "Before any cancelling, bracket every AND term: (A·¬B) + (B·C). Only things joined directly by + can use X + ¬X = 1. Here they can't.",
             shapes("Which is a correct simplification of A·¬B + B + C.", ["A + B + C", "1", "A + C", "B + C"]))],
      "AQA June 2023 9.3 examiners' report: the commonest error. Ask for a truth table row as proof.",
      options=["¬B and B are inside separate AND terms", "Nothing: ¬B + B = 1 so the answer is right", "The answer should be A·C, which is simpler", "B·¬B should have been cancelled to 1"], correct=0,
      misconceptions=[None, M3[0], M3[1], M3[2]]))
    S.append(hinge("Hinge 4: the classic pattern", "type", "Simplify A·B + A·¬B. Type the answer.",
      [r_ok("Skip ahead to Hinge 5", "A. Factorise, B + ¬B = 1, A·1 = A."),
       r_mis("Stops at B + ¬B = 1 and forgets the A", "Reteach: what's left after the 1", "B + ¬B = 1 feels like the end. It's inside a bracket: A·(B + ¬B) = A·1. One more rule: A·1 = A.",
             typed("Simplify C·D + C·¬D. Type the answer.", ["C"], [(["1"], "Stops at B + ¬B = 1 and forgets the A")]), 20),
       r_split("Full reteach: factorise first", "Spot the common letter, A. Factorise: A·(B + ¬B). Then B + ¬B = 1 and A·1 = A. Three lines, three rules.",
             typed("Simplify A·C + A·¬C. Type the answer.", ["A"], [(["1"], "Stops at B + ¬B = 1 and forgets the A")]))],
      "Typed. The pattern behind most AQA simplifications.",
      accept=["A"], wrong=[{"answers": ["1"], "misconception": "Stops at B + ¬B = 1 and forgets the A"}]))
    M5 = ["Thinks the answer earns all the marks", "Thinks a right answer with no working scores nothing", "Thinks method marks come without method"]
    S.append(hinge("Hinge 5: how it's marked", "shapes", "A 4-mark simplification gets the right final answer with no working. What does it score.",
      [r_ok("Skip ahead to Going Deeper", "1 mark. The other 3 are for working."),
       r_mis(M5[0], "Reteach: 1 + 3", "Maths questions often give full marks for the answer, so it feels the same here. AQA's mark scheme: 1 mark for the answer, up to 3 for working. No working, no working marks.",
             tf("The final answer is worth 1 mark in AQA's 4-mark simplifications.", 0)),
       r_mis(M5[1], "Reteach: the answer still counts", "'Show your working' can sound like no working means no marks. The answer mark is separate and still given.",
             tf("A correct final answer with no working scores 1 mark.", 0)),
       r_mis(M5[2], "Reteach: marks follow lines", "It feels like knowing the method should count. The examiner can only credit what's written: one mark per rule shown, up to 3.",
             tf("Working marks are given for rules the examiner can see.", 0)),
       r_split("Full reteach: the mark scheme", "AQA 2023 to 2025: 1 mark for the final answer. Up to 3 for working: De Morgan, a simplifying identity, expanding or factorising. Marking stops at the first wrong step.",
             shapes("Working lines 1 and 2 are right, line 3 is wrong. How many working marks.", ["2", "3", "0", "1"]))],
      "AQA 7517/2 mark schemes June 2023 9.3, June 2024 6.3, June 2025 13.",
      options=["1 mark", "4 marks", "0 marks", "3 marks"], correct=0, misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if the circuit is just a wire", "mode": "display",
      "media": {"type": "code", "value": "A·B + A·¬B         2 AND, 1 NOT, 1 OR\n= A·(B + ¬B)       factorise\n= A·1              X + ¬X = 1\n= A                X·1 = X\n\nFour gates do the job of one wire."},
      "prompt": "Going beyond the prep: what simplifying does to real hardware.",
      "steps": ["The output never depends on B.", "Every gate removed saves cost, power and delay."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the wire", "Explain why the circuit for A·B + A·¬B can be replaced by a wire from input A.",
      "whatever B is, exactly one of the two terms equals A·1, so the output is always the same as A; the gates never change the result.",
      "Everyone types first. Show a strong and a weak answer without names."))
    S.append(explain("Explain why: no shortcut", "A·¬B + B·C also has a B and a ¬B. Explain why it can't be reduced to a wire in the same way.",
      "¬B and B are inside separate AND terms, so there is no B + ¬B to cancel; the output depends on all three inputs (e.g. A = 1, B = 1, C = 0 gives 0).",
      "Link to Hinge 3. Push for a truth table row as evidence."))
    S.append(explain("Explain why: fewer gates", "Explain why chip designers simplify Boolean expressions before building them.",
      "fewer gates means fewer transistors, so the chip costs less, uses less power, makes less heat and the signal passes through fewer gates, so it is faster.",
      "Cold call after typing. Credit any two linked benefits."))
    Q4 = "Using the rules of Boolean algebra, simplify (A + B)·(A + ¬B) + A·C. Show your working. [4 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["A bracket times a bracket: expand first.", "B and ¬B both appear inside the brackets.", "A·C at the end: a candidate for absorption.", "Rule out: cancelling B + ¬B before expanding."],
      "script": "Think aloud. Point at each pattern and say which rule it calls for."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["1. Expand the brackets.", "2. Use X·X = X and X·¬X = 0.", "3. Absorption for everything with an A in it.", "4. Count operators in the last line."],
      "script": "Plan the rules before writing. Each one is a possible working mark."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["A·A + A·¬B + A·B + B·¬B + A·C   (expand) [1]", "A + A·¬B + A·B + 0 + A·C   (X·X = X, X·¬X = 0) [1]", "A   (X + 0 = X, then absorption: A + A·Y = A) [1]", "Final answer: A [1]"],
      "script": "One line per step, each with its rule. Point out that nothing cancelled until the brackets were gone."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Using the rules of Boolean algebra, simplify A·(B + C) + A·¬B + ¬A·A. Show your working. [4 marks]"},
      "prompt": "Your turn. One line per step, name the rule each time.",
      "steps": ["Model answer: A·B + A·C + A·¬B + 0 (expand; X·¬X = 0) [1]; A·(B + ¬B) + A·C (factorise) [1]; A + A·C (X + ¬X = 1, X·1 = X) [1]; final answer A (absorption) [1]."],
      "script": "Five minutes alone. Show one answer that cancelled too early, without a name, and ask where marking would stop."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "A·B + A·¬B = A"},
                "right": {"title": "Answer B", "value": "A·(B + ¬B)   factorise\n= A·1        X + ¬X = 1\n= A          X·1 = X"}},
      "prompt": "Question: Simplify A·B + A·¬B. Show your working. [2 marks] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer B scores more marks", "Answer A scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks a shorter answer is a better answer", "Thinks only the final answer is marked", "Thinks working without De Morgan scores nothing"],
      "steps": ["Model answer: B scores 2: a working mark for factorising and the answer mark. A scores 1: the answer with no working."],
      "script": "Vote, then pairs for one minute, then cold call. Link to Hinge 5."})
    S.append({"section": "bridge", "title": "Bridge task: four terms", "mode": "display",
      "media": {"type": "text", "value": "Simplify A·B·C + A·B·¬C + A·¬B·C + A·¬B·¬C.\nShow your working, one line per step."},
      "steps": ["Factorise the first pair: A·B·(C + ¬C).", "C + ¬C = 1 and X·1 = X: A·B.", "Same for the second pair: A·¬B.", "A·B + A·¬B = A·(B + ¬B) = A.", "Check: four terms with A in every one, so A was always likely."],
      "script": "Same type as the worksheet's 3-mark question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: absorption", "mode": "type", "prompt": "Simplify A + A·B·C. Type the answer.",
      "accept": ["A"], "wrong": [{"answers": bv("A·B·C"), "misconception": "Keeps the longer term instead of the absorbing one"}, {"answers": ["1"], "misconception": "Thinks X + X·Y = 1"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: a valid step", "mode": "shapes", "prompt": "Which line of working is a valid step.",
      "options": ["A·(A + B) → A", "A + 1 → A", "A·¬B + B·C → A + C", "A·0 → A"], "correct": 0,
      "misconceptions": [None, "Thinks X + 1 = X, like X·1 = X", "Cancels ¬B + B across AND terms", "Mixes up X·0 and X·1"],
      "script": "On your own. If more than a fifth choose A·¬B + B·C → A + C, start next lesson with Hinge 3's reteach."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Boolean identities.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at the 3-mark simplification and the C# truth table checker. End the board when the lesson finishes."})
    INFO = {
     "Boolean identities": "Spec 4.6.5.1: be familiar with Boolean identities and De Morgan's laws to manipulate and simplify expressions. AQA's mark schemes define simpler as logically equivalent with fewer logical operators.",
     "Hinge 1: OR with a 1": "X + 1 = 1 for any X. The OR rules don't behave like adding: X + X = X and X + 1 = 1.",
     "Hinge 2: name the rule": "Absorption: A + A·B = A and A·(A + B) = A. Factorising to A·(1 + B) then X + 1 = 1 is an equally valid route.",
     "Hinge 3: precedence": "AQA June 2023 9.3 examiners' report: the commonest error was simplifying B̄ + B to 1 near the start, which isn't possible because AND has a higher precedence than OR.",
     "Hinge 4: the classic pattern": "A·B + A·¬B = A·(B + ¬B) = A·1 = A. Appears in June 2023, 2024 and 2025 simplifications.",
     "Hinge 5: how it's marked": "AQA 7517/2 2023 to 2025: 1 mark final answer; max 3 working (De Morgan, simplifying identity, expand/factorise); marks for working until an incorrect step; 2023 and 2024 capped working at 2 without De Morgan.",
     "What if the circuit is just a wire": "Simplifying removes gates. A·B + A·¬B needs four gates but always equals A.",
     "Explain why: the wire": "Credit: B makes no difference to the output / the output always equals A, so no gates are needed.",
     "Explain why: no shortcut": "Credit: ¬B and B are in different AND terms; a row such as A = 1, B = 1, C = 0 shows A·¬B + B·C differs from A + C.",
     "Explain why: fewer gates": "Credit any two: lower cost, lower power, less heat, smaller area, shorter propagation delay (faster).",
     "Exam question: what I notice": "Brackets multiplied together are expanded before anything cancels. Expanding earns a working mark.",
     "Exam question: my plan": "Working marks are per technique applied: expand, identity, absorption. This question has no De Morgan step; in June 2023 and 2024 that capped working at 2.",
     "Exam question: the finished answer": "(A + B)·(A + ¬B) = A on its own (A + A·¬B + A·B + 0 = A); then A + A·C = A.",
     "Your turn": "Mark points: expand and X·¬X = 0 (1); factorise A·(B + ¬B) (1); X + ¬X = 1, X·1 = X (1); final answer A (1).",
     "Two answers side by side": "B: 2 marks (working + answer). A: 1 mark (answer only).",
     "Bridge task: four terms": "Worked: A·B + A·¬B = A. Mirrors the worksheet's 3-mark question A·B·C + A·B·¬C + A·¬B.",
     "Exit 1: absorption": "A + A·B·C = A by absorption. A·B·C answers mean the absorbing term is being mixed up.",
     "Exit 2: a valid step": "Only A·(A + B) → A is valid. A·¬B + B·C → A + C is the June 2023 error.",
     "Worksheet time": "Worksheet: Check (identities, precedence), Challenge (valid steps, quick simplifications, 3-mark simplification), Apply (¬A + A·B, be the examiner, beat the teacher, gates link, C# truth table checker), Create (own expression). Follow-ups are set on any 3+ mark answer that drops marks."}
    MIN = {t: STD_MIN.get(s["section"], 0) for s in S for t in [s["title"]]}
    MIN.update({"Boolean identities": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: four terms": 6, "Exit 1: absorption": 2, "Exit 2: a valid step": 2, "Worksheet time": 7})
    finish("a12-t3-l04", "Boolean identities (Y12 P2 T3 L4)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l04) and do The identities, then Brackets, while the class answers the hinge questions. Then join back in.",
           "20261205130400_board_deck_a12_t3_l04.sql", seed=44)

@deck
def a12_t3_l05():
    proved(("¬(A+B)", "¬A.¬B"), ("¬A.¬C", "¬(A+C)"), ("¬(A.B+C)", "(¬A+¬B).¬C"), ("¬(¬A.B)", "A+¬B"), ("¬(A.¬B).A+¬(¬A+B)", "A"), ("¬(¬A.¬B).¬(¬A+¬B)", "A.B"),
           ("¬(A+B).C+¬(¬A.¬C)", "A+C"), ("¬(A+B+C)", "¬A.¬B.¬C"), ("¬(¬A+¬B.C)", "A.(B+¬C)"), ("A+B", "¬(¬A.¬B)"))
    S = []
    S.append({"section": "hinge", "title": "De Morgan's laws", "mode": "display",
      "media": {"type": "text", "value": "Break the line, change the sign.\n¬(A·B) = ¬A + ¬B\n¬(A + B) = ¬A·¬B\nKeep the brackets.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. Five quick questions on the prep first. Answer on your own, then tap how sure you are."})
    M1 = ["Negates the letters but keeps the operator", "Changes the operator but drops the NOTs", "Puts a NOT on only one letter"]
    S.append(hinge("Hinge 1: break and change", "shapes", "Apply De Morgan's law to ¬(A + B).",
      [r_ok("Skip ahead to Hinge 2", "¬A·¬B. Both halves of the rule: break the line, change the sign."),
       r_mis(M1[0], "Reteach: the sign changes too", "Putting a NOT on each letter feels like sharing the bar out, which is half the rule. Test A = 1, B = 0: ¬(1 + 0) = 0 but ¬1 + ¬0 = 1. The + must become ·.",
             tf("¬(A·B) = ¬A·¬B", 1)),
       r_mis(M1[1], "Reteach: the line breaks, it doesn't vanish", "Changing the sign feels like the clever part, so the NOTs get forgotten. The bar is broken, not removed: each letter keeps a piece of it.",
             tf("¬(A + B) = A·B", 1)),
       r_mis(M1[2], "Reteach: every letter gets a NOT", "The NOT looks like it belongs to the first letter it touches. It covers the whole bracket, so every letter under it gets one.",
             shapes("¬(A·B·C) =", ["¬A + ¬B + ¬C", "¬A·B·C", "¬A + B + C", "¬A·¬B·¬C"])),
       r_split("Full reteach: two gates", "¬(A + B) is a NOR gate: 1 only when both inputs are 0. ¬A·¬B is also 1 only when both are 0. Same output, so equal. Break the line, change the sign.",
             typed("Apply De Morgan's law to ¬(A·B). Type the result.", bv("¬A + ¬B", "¬B + ¬A"), [(bv("¬A·¬B"), "Negates the letters but keeps the operator")]))],
      "The two laws. Check that both halves of the slogan happen.",
      options=["¬A·¬B", "¬A + ¬B", "A·B", "¬A·B"], correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: backwards", "type", "Rewrite ¬A·¬C using a single ¬. Type it.",
      [r_ok("Skip ahead to Hinge 3", "¬(A + C). AQA June 2025 rejected ¬A·¬C as a final answer."),
       r_mis("Keeps the operator when going backwards", "Reteach: backwards changes the sign too", "Joining the bars up feels like the reverse of breaking them, so the · stays. The rule works both ways: change the sign as well. ¬A·¬C = ¬(A + C).",
             typed("Rewrite ¬A + ¬B using a single ¬. Type it.", bv("¬(A·B)", "¬(B·A)"), [(bv("¬(A + B)"), "Keeps the operator when going backwards")]), 20),
       r_split("Full reteach: count operators", "¬A·¬C has three operators: two NOTs and an AND. ¬(A + C) has two. Same output on every row, fewer operators, so it is simpler.",
             typed("Rewrite ¬B·¬D using a single ¬. Type it.", bv("¬(B + D)", "¬(D + B)"), [(bv("¬(B·D)"), "Keeps the operator when going backwards")]))],
      "Typed recall. The step that cost the final mark in June 2025.",
      accept=bv("¬(A + C)", "¬(C + A)"), wrong=[{"answers": bv("¬(A·C)", "¬(C·A)"), "misconception": "Keeps the operator when going backwards"}]))
    M3 = ["Drops the brackets after De Morgan", "Changes only the outer operator", "Changes every operator to OR"]
    S.append(hinge("Hinge 3: keep the brackets", "shapes", "¬(A·B + C) equals which expression.",
      [r_ok("Skip ahead to Hinge 4", "(¬A + ¬B)·¬C. The bracket keeps ¬A + ¬B together."),
       r_mis(M3[0], "Reteach: precedence survives", "Once the bar has gone, the brackets look unnecessary. But AND is done before OR, so ¬A + ¬B·¬C means ¬A + (¬B·¬C). Test A = 0, B = 1, C = 1: the original gives 0, this gives 1. AQA June 2025: the commonest first-step error.",
             tf("¬A + ¬B·¬C = (¬A + ¬B)·¬C", 1)),
       r_mis(M3[1], "Reteach: two steps, two changes", "The top level is the + so it changes to ·. Inside, ¬(A·B) is a second De Morgan: its · changes to +. Do it in two lines.",
             shapes("¬(A·B)·¬C, after the second step, is", ["(¬A + ¬B)·¬C", "¬A·¬B·¬C", "¬A + ¬B + ¬C", "(¬A·¬B) + ¬C"])),
       r_mis(M3[2], "Reteach: AND becomes OR, OR becomes AND", "Making everything OR feels like the safe direction. Each operator swaps for the other one, so the top-level + becomes ·.",
             tf("De Morgan turns every operator under the bar into OR.", 1)),
       r_split("Full reteach: bracket first", "Bracket the terms before breaking the bar: ¬((A·B) + C). Break the top bar: ¬(A·B)·¬C. Break the next: (¬A + ¬B)·¬C. Brackets stay all the way.",
             typed("Apply De Morgan to ¬(A + B·C). Type the result.", bv("¬A·(¬B + ¬C)", "(¬B + ¬C)·¬A"), [(bv("¬A·¬B + ¬C"), "Drops the brackets after De Morgan")]))],
      "June 2025 13 report: applying De Morgan first without brackets was the commonest error.",
      options=["(¬A + ¬B)·¬C", "¬A + ¬B·¬C", "¬A·¬B·¬C", "¬A + ¬B + ¬C"], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: matching NOTs", "type", "Apply De Morgan to ¬(¬A·B). Type the result with NOTs on single letters.",
      [r_ok("Skip ahead to Hinge 5", "A + ¬B. The double NOT on A cancels because both NOTs cover exactly A."),
       r_mis("Flips the NOTs but keeps the operator", "Reteach: flip and change", "Flipping each NOT feels like the bar has been dealt with. The · under the bar must still change: ¬(¬A·B) = ¬¬A + ¬B = A + ¬B. AQA June 2023: flipping NOTs without changing signs.",
             typed("Apply De Morgan to ¬(A·¬C). Type the result.", bv("¬A + C", "C + ¬A"), [(bv("¬A·C"), "Flips the NOTs but keeps the operator")]), 20),
       r_split("Full reteach: two steps", "Step 1, break the line, change the sign: ¬¬A + ¬B. Step 2, ¬¬A = A because both NOTs cover A. Result: A + ¬B.",
             typed("Apply De Morgan to ¬(¬A + ¬B). Type the result.", bv("A·B", "B·A"), [(bv("A + B"), "Flips the NOTs but keeps the operator")]))],
      "Typed. Accept ¬¬A + ¬B too (mark correct by hand).",
      accept=bv("A + ¬B", "¬B + A"), wrong=[{"answers": bv("A·¬B", "¬B·A"), "misconception": "Flips the NOTs but keeps the operator"}]))
    M5 = ["Thinks the long bar must be broken first", "Thinks working isn't needed", "Thinks expanding always helps"]
    S.append(hinge("Hinge 5: when to use it", "shapes", "AQA June 2025: which students did better on the 4-mark simplification.",
      [r_ok("Skip ahead to Going Deeper", "Those who did the easy identities first and De Morgan later."),
       r_mis(M5[0], "Reteach: the bar can wait", "A long bar looks like the first thing to deal with. Breaking it first creates four bracketed terms. Simplify underneath first, and the last step is one short De Morgan.",
             tf("You must always remove the longest bar first.", 1)),
       r_mis(M5[1], "Reteach: working earns 3 of 4", "If you can see the answer, writing steps feels slow. The report: big jumps lose method marks and can hide the route from the examiner.",
             tf("Showing each step can earn up to 3 of the 4 marks.", 0)),
       r_mis(M5[2], "Reteach: expand when it shrinks", "Expanding earns a mark, so it feels always right. Expanding a long bracket can make more terms to cancel. Factorise or simplify first when you can.",
             tf("Expanding brackets is always the best first step.", 1)),
       r_split("Full reteach: the order of attack", "Factorise and easy identities first, De Morgan when it helps, then look again. That was the order the June 2025 report described as more successful.",
             shapes("A first step for ¬(A·B + A·¬B + ¬A·C).", ["Factorise A·B + A·¬B under the bar", "Break the bar with no brackets", "Cancel ¬A·C with A·B", "Delete the bar over everything"]))],
      "AQA June 2025 13 report: students who delayed De Morgan did better than those who used it first.",
      options=["Those who left De Morgan until later", "Those who used De Morgan straight away", "Those who wrote the final answer only", "Those who expanded every bracket first"], correct=0,
      misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if you only have NAND gates", "mode": "display",
      "media": {"type": "code", "value": "NOT from NAND:   ¬(A·A) = ¬A\nOR from NAND:    A + B = ¬(¬A·¬B)\n\nA ──NAND(A,A)──┐\n               NAND ── A + B\nB ──NAND(B,B)──┘"},
      "prompt": "Going beyond the prep: building every gate from one kind.",
      "steps": ["Two NANDs make ¬A and ¬B.", "A third NAND gives ¬(¬A·¬B), which De Morgan says is A + B."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the OR gate", "Use De Morgan's laws to explain why ¬(¬A·¬B) = A + B.",
      "breaking the bar changes · to + and gives ¬¬A + ¬¬B; each double NOT covers one letter, so it cancels, leaving A + B.",
      "Everyone types first. Show one answer that kept the · without a name."))
    S.append(explain("Explain why: NOT from NAND", "Explain how a NAND gate with both inputs joined acts as an inverter.",
      "both inputs are A, so the gate gives ¬(A·A); A·A = A, so the output is ¬A.",
      "Push for the identity X·X = X by name."))
    S.append(explain("Explain why: one gate type", "Suggest why a chip maker might build everything from NAND gates.",
      "NAND is universal: every other gate can be made from it, so only one gate design needs making and testing, which is cheaper and simpler to manufacture.",
      "Cold call after typing. Credit universal plus a manufacturing reason."))
    Q5 = "Using the rules of Boolean algebra, simplify ¬(A·¬B)·A + ¬(¬A + B). Show your working. [4 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q5},
      "steps": ["Two bars, each over a bracket: two De Morgan steps.", "NOTs inside the bars: double NOTs will cancel.", "Then probably A·something + A·something.", "Rule out: flipping the NOTs without changing the signs."],
      "script": "Think aloud. Say for each bar what the operator under it is, because that's what changes."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q5},
      "steps": ["1. De Morgan on both bars, keeping brackets.", "2. Expand and use X·¬X = 0.", "3. Factorise the common A.", "4. X + ¬X = 1, X·1 = X."],
      "script": "Plan which rule earns each working mark."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q5},
      "steps": ["(¬A + B)·A + A·¬B   (De Morgan twice, ¬¬B = B, ¬¬A = A) [1]", "¬A·A + A·B + A·¬B = A·B + A·¬B   (expand, X·¬X = 0) [1]", "A·(B + ¬B) = A·1 = A   (factorise, X + ¬X = 1, X·1 = X) [1]", "Final answer: A [1]"],
      "script": "Point at the bracket round ¬A + B. Without it, line 1 would be wrong and marking would stop."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Using the rules of Boolean algebra, simplify ¬(¬A·¬B)·¬(¬A + ¬B). Show your working. [4 marks]"},
      "prompt": "Your turn. Break each bar carefully, keep the brackets, then simplify.",
      "steps": ["Model answer: (A + B)·A·B (De Morgan on both bars, double NOTs cancel) [1]; A·A·B + B·A·B (expand) [1]; A·B + A·B = A·B (X·X = X, X + X = X) [1]; final answer A·B [1]."],
      "script": "Five minutes alone. Show one answer without brackets round A + B, without a name, and test a row."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "¬(A·B + C) = ¬A + ¬B·¬C"}, "right": {"title": "Answer B", "value": "¬(A·B + C) = ¬(A·B)·¬C = (¬A + ¬B)·¬C"}},
      "prompt": "Question: Use De Morgan's laws to write ¬(A·B + C) with NOTs on single letters. [2 marks] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer B scores more marks", "Answer A scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks fewer brackets means simpler", "Thinks brackets don't change the meaning", "Thinks both are wrong because De Morgan needs single letters"],
      "steps": ["Model answer: B scores 2: correct steps with the brackets kept. A scores 0: the brackets are lost, so it isn't equivalent (A = 0, B = 1, C = 1 gives 1 instead of 0)."],
      "script": "Vote, then pairs, then cold call. Ask for the truth table row that proves A wrong."})
    S.append({"section": "bridge", "title": "Bridge task: two bars", "mode": "display",
      "media": {"type": "text", "value": "Simplify ¬(A + B)·C + ¬(¬A·¬C).\nShow your working, one line per step."},
      "steps": ["Second bar first: ¬(¬A·¬C) = A + C (De Morgan, double NOTs cancel).", "First bar: ¬(A + B) = ¬A·¬B, so the first term is ¬A·¬B·C.", "Now ¬A·¬B·C + A + C.", "C + C·(¬A·¬B) = C by absorption.", "Answer: A + C."],
      "script": "Same type as the worksheet's 4-mark question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: three letters", "mode": "type", "prompt": "Apply De Morgan's law to ¬(A + B + C). Type the result.",
      "accept": bv("¬A·¬B·¬C"), "wrong": [{"answers": bv("¬A + ¬B + ¬C"), "misconception": "Negates the letters but keeps the operator"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: matching NOTs", "mode": "shapes", "prompt": "¬(¬A + ¬B·C) equals which expression.",
      "options": ["A·(B + ¬C)", "A + B·¬C", "A·B·¬C", "¬A·(B + C)"], "correct": 0,
      "misconceptions": [None, "Cancels NOTs that cover different parts", "Drops the brackets after De Morgan", "Moves the NOT onto the wrong letters"],
      "script": "On your own. AQA June 2023's error is A + B·¬C: if it's popular, start next lesson with it."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: De Morgan's laws.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. The 4-mark simplification and the be-the-examiner matter most. End the board when the lesson finishes."})
    INFO = {
     "De Morgan's laws": "Spec 4.6.5.1. ¬(A·B) = ¬A + ¬B and ¬(A + B) = ¬A·¬B, for any number of terms and for whole terms. On paper NOT is a bar.",
     "Hinge 1: break and change": "Break the line, change the sign. ¬(A + B) is NOR: 1 only when both inputs are 0.",
     "Hinge 2: backwards": "AQA June 2025 13: final answer ¬(A + C); R ¬A·¬C. The report: some students lost the last mark by missing this final De Morgan step.",
     "Hinge 3: keep the brackets": "AQA June 2025 13 report: students who applied De Morgan first often wrote it without brackets, which is wrong because AND binds before OR.",
     "Hinge 4: matching NOTs": "AQA June 2023 9.3 report: students cancelled NOTs over different parts of an expression instead of applying De Morgan.",
     "Hinge 5: when to use it": "AQA June 2025 13 report: students who delayed De Morgan were more successful than those who used it first.",
     "What if you only have NAND gates": "NAND is a universal gate. NOT: ¬(A·A). OR: ¬(¬A·¬B). AND: NOT of a NAND.",
     "Explain why: the OR gate": "Credit: De Morgan changes · to +; each double NOT covers one letter and cancels.",
     "Explain why: NOT from NAND": "Credit: both inputs are A; A·A = A; so the output is ¬A.",
     "Explain why: one gate type": "Credit: NAND is universal; one design to make and test; cheaper, simpler manufacturing.",
     "Exam question: what I notice": "Each bar over a bracket is a De Morgan step and a possible working mark (2 if two are done at once, as in the June 2023 scheme).",
     "Exam question: my plan": "Two De Morgan steps, expand, factorise, identities: more than the 3 working marks available, so steps can be combined.",
     "Exam question: the finished answer": "¬(A·¬B)·A + ¬(¬A + B) = A. Checked by truth table in the deck builder.",
     "Your turn": "Mark points: De Morgan on both bars to (A + B)·A·B (1); expand (1); X·X = X and X + X = X (1); final answer A·B (1).",
     "Two answers side by side": "A: 0 (not equivalent). B: 2.",
     "Bridge task: two bars": "Worked: A + C. Absorption removes ¬A·¬B·C once C is in the expression.",
     "Exit 1: three letters": "¬A·¬B·¬C. ¬A + ¬B + ¬C means the sign isn't being changed.",
     "Exit 2: matching NOTs": "A·(B + ¬C). A + B·¬C is the June 2023 error; A·B·¬C loses the brackets.",
     "Worksheet time": "Worksheet: Check (the laws, NAND/NOR), Challenge (right or wrong steps, backwards, 3-mark De Morgan, matching NOTs), Apply (4-mark simplification, be the examiner, beat the teacher, NAND link, C# De Morgan), Create (own beat-the-teacher). Follow-ups are set on any 3+ mark answer that drops marks."}
    MIN = {s["title"]: STD_MIN.get(s["section"], 0) for s in S}
    MIN.update({"De Morgan's laws": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: two bars": 6, "Exit 1: three letters": 2, "Exit 2: matching NOTs": 2, "Worksheet time": 7})
    finish("a12-t3-l05", "De Morgan's laws (Y12 P2 T3 L5)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l05) and do The two laws, then Keep the brackets, while the class answers the hinge questions. Then join back in.",
           "20261205130500_board_deck_a12_t3_l05.sql", seed=55)

@deck
def a12_t3_l06():
    J25 = "¬(A.B + ¬A.C + B.C + ¬B.A)"
    proved(("A+¬A.C", "A+C"), ("¬A.B+A.¬B", "A^B"), (J25, "¬(A+C)"), ("¬A.(B.C.D+B.C.¬D+B)+¬(¬A+B)", "A^B"), ("¬(¬A.¬B).¬(A.B)", "A^B"), ("¬(A.B+A.¬B+¬A.C)", "¬(A+C)"), ("B.C.D+B.C.¬D+B", "B"))
    S = []
    S.append({"section": "hinge", "title": "Simplification: exam practice", "mode": "display",
      "media": {"type": "text", "value": "1 mark: the answer.\n3 marks: the working.\nMarking stops at the first wrong step.\nCount the operators at the end.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. Exam practice today. Five questions first, on your own, then tap how sure you are."})
    M1 = ["Thinks correct later lines still earn marks", "Thinks the answer mark counts as working", "Thinks one error loses all but one mark"]
    S.append(hinge("Hinge 1: where marking stops", "shapes", "Lines 1 and 2 of the working are right, line 3 is wrong, lines 4 and 5 follow correctly from line 3. How many working marks.",
      [r_ok("Skip ahead to Hinge 2", "2. Marks for working until an incorrect step has been made."),
       r_mis(M1[0], "Reteach: marking stops", "Lines 4 and 5 are done correctly, so it feels fair to credit them. AQA's rule: award marks for working until an incorrect step. Everything after line 3 rests on a wrong line.",
             tf("Correct steps after a wrong step still earn working marks.", 1)),
       r_mis(M1[1], "Reteach: answer and working are separate", "The answer feels like the last line of working. It's its own mark, and here it is wrong because line 3 was.",
             tf("The final-answer mark is one of the 3 working marks.", 1)),
       r_mis(M1[2], "Reteach: earlier marks are kept", "One mistake can feel like it ruins the whole answer. Marks earned before the error stay.",
             tf("Working marks earned before a mistake are kept.", 0)),
       r_split("Full reteach: read it like an examiner", "Go down the lines. Tick each correct rule until a line is wrong, then stop. Count the ticks, up to 3. The answer mark is separate.",
             shapes("Line 1 is wrong. Lines 2 to 5 follow from it correctly. Working marks.", ["0", "3", "4", "2"]))],
      "AQA 7517/2 2023 to 2025 marking guidance.",
      options=["2", "3", "4", "1"], correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: a useful result", "type", "Simplify A + ¬A·C. Type the answer.",
      [r_ok("Skip ahead to Hinge 3", "A + C. The step that unlocks June 2025 13."),
       r_mis("Cancels A + ¬A across an AND term", "Reteach: ¬A is tied to C", "A and ¬A side by side look like X + ¬X. But ¬A·C is one AND term. Test it: A = 0, C = 0 gives 0, so it can't be 1. Two rows: A = 1 gives 1; A = 0 gives C. That's A + C.",
             typed("Simplify B + ¬B·D. Type the answer.", bv("B + D", "D + B"), [(["1"], "Cancels A + ¬A across an AND term")]), 20),
       r_mis("Drops A as if it were absorbed", "Reteach: absorption needs the same letter", "It looks like absorption. Absorption needs A + A·C; here it's ¬A·C, so A is kept and the ¬A goes.",
             tf("A + ¬A·C = C", 1), 20),
       r_split("Full reteach: split on A", "Ask what happens for each value of A. A = 1: the output is 1. A = 0: the output is C. Something that is 1 when A is 1 and C otherwise is A + C.",
             typed("Simplify ¬A + A·B. Type the answer.", bv("¬A + B", "B + ¬A"), [(["1"], "Cancels A + ¬A across an AND term")]))],
      "Typed. A + ¬A·B = A + B is worth learning by heart.",
      accept=bv("A + C", "C + A"), wrong=[{"answers": ["1"], "misconception": "Cancels A + ¬A across an AND term"}, {"answers": ["C"], "misconception": "Drops A as if it were absorbed"}]))
    M3 = ["Confuses XOR with NAND", "Thinks XOR is the same as OR", "Confuses XOR with XNOR"]
    S.append(hinge("Hinge 3: the XOR finish", "shapes", "June 2024 6.3 reached ¬A·B + A·¬B. Which is the expected final answer.",
      [r_ok("Skip ahead to Hinge 4", "A ⊕ B: one operator instead of five."),
       r_mis(M3[0], "Reteach: XOR versus NAND", "Both give 1 when the inputs differ, so they blur. NAND also gives 1 when both are 0. ¬A·B + A·¬B is 0 when both are 0. That's XOR.",
             tf("¬(A·B) is 1 when A = 0 and B = 0.", 0)),
       r_mis(M3[1], "Reteach: the 1 1 row", "XOR and OR agree on three rows. On A = 1, B = 1, OR gives 1 but ¬A·B + A·¬B gives 0. Exclusive: one or the other, not both.",
             shapes("A ⊕ B when A = 1 and B = 1 is", ["0", "1", "A", "B"])),
       r_mis(M3[2], "Reteach: differ, not match", "XNOR is the one that gives 1 when they match. ¬A·B + A·¬B needs exactly one of them to be 1, so the inputs differ: XOR.",
             tf("¬A·B + A·¬B is 1 when A and B are the same.", 1)),
       r_split("Full reteach: read the terms", "¬A·B is 'B but not A'. A·¬B is 'A but not B'. ORed: exactly one of them. That is exclusive OR, written A ⊕ B.",
             typed("Type the gate name for ¬A·B + A·¬B.", ["XOR", "exclusive or", "exclusive-or", "eor", "x-or"], [(["OR"], "Thinks XOR is the same as OR"), (["NAND"], "Confuses XOR with NAND")]))],
      "AQA June 2024 6.3: final answer A ⊕ B; also accepted ¬A·B + A·¬B and XOR.",
      options=["A ⊕ B", "¬(A·B)", "A + B", "¬(A ⊕ B)"], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: one step further", "type", "Correct working ends at ¬A·¬C. Type the expression with fewer operators.",
      [r_ok("Skip ahead to Hinge 5", "¬(A + C). June 2025 rejected ¬A·¬C."),
       r_mis("Keeps the operator when going backwards", "Reteach: backwards changes the sign", "Joining the bars up feels like undoing a break, so the · stays. De Morgan works both ways, sign change included: ¬A·¬C = ¬(A + C).",
             typed("Rewrite ¬B·¬D using a single ¬. Type it.", bv("¬(B + D)", "¬(D + B)"), [(bv("¬(B·D)"), "Keeps the operator when going backwards")]), 20),
       r_split("Full reteach: count and compare", "¬A·¬C: two NOTs and an AND, 3 operators. ¬(A + C): one NOT and an OR, 2. Same truth table, fewer operators: that's the expected answer.",
             typed("Rewrite ¬A·¬B·¬C using a single ¬. Type it.", bv("¬(A + B + C)"), [(bv("¬(A·B·C)"), "Keeps the operator when going backwards")]))],
      "June 2025 13 mark scheme: R ¬A·¬C. The report says some students got 3 of 4 for missing this.",
      accept=bv("¬(A + C)", "¬(C + A)"), wrong=[{"answers": bv("¬(A·C)", "¬(C·A)"), "misconception": "Keeps the operator when going backwards"}]))
    M5 = ["Applies De Morgan first and drops the brackets", "Cancels terms that aren't complements", "Thinks a bar over everything can be ignored"]
    S.append(hinge("Hinge 5: the first step", "shapes", "Which is a correct first step for ¬(A·B + ¬A·C + B·C + ¬B·A).",
      [r_ok("Skip ahead to Going Deeper", "Factorise under the bar. AQA June 2025's route."),
       r_mis(M5[0], "Reteach: the bracket trap", "The long bar is the most obvious thing on the page. Breaking it first needs four bracketed terms: (¬A + ¬B)·(A + ¬C)·(¬B + ¬C)·(B + ¬A). Without them the line is wrong and marking stops.",
             tf("¬(A·B + C) = ¬A + ¬B·¬C", 1)),
       r_mis(M5[1], "Reteach: complements only", "B·C and ¬B·A both have B in, so they look like a pair. Only X and ¬X cancel, and only when joined directly. These are different terms.",
             tf("B·C + ¬B·A = A + C", 1)),
       r_mis(M5[2], "Reteach: the bar is the answer's NOT", "A bar over everything can look like decoration. It's a NOT on the whole result. Simplify underneath, then keep it: ¬(A + C).",
             tf("¬(A + C) and A + C are equivalent.", 1)),
       r_split("Full reteach: inside first", "Leave the bar. Underneath: A·B + ¬B·A factorises to A·(B + ¬B) = A. Then A + ¬A·C = A + C, and C + B·C = C. Put the bar back on: ¬(A + C).",
             typed("Simplify A·B + A·¬B + ¬A·C (no bar). Type the answer.", bv("A + C", "C + A"), [(["1"], "Cancels terms that aren't complements")]))],
      "AQA June 2025 13 report: the commonest first-step error was De Morgan without brackets.",
      options=["Factorise A·B + ¬B·A under the bar", "Break the bar, writing ¬A + ¬B·A + …", "Cancel B·C with ¬B·A to give A + C", "Delete the bar, since it covers all"], correct=0,
      misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if you test it instead", "mode": "display",
      "media": {"type": "code", "value": "1 = ¬(A·B + ¬A·C + B·C + ¬B·A)    2 = ¬(A + C)\n" + ttable(J25, "¬(A+C)")},
      "prompt": "Going beyond the prep: a truth table proves the June 2025 answer without any algebra.",
      "steps": ["All 8 rows match, so the expressions are equivalent.", "The algebra is still needed for the marks: the question says use Boolean algebra."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the table proves it", "Explain why matching outputs on all 8 rows proves the two expressions are equivalent.",
      "the table covers every possible combination of A, B and C; if the outputs match on all of them, there is no input where the expressions differ, which is what equivalent means.",
      "Everyone types first. Listen for 'every possible combination'."))
    S.append(explain("Explain why: algebra still matters", "Give two reasons an exam asks for Boolean algebra rather than a truth table.",
      "the working shows the rules used, so method marks can be given; with more inputs a truth table grows fast (16 rows for 4 letters, 32 for 5), and algebra also finds the simplest form rather than just checking one.",
      "Cold call. Credit marks, size and finding the answer."))
    S.append(explain("Explain why: find your own error", "Explain how a truth table can find the first wrong line of your own working.",
      "work out one row (or the whole table) for each line in turn; every correct line matches the original, so the first line whose output differs is the first wrong step.",
      "Link to the worksheet's detective tasks."))
    Q6 = "Using the rules of Boolean algebra, simplify ¬A·(B·C·D + B·C·¬D + B) + ¬(¬A + B). Show your working. [4 marks] (AQA June 2024 6.3)"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q6},
      "steps": ["Inside the bracket: B·C·D and B·C·¬D differ only in D.", "B is ORed with terms that contain B: absorption.", "One bar: a De Morgan step, needed for more than 2 working marks.", "Rule out: stopping at ¬A·B + A·¬B."],
      "script": "Think aloud. Find the De Morgan step first, because without it working was capped at 2."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q6},
      "steps": ["1. Factorise B·C·(D + ¬D).", "2. Identities and absorption to reach ¬A·B.", "3. De Morgan on ¬(¬A + B).", "4. Spot XOR."],
      "script": "Three different techniques, three working marks."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q6},
      "steps": ["¬A·(B·C·(D + ¬D) + B) + ¬(¬A + B)   (factorise) [1]", "¬A·(B·C + B) + ¬(¬A + B) = ¬A·B + ¬(¬A + B)   (X + ¬X = 1, X·1 = X, absorption) [1]", "¬A·B + A·¬B   (De Morgan, ¬¬A = A) [1]", "Final answer: A ⊕ B [1]"],
      "script": "This is AQA's Example Solution 1, written with ¬. Point at the last line: one operator."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Using the rules of Boolean algebra, simplify ¬(¬A·¬B)·¬(A·B). Show your working. [4 marks]"},
      "prompt": "Your turn. Two bars, then expand, then look for the finish.",
      "steps": ["Model answer: (A + B)·(¬A + ¬B) (De Morgan on both bars, double NOTs cancel) [1]; A·¬A + A·¬B + B·¬A + B·¬B (expand) [1]; A·¬B + ¬A·B (X·¬X = 0, X + 0 = X) [1]; final answer A ⊕ B [1]."],
      "script": "Five minutes alone. Show an answer that stopped at A·¬B + ¬A·B and ask what it scores."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "A·(B + ¬B) + ¬A·C + B·C  factorise\nA + ¬A·C + B·C   X + ¬X = 1, X·1 = X\nA + C            A + ¬A·B = A + B, absorption\n¬A·¬C            De Morgan"},
                "right": {"title": "Answer B", "value": "¬(A + C)"}},
      "prompt": "Question: AQA June 2025 13 [4 marks]. Vote: which answer scores more. Then say which marks each one gets.",
      "options": ["Answer A scores more marks", "Answer B scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks only the final answer is marked", "Thinks a wrong last line cancels all working", "Thinks the bar must be broken first to score"],
      "steps": ["Model answer: A scores 3: three correct working steps, but ¬A·¬C is rejected as the final answer. B scores 1: the right answer with no working."],
      "script": "Vote, then pairs, then cold call. Both lessons in one slide: show working, then count operators."})
    S.append({"section": "bridge", "title": "Bridge task: under the bar", "mode": "display",
      "media": {"type": "text", "value": "Simplify ¬(A·B + A·¬B + ¬A·C).\nShow your working, one line per step."},
      "steps": ["Leave the bar. Factorise A·(B + ¬B).", "X + ¬X = 1, X·1 = X: ¬(A + ¬A·C).", "A + ¬A·C = A + C: ¬(A + C).", "Count operators: 2. Stop here.", "Check: a truth table row, A = 0, C = 0, gives 1 for both."],
      "script": "Same type as the worksheet's June 2025 question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: first part of June 2024", "mode": "type", "prompt": "Simplify B·C·D + B·C·¬D + B. Type the answer.",
      "accept": ["B"], "wrong": [{"answers": bv("B·C"), "misconception": "Stops after the first factorise"}, {"answers": ["1"], "misconception": "Cancels terms that aren't complements"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: the lost mark", "mode": "shapes", "prompt": "Correct working ends at ¬A·¬C, as in June 2025. Which mark is lost.",
      "options": ["The final-answer mark", "All three working marks", "One working mark", "No marks at all"], "correct": 0,
      "misconceptions": [None, "Thinks a late slip cancels earlier working", "Thinks the answer mark is a working mark", "Thinks any equivalent answer scores"],
      "script": "On your own. Wrong answers here mean the operator count habit needs another go next lesson."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Boolean simplification: exam practice.\nCheck → Challenge → Apply → Check your own work."},
      "script": "Open the worksheet in admin. The three past paper questions and the self-check at the end matter most. End the board when the lesson finishes."})
    INFO = {
     "Simplification: exam practice": "Spec 4.6.5.1. Past 4-mark simplifications: June 2022 3.3 (A·B + C), June 2023 9.3 (A), June 2024 6.3 (A ⊕ B), June 2025 13 (¬(A + C)).",
     "Hinge 1: where marking stops": "Marking guidance: award marks for working out until an incorrect step has been made.",
     "Hinge 2: a useful result": "A + ¬A·B = A + B. Used in June 2025 13 (A + ¬A·C = A + C).",
     "Hinge 3: the XOR finish": "June 2024 6.3: 1 mark for A ⊕ B; A. XOR instead of ⊕; A. ¬A·B + A·¬B.",
     "Hinge 4: one step further": "June 2025 13: 1 mark for ¬(A + C), R ¬A·¬C. Report: some students got 3 of 4 by missing the final De Morgan step.",
     "Hinge 5: the first step": "June 2025 13 report: applying De Morgan first often gave ¬A + ¬B·A + ¬C·¬B + ¬C·B + ¬A, incorrect because AND binds before OR; correct only with brackets.",
     "What if you test it instead": "The truth table on the slide was worked out by the deck builder from both expressions.",
     "Explain why: the table proves it": "Credit: every combination of inputs is tested; equivalent means the same output for every input.",
     "Explain why: algebra still matters": "Credit any two: method marks need visible rules; tables double in size with each input; algebra finds the simplest form.",
     "Explain why: find your own error": "Credit: compare each line with the original on a row; the first mismatch is the first wrong step.",
     "Exam question: what I notice": "June 2024 6.3: max 2 for working without a successful De Morgan step.",
     "Exam question: my plan": "Factorise, identity/absorption, De Morgan: three techniques, one mark each.",
     "Exam question: the finished answer": "AQA June 2024 6.3 Example Solution 1, in ¬ notation. Final answer A ⊕ B.",
     "Your turn": "Mark points: De Morgan on both bars (1); expand (1); X·¬X = 0 and X + 0 = X (1); A ⊕ B (1). Accept A·¬B + ¬A·B for the answer only if the class has agreed AQA's 2024 acceptance applies.",
     "Two answers side by side": "A: 3 (working) + 0 (answer rejected). B: 1 (answer only).",
     "Bridge task: under the bar": "¬(A·B + A·¬B + ¬A·C) = ¬(A + C). Mirrors June 2025 13 with fewer terms.",
     "Exit 1: first part of June 2024": "B·C·(D + ¬D) + B = B·C + B = B.",
     "Exit 2: the lost mark": "Only the final-answer mark is lost: June 2025 13 mark scheme R ¬A·¬C.",
     "Worksheet time": "Worksheet: Check (marking rules, past answers, a route to order), Challenge (A + ¬A·C, June 2023 9.3, the ¬A·¬C mark), Apply (June 2024 6.3, June 2025 13, be the examiner, truth table link, C# operator counter), self-check against the mark scheme rules."}
    MIN = {s["title"]: STD_MIN.get(s["section"], 0) for s in S}
    MIN.update({"Simplification: exam practice": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: under the bar": 6, "Exit 1: first part of June 2024": 2, "Exit 2: the lost mark": 2, "Worksheet time": 7})
    finish("a12-t3-l06", "Boolean simplification: exam practice (Y12 P2 T3 L6)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l06) and do the two worked past papers while the class answers the hinge questions. Then join back in.",
           "20261205130600_board_deck_a12_t3_l06.sql", seed=66)

# ---------------------------------------------------------------------------------------------------------------------
# Block 3: floating point (4.5.4.4 to 4.5.4.9). Mantissa and exponent are both two's complement with the point after the
# first mantissa bit. Every value on the slides is worked out by labcheck (fp_is, fp_closest, fp_extremes), so a wrong
# number stops the build. Typed bit patterns accept the usual ways of typing them: see fpa().
from fractions import Fraction as Fr
from labcheck import fp_is, fp_closest, fp_extremes

def fpa(m, e, *more):
    """Accepted spellings of a mantissa and exponent: with or without the point, a space or a comma between them."""
    out = []
    for mm, ee in [(m, e)] + list(zip(more[::2], more[1::2])):
        for a in (mm[0] + "." + mm[1:], mm):
            for sep in (" ", ", ", ",", " , "):
                t = a + sep + ee
                if t not in out: out.append(t)
    return out
def F(m, e): return f"{m[0]}.{m[1:]} {e}"

@deck
def a12_t3_l07():
    fp_is("01101000", "1101", "13/128"); fp_is("10100011", "0101", -23.25); fp_is("10100101", "0101", -22.75); fp_is("01011101", "0101", 23.25)
    fp_is("10100011", "1011", Fr(-93, 4) / 1024); fp_is("10110000", "0010", -2.5); fp_is("10101000", "1100", "-11/256"); fp_is("10010010", "0100", -13.75)
    fp_is("10101010", "0011", -5.375); fp_is("10111000", "1011", "-9/512"); fp_is("01010000", "1101", "5/64"); fp_is("10010100", "0011", -6.75)
    fp_is("01011000", "0011", 5.5); fp_is("01110000", "1110", "7/32"); fp_is("01000000", "0111", 64); fp_is("01000000", "1000", "1/512")
    assert Fr(21, 256) == Fr(0b00010101, 256) and Fr(-11) == -16 + 4 + 1   # the two wrong answers to Hinge 5
    S = []
    S.append({"section": "hinge", "title": "Floating point representation", "mode": "display",
      "media": {"type": "text", "value": "Value = mantissa × 2^exponent\nBoth two's complement.\nPoint after the first mantissa bit.\nExponent +: point right. Exponent −: point left.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    M1 = ["Moves the point right for a negative exponent", "Thinks a negative exponent makes the number negative", "Ignores the exponent"]
    S.append(hinge("Hinge 1: which way the point moves", "shapes", "Calculate the denary value of " + F("01101000", "1101") + ".",
      [r_ok("Skip ahead to Hinge 2", "13/128. 1101 is −3, so the point moves 3 places left: 0.0001101."),
       r_mis(M1[0], "Reteach: negative means left", "Moving right is what the last few questions needed, so it feels automatic. A negative exponent divides by a power of 2, so the number shrinks. 0.1101 is already under 1, and the answer has to be smaller still.",
             shapes("Calculate the denary value of " + F("01110000", "1110") + ".", ["7/32", "3.5", "−7/32", "7/8"], mis=[None, M1[0], M1[1], M1[2]])),
       r_mis(M1[1], "Reteach: the sign lives in the mantissa", "The exponent has a minus sign, so the answer seems to need one too. The exponent only says how far the point moves. The first mantissa bit is 0, so the number is positive.",
             tf(F("01010000", "1101") + " stores a positive number.", 0)),
       r_mis(M1[2], "Reteach: two parts, one value", "0.8125 is a correct conversion of the mantissa, so it feels finished. The value is mantissa × 2 to the power of the exponent: 0.8125 × ⅛.",
             typed("Calculate the denary value of " + F("01000000", "0111") + ".", ["64"], [(["0.5", "1/2"], M1[2])])),
       r_split("Full reteach: exponent first", "Fresh example: 0.1100000 1111. Exponent first: 1111 is −1. Negative, so one place left: 0.011. That is ¼ + ⅛ = 0.375. Exponent, direction, then read the bits.",
             typed("Calculate the denary value of " + F("01010000", "1101") + ". Type a fraction or a decimal.", ["5/64", "0.078125"], [(["5"], M1[0]), (["-5/64", "−5/64", "-0.078125", "−0.078125"], M1[1])]))],
      "AQA June 2023 6.1. The commonest error was moving the point right, giving 6.5.",
      options=["13/128", "6.5", "−13/128", "0.8125"], correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: the exponent", "type", "Type the denary value of the exponent 1101.",
      [r_ok("Skip ahead to Hinge 3", "−3. The leftmost exponent bit is worth −8."),
       r_mis("Reads the exponent as unsigned", "Reteach: the exponent is two's complement too", "13 is what 1101 means in unsigned binary, which is the first thing everyone learns. In these questions the exponent is two's complement: −8 + 4 + 1 = −3.",
             typed("Type the denary value of the exponent 1010.", ["-6", "−6"], [(["10"], "Reads the exponent as unsigned")]), 20),
       r_split("Full reteach: place values", "Write the place values over the bits: −8, 4, 2, 1. 1101 has −8, 4 and 1: −3. 0111 has 4, 2 and 1: 7. A 1 at the front always means negative.",
             typed("Type the denary value of the exponent 1000.", ["-8", "−8"], [(["8"], "Reads the exponent as unsigned")]))],
      "Typed recall. Most errors come from reading 1101 as 13.",
      accept=["-3", "−3", "minus 3", "negative 3"], wrong=[{"answers": ["13"], "misconception": "Reads the exponent as unsigned"}, {"answers": ["3"], "misconception": "Drops the sign of the exponent"}]))
    M3 = ["Converts −23 and the 0.25 separately", "Forgets to make the mantissa negative", "Makes the exponent negative as well"]
    S.append(hinge("Hinge 3: storing −23.25", "shapes", "Store −23.25 with a mantissa that starts 1.0.",
      [r_ok("Skip ahead to Hinge 4", "1.0100011 0101. +23.25 first, then two's complement of the whole number."),
       r_mis(M3[0], "Reteach: the fraction bits are positive", "Writing −23 and then .01 feels like writing −23 and then the 0.25. But every bit after the point adds a positive amount, so .01 pulls −23 up to −22.75. Convert the whole +23.25, then flip and add 1 in the last place.",
             tf("101001.01 in two's complement is −23.25.", 1)),
       r_mis(M3[1], "Reteach: the sign is the first mantissa bit", "The exponent and shift took all the effort, so the sign slips. A mantissa starting 0 is positive, whatever comes after it. −23.25 needs a mantissa starting 1.",
             tf(F("01011101", "0101") + " stores −23.25.", 1)),
       r_mis(M3[2], "Reteach: the exponent is how far", "Negative number, so everything seems to need a minus. The exponent says the point moved 5 places, which is +5 for any number from 16 to 32, positive or negative.",
             typed("Type the exponent, in binary, for storing −23.25.", ["0101", "101"], [(["1011"], M3[2])])),
       r_split("Full reteach: positive first", "Fresh example: −5.375. +5.375 = 0101.011. Flip and add 1 at the end: 1010.101. Move the point 3 places to 1.010101. Mantissa 1.0101010, exponent 0011.",
             shapes("Store −5.375 with a mantissa that starts 1.0.", [F("10101010", "0011"), F("10110110", "0011"), F("01010110", "0011"), F("10101010", "1101")], mis=[None, M3[0], M3[1], M3[2]]))],
      "AQA June 2023 6.2. The commonest error was −23 then +0.25, which is −22.75.",
      options=[F("10100011", "0101"), F("10100101", "0101"), F("01011101", "0101"), F("10100011", "1011")], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: a negative mantissa", "type", "Calculate the denary value of " + F("10110000", "0010") + ".",
      [r_ok("Skip ahead to Hinge 5", "−2.5. −0.625 × 4."),
       r_mis("Ignores the exponent", "Reteach: apply the exponent", "−0.625 is a correct reading of the mantissa, so it feels like the answer. The exponent 2 still has to move the point: −0.625 × 4 = −2.5.",
             typed("Calculate the denary value of " + F("10100000", "0001") + ".", ["-1.5", "−1.5", "-3/2", "−3/2"], [(["-0.75", "−0.75"], "Ignores the exponent")]), 20),
       r_mis("Reads the shifted mantissa as unsigned", "Reteach: the first bit stays negative", "After moving the point, 101.1 looks like an ordinary binary number. The leftmost bit is still the sign bit and is now worth −4: −4 + 1 + ½ = −2.5.",
             tf("101.1 in two's complement is −2.5.", 0), 20),
       r_split("Full reteach: two methods", "Method 1: mantissa × 2^exponent: −1 + ¼ + ⅛ = −0.625, times 4 = −2.5. Method 2: move the point 2 right to 101.1 and use −4, 2, 1, ½: −2.5. Use one and check with the other.",
             typed("Calculate the denary value of " + F("10100000", "0010") + ".", ["-3", "−3"], [(["5"], "Reads the shifted mantissa as unsigned"), (["-0.75", "−0.75"], "Ignores the exponent")]))],
      "Typed. Check the sign on every answer.",
      accept=["-2.5", "−2.5", "-5/2", "−5/2", "minus 2.5"],
      wrong=[{"answers": ["-0.625", "−0.625"], "misconception": "Ignores the exponent"}, {"answers": ["5.5", "2.5"], "misconception": "Reads the shifted mantissa as unsigned"}]))
    M5 = ["Pads a negative mantissa with 0s when the point moves left", "Moves the point right for a negative exponent", "Ignores the exponent"]
    S.append(hinge("Hinge 5: moving a negative point left", "shapes", "Calculate the denary value of " + F("10101000", "1100") + ".",
      [r_ok("Skip ahead to Going Deeper", "−11/256. The new bits on the left are copies of the sign bit."),
       r_mis(M5[0], "Reteach: copy the sign bit", "Padding with 0s works for positive numbers, so it gets used here too. A 0 at the front makes the number positive. Copy the sign bit instead: 1.0101 becomes 1.11110101, still negative.",
             tf("1.0101 with the point moved 4 places left is 1.11110101.", 0)),
       r_mis(M5[1], "Reteach: negative means left", "Moving right is the habit from positive exponents. 1100 is −4, so the point moves 4 places left and the number gets closer to zero.",
             tf("A negative exponent moves the point to the right.", 1)),
       r_mis(M5[2], "Reteach: two parts, one value", "−11/16 is the mantissa, read correctly. It still has to be multiplied by 2^−4 = 1/16.",
             typed("Calculate the denary value of " + F("10100000", "1111") + ".", ["-3/8", "−3/8", "-0.375", "−0.375"], [(["-0.75", "−0.75", "-3/4", "−3/4"], M5[2])])),
       r_split("Full reteach: multiply instead", "Moving the point is one route. The safer route for negatives: mantissa −11/16, exponent −4, so −11/16 × 1/16 = −11/256. No padding to think about.",
             shapes("Calculate the denary value of " + F("10111000", "1011") + ".", ["−9/512", "23/512", "−18", "−9/16"], mis=[None, M5[0], M5[1], M5[2]]))],
      "AQA June 2025 12.4 used a 6-bit exponent; the report saw +21/256 instead of −11/256.",
      options=["−11/256", "21/256", "−11", "−11/16"], correct=0, misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if the exponent were unsigned", "mode": "display",
      "media": {"type": "code", "value": "0.1000000 × 2^7   = 64\n0.1000000 × 2^0   = 0.5\n0.1000000 × 2^−8  = 1/512\n\nSame mantissa. The signed exponent\nreaches above 1 and below 1."},
      "prompt": "Going beyond the prep: why both parts are two's complement.",
      "steps": ["A negative exponent is how floating point stores tiny numbers.", "A negative mantissa is how it stores negative numbers. Two jobs, two signs."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: a signed exponent", "Explain why the exponent is stored in two's complement, with negative values allowed.",
      "an unsigned exponent could only move the point right, so the system could not store numbers smaller than ½; negative exponents move the point left to store small values close to zero.",
      "Everyone types first. Show a strong and a weak answer without names."))
    S.append(explain("Explain why: where the sign is", "Explain why " + F("01010000", "1101") + " is positive even though its exponent is negative.",
      "the sign of the number comes from the first mantissa bit, which is 0; the negative exponent only moves the point left, making the value smaller (5/64), not negative.",
      "Link to Hinge 1. Push for 'size' versus 'sign'."))
    S.append(explain("Explain why: positive first", "Explain why storing −23.25 starts by writing +23.25 in fixed point.",
      "the bits after the point are positive place values, so −23 followed by .01 is −22.75; converting the whole of +23.25 to two's complement makes every bit, including the fraction, part of the negative number.",
      "Link to Hinge 3. Credit an example showing −22.75."))
    Q4 = "Write the normalised floating point representation of −13.75 using an 8-bit mantissa and 4-bit exponent, both two's complement. Show your working. [3 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["Negative, with a fraction: the −23.25 trap.", "13.75 is between 8 and 16, so 4 binary digits before the point.", "Mantissa must start 1.0 for a negative number.", "Rule out: writing −13 and then .11."],
      "script": "Think aloud. Point at each feature and say what it means for the answer."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["1. +13.75 in fixed point.", "2. Two's complement of the whole thing.", "3. Move the point to get 1.0, count the places.", "4. Pad to 8 bits and convert back to check."],
      "script": "Each step is a method mark if the final answer goes wrong."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["+13.75 = 01101.11 [1]", "−13.75 = 10010.01 (flip, add 1 in the last place) [1]", "Point moves 4 places: 1.001001, exponent 0100 [1]", "Answer: mantissa 10010010, exponent 0100. Check: −0.859375 × 16 = −13.75"],
      "script": "One line per mark. Finish with the check, out loud."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Write the normalised floating point representation of −5.375 (8-bit mantissa, 4-bit exponent, two's complement). Show your working. [3 marks]"},
      "prompt": "Your turn. Positive first, then two's complement, then shift.",
      "steps": ["Model answer: +5.375 = 0101.011 [1]; −5.375 = 1010.101 [1]; mantissa 10101010, exponent 0011 [1]. Check: −0.671875 × 8 = −5.375."],
      "script": "Five minutes alone. Show one answer that used −5 then .375, without a name, and ask what it really stores."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "Mantissa −0.5625, exponent −5\n−0.5625 × 2^−5 = −0.017578125"},
                "right": {"title": "Answer B", "value": "Mantissa −0.5625, exponent −5\nMove the point 5 places right:\n101110.00 = −18"}},
      "prompt": "Question: Calculate the denary value of 1.0111000 1011. [2 marks] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer A scores more marks", "Answer B scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks a whole-number answer is more likely right", "Thinks the method mark is all that counts", "Thinks a wrong final answer scores nothing"],
      "steps": ["Model answer: A scores 2. B scores 1: the method mark for the correct mantissa and exponent, but the point went the wrong way."],
      "script": "Vote, then pairs for one minute, then cold call. AQA June 2024 4.2."})
    S.append({"section": "bridge", "title": "Bridge task: −9.5", "mode": "display",
      "media": {"type": "text", "value": "Store −9.5 with a mantissa that starts 1.0.\nShow every step, then check it."},
      "steps": ["+9.5 = 01001.1", "Flip the bits and add 1 in the last place: 10110.1", "Move the point 4 places: 1.01101", "Mantissa 10110100, exponent 0100", "Check: −1 + ¼ + ⅛ + 1/32 = −0.59375, × 16 = −9.5"],
      "script": "Same type as the worksheet's 3-mark question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: a small positive", "mode": "type", "prompt": "Calculate the denary value of " + F("01010000", "1101") + ". Type a fraction or a decimal.",
      "accept": ["5/64", "0.078125"], "wrong": [{"answers": ["5"], "misconception": "Moves the point right for a negative exponent"}, {"answers": ["-5/64", "−5/64", "-0.078125", "−0.078125"], "misconception": "Thinks a negative exponent makes the number negative"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: storing a negative", "mode": "shapes", "prompt": "Store −6.75 with a mantissa that starts 1.0.",
      "options": [F("10010100", "0011"), F("10101100", "0011"), F("01101100", "0011"), F("10010100", "1101")], "correct": 0,
      "misconceptions": [None, "Converts the whole number and the fraction separately", "Forgets to make the mantissa negative", "Makes the exponent negative as well"],
      "script": "On your own. If more than a fifth choose 1.0101100, start next lesson with Hinge 3's reteach."})
    fp_is("10101100", "0011", -5.25)   # −6 then .75: the value the separate-conversion option really stores
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Floating point representation.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at the −6.75 question, the examiner task and the C# decoder. End the board when the lesson finishes."})
    INFO = {
     "Floating point representation": "Spec 4.5.4.4: floating point in a given number of bits, mantissa + exponent, both two's complement in exams. Students don't need IEEE 754.",
     "Hinge 1: which way the point moves": "0.1101 × 2^−3 = 0.0001101 = 13/128. AQA June 2023 6.1: commonest error 6.5 (point moved right).",
     "Hinge 2: the exponent": "4-bit two's complement exponents run from −8 (1000) to 7 (0111). 1101 = −8 + 4 + 1 = −3.",
     "Hinge 3: storing −23.25": "June 2023 6.2 answer 10100011 0101. Method marks: 10111.01; 101000.11; exponent 5; mantissa. −23 then +0.25 gives 101001.01 = −22.75.",
     "Hinge 4: a negative mantissa": "1.0110000 = −0.625; × 2^2 = −2.5. Or 101.1 with place values −4, 2, 1, ½.",
     "Hinge 5: moving a negative point left": "1.0101 = −11/16; × 2^−4 = −11/256. Padding with 0s gives 0.00010101 = 21/256, the June 2025 12.4 error (there with a 6-bit exponent 111100).",
     "What if the exponent were unsigned": "With an unsigned exponent the point could only move right, so nothing below ½ (normalised) could be stored.",
     "Explain why: a signed exponent": "Credit: negative exponents move the point left / store small numbers close to zero.",
     "Explain why: where the sign is": "Credit: first mantissa bit 0 means positive; the exponent changes size, not sign. Value 5/64.",
     "Explain why: positive first": "Credit: fraction bits add positive amounts; −23 then .01 = −22.75; convert the whole value.",
     "Exam question: what I notice": "13.75 = 1101.11. Negative with a fraction, so the −23.25 trap applies.",
     "Exam question: my plan": "AQA method marks for conversions: positive fixed point, negative fixed point, exponent, mantissa (max 2 if the answer is wrong).",
     "Exam question: the finished answer": "10010010 0100 = −0.859375 × 16 = −13.75 (checked in the build).",
     "Your turn": "Mark points: 0101.011 (1); 1010.101 (1); 10101010 0011 (1). Checked in the build.",
     "Two answers side by side": "AQA June 2024 4.2: 2 marks for −9/512; 1 method mark for mantissa −0.5625 and exponent −5. B moved the point right.",
     "Bridge task: −9.5": "−9.5 = 1.0110100 0100, the worksheet's follow-up task. Checked in the build.",
     "Exit 1: a small positive": "0.101 × 2^−3 = 5/64. 5 means the point moved right; −5/64 means the exponent was read as the sign.",
     "Exit 2: storing a negative": "−6.75 = 1.0010100 0011. 1.0101100 0011 is −5.25: −6 written as 1010 then .11.",
     "Worksheet time": "Worksheet: Check (rules, exponents), Challenge (decoding, 13/128, ordering 6.75), Apply (−6.75, be the examiner on −23.25, beat the teacher, Term 1 fixed point link, C# decoder), Create (own −23.25-style question). Follow-ups are set on any 3+ mark answer that drops marks."}
    MIN = {t: STD_MIN.get(s["section"], 0) for s in S for t in [s["title"]]}
    MIN.update({"Floating point representation": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: −9.5": 6, "Exit 1: a small positive": 2, "Exit 2: storing a negative": 2, "Worksheet time": 7})
    finish("a12-t3-l07", "Floating point representation (Y12 P2 T3 L7)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l07) and do Two parts, then Decoding, while the class answers the hinge questions. Then join back in.",
           "20261205130700_board_deck_a12_t3_l07.sql", seed=77)

@deck
def a12_t3_l08():
    for a, b, v in [(("00011000", "0010"), ("01100000", "0000"), 0.75), (("11110100", "0000"), ("10100000", "1101"), "-3/32"), (("11000000", "0000"), ("10000000", "1111"), -0.5),
                    (("00101000", "0011"), ("01010000", "0010"), 2.5), (("00001100", "0101"), ("01100000", "0010"), 3), (("11101000", "0011"), ("10100000", "0001"), -1.5)]:
        fp_is(*a, v); fp_is(*b, v)
    fp_is("11010000", "1110", "-3/32"); fp_is("10100000", "0011", -6); fp_is("01010000", "1101", "5/64"); fp_is("10110000", "1110", -0.15625); fp_is("01100000", "0100", 12)
    fp_is("11100000", "1001", "-1/512"); fp_is("01010000", "0100", 10)
    S = []
    S.append({"section": "hinge", "title": "Normalising floating point", "mode": "display",
      "media": {"type": "text", "value": "Normalised: the first two mantissa bits differ.\nPositive 0.1…   Negative 1.0…\nShift left, take the shift off the exponent.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    M1 = ["Thinks a normalised negative mantissa starts 1.1", "Looks only at the sign bit", "Thinks leading 1s are always significant"]
    S.append(hinge("Hinge 1: spot the normalised one", "shapes", "Choose the normalised bit pattern.",
      [r_ok("Skip ahead to Hinge 2", "1.0110000. The first two bits differ."),
       r_mis(M1[0], "Reteach: 1.0 for negatives", "0.1 for positives makes 1.1 look like its partner. The rule is that the two bits differ, so a negative starts 1.0. In 1.1 the second 1 is a wasted copy of the sign, like the extra 1 in 1101 for −3.",
             tf("1.1010000 is a normalised mantissa.", 1)),
       r_mis(M1[1], "Reteach: two bits, never one", "The first bit gives the sign, so it feels like the bit that matters. Normalised is about the first two: 0.0110000 has a wasted 0 after the point.",
             tf("0.0101000 is a normalised mantissa.", 1)),
       r_mis(M1[2], "Reteach: sign extension", "Every 1 seems to add value. In two's complement, 11101 and 101 are both −3, so extra leading 1s carry nothing. 1.1110100 has two wasted 1s.",
             shapes("Choose the normalised bit pattern.", [F("10110000", "0001"), F("11011000", "0001"), F("00110000", "0001"), F("11110000", "0001")], mis=[None, M1[0], M1[1], M1[2]])),
       r_split("Full reteach: the two-bit test", "Cover everything except the first two mantissa bits. 01 or 10: normalised. 00 or 11: not. That is the whole test, and the exponent plays no part.",
             typed("Type the first two bits of a normalised negative mantissa.", ["10", "1.0", "1 0"], [(["11", "1.1"], M1[0])]))],
      "AQA June 2025 12.1: most students spotted the pattern that wasn't normalised.",
      options=[F("10110000", "0011"), F("11011000", "0011"), F("00110000", "0011"), F("11110100", "0011")], correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: the new exponent", "type", "Normalise " + F("00011000", "0010") + ". Type the new exponent in denary.",
      [r_ok("Skip ahead to Hinge 3", "0. Shifted left 2, so 2 − 2 = 0."),
       r_mis("Adds the shift to the exponent", "Reteach: shift left, exponent down", "The mantissa gets bigger, so the exponent seems to grow with it. But a bigger mantissa needs a smaller power of 2 to keep the same value. Shift left 2, take 2 off.",
             typed("Normalise " + F("00101000", "0011") + ". Type the new exponent in denary.", ["2"], [(["4"], "Adds the shift to the exponent")]), 20),
       r_mis("Counts the wrong number of places", "Reteach: count to the first 1", "Counting all the 0s, or counting the sign bit, feels thorough. Count only the 0s between the point and the first 1: 0.0011 has two.",
             typed("How many places does 0.0001100 shift to be normalised. Type a number.", ["3"], [(["4"], "Counts the wrong number of places")]), 20),
       r_split("Full reteach: decode both", "Shift and adjust, then prove it. 0.0011000 × 2^2 = 0.75 and 0.1100000 × 2^0 = 0.75. If the two values differ, the exponent is wrong.",
             typed("Normalise " + F("00001100", "0101") + ". Type the new exponent in denary.", ["2"], [(["8"], "Adds the shift to the exponent")]))],
      "Typed. A wrong exponent was one of the commonest errors in June 2024.",
      accept=["0", "0000"], wrong=[{"answers": ["4", "0100"], "misconception": "Adds the shift to the exponent"}, {"answers": ["1", "-1", "−1"], "misconception": "Counts the wrong number of places"}]))
    M3 = ["Adds the shift to the exponent", "Thinks a normalised negative mantissa starts 1.1", "Shifts the sign bit out and makes it positive"]
    S.append(hinge("Hinge 3: normalising a negative", "shapes", "Normalise " + F("11110100", "0000") + ".",
      [r_ok("Skip ahead to Hinge 4", "1.0100000 1101. Shift 3, exponent −3."),
       r_mis(M3[0], "Reteach: shift left, exponent down", "Shifting feels like making the number bigger, so the exponent goes up too. The value must stay the same: the mantissa doubled three times, so the exponent loses 3.",
             tf(F("10100000", "0011") + " has the same value as " + F("11110100", "0000") + ".", 1)),
       r_mis(M3[1], "Reteach: stop at 1.0", "Stopping at 1.1 matches the 0.1 pattern for positives. Keep shifting until the bits differ: 1.1010000 still has a wasted 1.",
             tf(F("11010000", "1110") + " is normalised.", 1)),
       r_mis(M3[2], "Reteach: the sign bit stays", "Shifting until a 0 comes first can feel the same as for positives. A negative mantissa must still start with 1. Stop when the pattern is 1.0.",
             shapes("Normalise " + F("11101000", "0011") + ".", [F("10100000", "0001"), F("10100000", "0101"), F("11010000", "0010"), F("01000000", "0000")], mis=[None, M3[0], M3[1], M3[2]])),
       r_split("Full reteach: decode both", "1.1110100 = −0.09375, × 1 = −3/32. 1.0100000 = −0.75, × 2^−3 = −3/32. Same value, so the normalised answer is right.",
             typed("Normalise " + F("11110100", "0000") + ". Type the new exponent in binary.", ["1101"], [(["0011"], M3[0]), (["1110"], M3[1])]))],
      "AQA June 2024 4.3 report: exponents and shift distances caused most lost marks.",
      options=[F("10100000", "1101"), F("10100000", "0011"), F("11010000", "1110"), F("01000000", "1101")], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: normalised −0.5", "type", "Type the normalised form of −0.5, mantissa then exponent.",
      [r_ok("Skip ahead to Hinge 5", "1.0000000 1111: −1 × 2^−1."),
       r_mis("Thinks a normalised negative mantissa starts 1.1", "Reteach: −0.5 is a trap", "1.1000000 is −0.5 with exponent 0, which feels like the obvious answer. It starts 1.1, so it isn't normalised. Shift once: 1.0000000 is −1, and the exponent drops to −1.",
             typed("Type the normalised form of −0.25, mantissa then exponent.", fpa("10000000", "1110"), [(fpa("11000000", "1111"), "Thinks a normalised negative mantissa starts 1.1")]), 20),
       r_split("Full reteach: −1 is a mantissa too", "The most negative mantissa, 1.0000000, is −1. So −0.5 = −1 × ½ = 1.0000000 with exponent −1. Any power of 2 that is negative works the same way.",
             typed("Type the normalised form of −2, mantissa then exponent.", fpa("10000000", "0001"), [(fpa("11000000", "0010"), "Thinks a normalised negative mantissa starts 1.1")]))],
      "Typed. Accept with or without the point, and with a space or comma.",
      accept=fpa("10000000", "1111"), wrong=[{"answers": fpa("11000000", "0000"), "misconception": "Thinks a normalised negative mantissa starts 1.1"}]))
    fp_is("10000000", "1110", -0.25); fp_is("10000000", "0001", -2)
    M5 = ["Thinks normalising removes the sign", "Confuses precision with range", "Thinks normalising makes values exact"]
    S.append(hinge("Hinge 5: why normalise", "shapes", "Choose a reason AQA accepts for normalising floating point values.",
      [r_ok("Skip ahead to Going Deeper", "Unique representation. Maximum precision was also accepted."),
       r_mis(M5[0], "Reteach: the sign survives", "Normalising removes leading digits, so it can sound like it removes the sign. A normalised negative mantissa starts 1.0 and is still negative.",
             tf("A normalised value can be negative.", 0)),
       r_mis(M5[1], "Reteach: precision, not range", "Bigger and more precise both sound like 'better'. Normalising frees mantissa bits for digits, which is precision. Range comes from the exponent bits, and normalising doesn't add any.",
             tf("Normalising gives more precision in the bits available.", 0)),
       r_mis(M5[2], "Reteach: rounding still happens", "More precision feels like no error. 0.1 still recurs in binary, so it is still rounded. Normalising makes the rounding as small as the bits allow.",
             tf("Normalised floating point can store 0.1 exactly.", 1)),
       r_split("Full reteach: two bit patterns, one value", "0.0011000 0010 and 0.1100000 0000 are both 0.75. A program comparing bits would call them different. Normalise everything and each value has one pattern, and every mantissa bit is a significant digit.",
             shapes("Choose a reason AQA accepts for normalising floating point values.", ["It maximises precision in the bits available", "It makes every stored number positive", "It gives the exponent a bigger range", "It removes rounding errors from values"], mis=[None, M5[0], M5[1], M5[2]]))],
      "AQA June 2025 12.3: about a quarter of students scored. Accepted: unique representation (simpler equality tests) or maximum precision.",
      options=["One bit pattern per value, so equality tests are simpler", "It makes every stored number a positive number", "It gives the exponent a much bigger range", "It removes every rounding error from the values"], correct=0, misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if the exponent runs out", "mode": "display",
      "media": {"type": "code", "value": "1.1100000 1001     (−1/512)\nshift left 2  →  1.0000000\nexponent −7 − 2 = −9\n4-bit exponents stop at −8\n\nIt can't be normalised: underflow."},
      "prompt": "Going beyond the prep: when normalising breaks.",
      "steps": ["The exponent would need to go below its minimum.", "This is the edge of the range: underflow, next lesson."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the exponent goes down", "Explain why shifting the mantissa left means the exponent must go down.",
      "each place left doubles the mantissa, so the exponent must drop by one per place (halving the value) to keep the stored value the same.",
      "Everyone types first. Show a strong and a weak answer without names."))
    S.append(explain("Explain why: zero", "Explain why zero has no normalised form.",
      "the mantissa is all 0s, so no amount of shifting produces 0.1 or 1.0; the first two bits are always the same.",
      "Push for 'the first two bits are always equal'."))
    S.append(explain("Explain why: more precision", "Explain how normalising gives more precision for the same number of bits.",
      "leading 0s or 1s carry no information; shifting them out lets every mantissa bit hold a significant digit, so more binary places of the value are kept.",
      "Link to Hinge 5. Credit an example with wasted bits."))
    Q4 = "Write the normalised floating point representation of −0.15625 using an 8-bit mantissa and a 4-bit exponent, both two's complement. Show your working. [3 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["Negative and below ½: the exponent will be negative.", "Two's complement first, then normalise.", "Rule out: a mantissa starting 1.1."],
      "script": "Think aloud. Say which features decide the sign of the exponent."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["1. +0.15625 in binary.", "2. Two's complement of the whole number.", "3. Shift left until 1.0, count the places.", "4. Exponent = −places; check by decoding."],
      "script": "Each step is a method mark if the answer goes wrong."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["+0.15625 = 0.00101 [1]", "−0.15625 = 1.11011 [1]", "Shift left 2: 1.011, exponent −2 = 1110 [1]", "Answer 1.0110000 1110. Check: −0.625 × ¼ = −0.15625"],
      "script": "One line per mark. Finish with the check."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "Write the normalised floating point representation of −0.09375 (8-bit mantissa, 4-bit exponent, two's complement). Show your working. [3 marks]"},
      "prompt": "Your turn. Positive first, then two's complement, then normalise.",
      "steps": ["Model answer: +0.09375 = 0.00011 [1]; −0.09375 = 1.11101 [1]; shift left 3 to 1.01, exponent −3: mantissa 10100000, exponent 1101 [1]."],
      "script": "Five minutes alone. Show one answer with a positive exponent, without a name, and ask which way the shift went."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "So that each number can only be\nstored one way, which makes it\neasier to test two numbers are equal."},
                "right": {"title": "Answer B", "value": "To make the numbers more accurate."}},
      "prompt": "Question: State one reason why floating point values are usually normalised. [1 mark] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer A scores more marks", "Answer B scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks 'more accurate' means more precise", "Thinks any reason about accuracy scores", "Thinks the reason has to mention bits"],
      "steps": ["Model answer: A scores 1: unique representation, simpler equality tests. B scores 0: too vague; 'maximises precision for the number of bits' would have scored."],
      "script": "Vote, then pairs for one minute, then cold call. AQA June 2025 12.3."})
    S.append({"section": "bridge", "title": "Bridge task: same value, two patterns", "mode": "display",
      "media": {"type": "text", "value": "One program stores 0.0001100 0101, another 0.1100000 0010.\nShow they hold the same value, normalise the first,\nand explain why a bit-by-bit comparison fails."},
      "steps": ["0.0001100 × 2^5 = 0.00011 × 32 = 3", "0.1100000 × 2^2 = 0.75 × 4 = 3", "Normalise the first: shift left 3, exponent 5 − 3 = 2: 0.1100000 0010", "The patterns were different, so comparing bits says 'not equal'", "Normalised, each value has one pattern: equal values, equal bits"],
      "script": "Same type as the worksheet's 3-mark question. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: normalise", "mode": "type", "prompt": "Normalise " + F("00101000", "0011") + ". Type the mantissa and exponent.",
      "accept": fpa("01010000", "0010"), "wrong": [{"answers": fpa("01010000", "0100"), "misconception": "Adds the shift to the exponent"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: wasted bits", "mode": "shapes", "prompt": "Choose the bit pattern with wasted bits in its mantissa.",
      "options": [F("11010000", "0011"), F("10110000", "0011"), F("01010000", "1101"), F("10000000", "1111")], "correct": 0,
      "misconceptions": [None, "Thinks a normalised negative mantissa starts 1.1", "Thinks a negative exponent means wasted bits", "Thinks −1 as a mantissa is never normalised"],
      "script": "On your own. If more than a fifth choose 1.0110000, start next lesson with Hinge 1's reteach."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Normalising floating point.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at −0.15625, the equality question and the C# normaliser. End the board when the lesson finishes."})
    INFO = {
     "Normalising floating point": "Spec 4.5.4.8: know why floating point numbers are normalised and normalise un-normalised numbers with positive or negative mantissas.",
     "Hinge 1: spot the normalised one": "Normalised: first two mantissa bits differ (01 or 10). 1.1 and 0.0 are not.",
     "Hinge 2: the new exponent": "0.0011000 0010: shift 2, exponent 2 − 2 = 0. Value 0.75 before and after.",
     "Hinge 3: normalising a negative": "1.1110100 0000 → 1.0100000 1101 (−3/32). 1.1010000 1110 is the same value but still not normalised.",
     "Hinge 4: normalised −0.5": "−0.5 = 1.0000000 × 2^−1. 1.1000000 0000 has the right value but isn't normalised.",
     "Hinge 5: why normalise": "AQA June 2025 12.3 mark: unique representation so equality testing is simpler, or maximises precision for the bits available.",
     "What if the exponent runs out": "1.1100000 1001 = −1/512 needs exponent −9 when normalised; 4 bits stop at −8. Lesson 10 covers underflow.",
     "Explain why: the exponent goes down": "Credit: shifting left doubles the mantissa per place; the exponent falls by the same number of places to keep the value.",
     "Explain why: zero": "Credit: an all-zero mantissa always starts 0.0; there is no 1 to shift up.",
     "Explain why: more precision": "Credit: wasted leading bits removed; every bit becomes a significant digit.",
     "Exam question: what I notice": "−0.15625 = −5/32. Below ½ in size, so a negative exponent.",
     "Exam question: my plan": "Method marks as for AQA conversions: positive fixed point, negative fixed point, exponent, mantissa.",
     "Exam question: the finished answer": "1.0110000 1110 = −0.625 × ¼ = −0.15625 (checked in the build).",
     "Your turn": "−0.09375 = −3/32 → 1.0100000 1101 (checked in the build). Mark points: 0.00011 (1); 1.11101 (1); answer (1).",
     "Two answers side by side": "A: 1 mark (unique representation, equality). B: 0 ('more accurate' is not enough).",
     "Bridge task: same value, two patterns": "Both are 3. Mirrors the worksheet's 3-mark equality question.",
     "Exit 1: normalise": "0.0101000 0011 → 0.1010000 0010 (2.5). 0.1010000 0100 is 10: the exponent was increased.",
     "Exit 2: wasted bits": "1.1010000 has a wasted 1. 1.0000000 1111 is −0.5, correctly normalised.",
     "Worksheet time": "Worksheet: Check (rules, matching, reasons, sort), Challenge (normalise, exponent, reasons, 0.15625 and −0.15625), Apply (equality, be the examiner, beat the teacher, Term 1 sign extension link, C# normaliser), Create (own card sort)."}
    MIN = {t: STD_MIN.get(s["section"], 0) for s in S for t in [s["title"]]}
    MIN.update({"Normalising floating point": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: same value, two patterns": 6, "Exit 1: normalise": 2, "Exit 2: wasted bits": 2, "Worksheet time": 7})
    finish("a12-t3-l08", "Normalising floating point (Y12 P2 T3 L8)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l08) and do Spot it, then Normalise it, while the class answers the hinge questions. Then join back in.",
           "20261205130800_board_deck_a12_t3_l08.sql", seed=88)

@deck
def a12_t3_l09():
    X = fp_extremes(8, 4); assert (X["max"], X["mostneg"], X["minpos"]) == (127, -128, Fr(1, 512))
    assert fp_extremes(10, 6)["mostneg"] == -2 ** 31 and fp_extremes(6, 6)["mostneg"] == -2 ** 31 and fp_extremes(10, 2)["max"] == Fr(511, 256)
    assert fp_extremes(8, 5)["mostneg"] == -2 ** 15 and fp_extremes(8, 3)["max"] == Fr(127, 16)
    fp_closest(Fr(817, 64), "01100110", "0100"); fp_closest(3.3, "01101010", "0010"); fp_is("01100111", "0100", 12.875); fp_is("01101001", "0010", "105/32")
    fp_is("01111111", "0111", 127); fp_is("01000000", "0111", 64); fp_is("01000001", "0111", 65); fp_is("01000000", "0000", 0.5); fp_is("01000001", "0000", Fr(65, 128))
    S = []
    S.append({"section": "hinge", "title": "Range, precision and rounding", "mode": "display",
      "media": {"type": "text", "value": "Mantissa bits → precision.\nExponent bits → range.\nToo many digits → store the closest value.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    S.append(hinge("Hinge 1: the largest value", "type", "8-bit mantissa, 4-bit exponent. Type the largest value that can be stored.",
      [r_ok("Skip ahead to Hinge 2", "127: 0.1111111 × 2^7."),
       r_mis("Takes the largest mantissa as 1", "Reteach: just under 1", "Seven 1s after the point feel like 1, so the answer looks like 128. 0.1111111 is 1 − 1/128, so the value is 128 − 1 = 127.",
             typed("8-bit mantissa, 3-bit exponent. Type the largest value as a fraction or decimal.", ["127/16", "7.9375"], [(["8"], "Takes the largest mantissa as 1")]), 20),
       r_mis("Ignores the exponent", "Reteach: biggest of both", "0.9921875 is the biggest mantissa, correctly found. The largest value also uses the biggest exponent, 0111 = 7.",
             tf("The largest value uses the largest mantissa and the largest exponent.", 0), 20),
       r_split("Full reteach: push both to the limit", "Biggest positive mantissa: 0.1111111. Biggest exponent: 0111 = 7. Move the point 7 right: 01111111 = 127.",
             typed("8-bit mantissa, 3-bit exponent. Type the largest exponent in denary.", ["3"], [(["7"], "Reads the exponent as unsigned")]))],
      "Typed. 128 is the usual wrong answer.",
      accept=["127"], wrong=[{"answers": ["128"], "misconception": "Takes the largest mantissa as 1"}, {"answers": ["0.9921875", "127/128"], "misconception": "Ignores the exponent"}]))
    M2 = ["Uses the most negative exponent", "Takes the largest 6-bit exponent as 32", "Uses the mantissa length as the exponent"]
    S.append(hinge("Hinge 2: the most negative value", "shapes", "10-bit mantissa, 6-bit exponent. Choose the most negative value it can store.",
      [r_ok("Skip ahead to Hinge 3", "−2^31. Just under half got this in June 2024."),
       r_mis(M2[0], "Reteach: negative number, positive exponent", "Most negative sounds like it needs the most negative of everything. A negative exponent makes a number tiny. −1 × 2^−32 is almost zero. The biggest exponent makes it as large as possible in size.",
             tf("−1 × 2^−8 is the most negative value in an 8-bit/4-bit system.", 1)),
       r_mis(M2[1], "Reteach: two's complement limits", "6 bits gives 64 patterns, so 32 feels like the top. In two's complement 6 bits run from −32 to 31.",
             typed("Type the largest 6-bit two's complement exponent.", ["31"], [(["32", "63"], M2[1])])),
       r_mis(M2[2], "Reteach: the mantissa is −1", "The 10-bit mantissa feels like it should appear. Its most negative value, 1.000000000, is −1 whatever its length. Only the exponent sets the size.",
             shapes("6-bit mantissa, 6-bit exponent. Choose the most negative value.", ["−2^31", "−2^−32", "−2^32", "−2^5"], mis=[None, M2[0], M2[1], M2[2]])),
       r_split("Full reteach: −1 × 2^max", "Fresh example: 8-bit mantissa, 5-bit exponent. Mantissa −1. Largest exponent 01111 = 15. Most negative value −1 × 2^15 = −32 768.",
             typed("8-bit mantissa, 5-bit exponent. Type the most negative value.", ["-32768", "−32768", "-32 768", "−32 768", "-2^15", "−2^15"], [(["-2^-16", "−2^−16"], M2[0])]))],
      "AQA June 2024 4.5: −2 147 483 648. Method mark: mantissa 1.000000000 and exponent 011111.",
      options=["−2^31", "−2^−32", "−2^32", "−2^9"], correct=0, misconceptions=[None] + M2))
    M3 = ["Ignores the fixed total of bits", "Mixes up range and precision", "Thinks a larger exponent value means more precision"]
    S.append(hinge("Hinge 3: more precise, same bits", "shapes", "Choose the change that makes an 8-bit/4-bit system more precise while the total stays 12 bits.",
      [r_ok("Skip ahead to Hinge 4", "Move a bit from the exponent to the mantissa. An implied bit also scored in June 2023."),
       r_mis(M3[0], "Reteach: the total is fixed", "More mantissa bits is the right idea, so 'add one' feels enough. AQA said not enough: the bit has to come from somewhere, and only the exponent has any.",
             tf("Adding a bit to the mantissa keeps the total at 12 bits.", 1)),
       r_mis(M3[1], "Reteach: which part does which job", "Both changes move a bit, so they look alike. The mantissa holds the digits: more digits, more precision. The exponent sets how far the point moves: that is range.",
             tf("More mantissa bits give more precision.", 0)),
       r_mis(M3[2], "Reteach: the exponent sets the size", "A bigger exponent feels like a bigger, better number. It moves the point further, which spreads the same mantissa digits over a larger value. Precision only comes from more mantissa bits.",
             tf("More exponent bits give more range.", 0)),
       r_split("Full reteach: 8/4 against 10/2", "Same 12 bits. 8/4: 7 binary places, largest 127. 10/2: 9 binary places, largest just under 2. Bits moved to the mantissa buy precision and cost range.",
             shapes("Choose the split with the most precision.", ["10-bit mantissa, 2-bit exponent", "6-bit mantissa, 6-bit exponent", "8-bit mantissa, 4-bit exponent", "4-bit mantissa, 8-bit exponent"], mis=[None, M3[1], "Thinks the usual 8/4 split is the most precise", M3[2]]))],
      "AQA June 2023 6.4. 'Add more bits to the mantissa' and 'make the mantissa larger and the exponent smaller' were marked not enough.",
      options=["Move a bit from the exponent to the mantissa", "Add one more bit to the end of the mantissa", "Move a bit from the mantissa to the exponent", "Store a larger exponent value in the 4 bits"], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: the closest value", "type", "Type the closest normalised representation of 12.765625, mantissa then exponent.",
      [r_ok("Skip ahead to Hinge 5", "0.1100110 0100 = 12.75."),
       r_mis("Rounds up without comparing", "Reteach: compare both neighbours", "The extra bits 001 feel like 'something left over', so rounding up seems fair. 12.765625 is 0.015625 above 12.75 and 0.109375 below 12.875. The lower one is closer.",
             typed("Type the closest normalised representation of 3.3, mantissa then exponent.", fpa("01101010", "0010"), [(fpa("01101001", "0010"), "Truncates instead of finding the closest value")]), 20),
       r_mis("Gets the exponent one too small", "Reteach: count the digits", "Counting the shift is easy to get off by one. 1100.110001 has 4 digits before the point, so the point moves 4: exponent 0100.",
             tf("12.765625 needs exponent 4 when normalised.", 0), 20),
       r_split("Full reteach: four steps", "1100.110001 in full. Normalise: 0.1100110001 × 2^4. Only 7 bits fit: 0.1100110 or 0.1100111. Decode both: 12.75 and 12.875. 12.75 is closer.",
             shapes("Choose the closest value to 12.765625 that the system can store.", ["12.75", "12.875", "12.5", "12.765625"], mis=[None, "Rounds up without comparing", "Drops too many bits", "Thinks every value fits exactly"]))],
      "Typed. AQA June 2024 4.3, then 4.4 (3 more bits for an exact value).",
      accept=fpa("01100110", "0100"), wrong=[{"answers": fpa("01100111", "0100"), "misconception": "Rounds up without comparing"}, {"answers": fpa("01100110", "0011"), "misconception": "Gets the exponent one too small"}]))
    M5 = ["Thinks fixed point has the bigger range", "Thinks floating point is always more precise", "Mixes up the two formats"]
    S.append(hinge("Hinge 5: fixed or floating", "shapes", "In the same number of bits, choose the true statement.",
      [r_ok("Skip ahead to Going Deeper", "Fixed point is usually faster. AQA June 2024 4.1."),
       r_mis(M5[0], "Reteach: the exponent buys range", "Fixed point numbers look big and plain, so they feel roomy. Floating point's exponent moves the point far in both directions, so it covers a much bigger range.",
             tf("Floating point has a bigger range than fixed point in the same bits.", 0)),
       r_mis(M5[1], "Reteach: precision is shared out", "Floating point sounds more advanced. But some of its bits go to the exponent, so fixed point can store some values with more binary places.",
             tf("Fixed point can store some values more precisely than floating point.", 0)),
       r_mis(M5[2], "Reteach: names to formats", "Both formats store fractions, so the terms blur. Mantissa and exponent belong to floating point. Fixed point is one two's complement number with the point in a fixed place.",
             tf("Fixed point uses a mantissa and an exponent.", 1)),
       r_split("Full reteach: speed, range, precision", "Fixed point: one number, so arithmetic is quick, and all bits can be digits. Floating point: two parts to handle, slower, but the exponent gives a huge range and values near zero.",
             shapes("In the same number of bits, choose the true statement.", ["Floating point can store values closer to zero", "Fixed point has the bigger range of values", "Floating point arithmetic is usually quicker", "Fixed point stores a mantissa and exponent"], mis=[None, M5[0], "Thinks floating point is quicker", M5[2]]))],
      "AQA June 2024 4.1: true statements A (fixed faster), D (fixed sometimes more precise), E (floating bigger range).",
      options=["Fixed point arithmetic is usually quicker", "Fixed point has the bigger range of values", "Floating point is always the more precise", "Fixed point stores a mantissa and exponent"], correct=0, misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if the numbers get big", "mode": "display",
      "media": {"type": "code", "value": "8-bit mantissa, 4-bit exponent\nnear 0.5:   0.5, 0.5078125 …     gap 1/128\nnear 64:    64, 65, 66 …          gap 1\n\nSame 7 binary places. The gap grows\nwith the exponent."},
      "prompt": "Going beyond the prep: precision is relative.",
      "steps": ["Every value has 7 significant binary places after the leading digit.", "So the gap between neighbours doubles each time the exponent goes up by 1."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: the gap grows", "Explain why the gap between neighbouring values is 1 near 64 but 1/128 near 0.5.",
      "the mantissa always has 7 bits after the point; near 64 the exponent is 7, so the smallest mantissa step 1/128 is multiplied by 2^7 = 128, giving 1; near 0.5 the exponent is 0.",
      "Everyone types first. Show a strong and a weak answer without names."))
    S.append(explain("Explain why: 0.1", "Explain why 0.1 can never be stored exactly, however many bits are used.",
      "0.1 is not a sum of halves, quarters, eighths and so on; in binary it recurs (0.000110011…), so any finite number of bits cuts it off and the closest value is stored.",
      "Link to the prep. Credit 'recurring' with a reason."))
    S.append(explain("Explain why: jitter", "A game stores positions as floating point. Explain why objects far from the centre of the world move in jerky steps.",
      "far from the centre the values are large, so the exponent is large and the gap between storable values is big; small movements round to the same value or jump to the next one.",
      "Link to the gap slide. Push for 'exponent' and 'gap'."))
    Q4 = "The decimal number 12.765625 cannot be represented exactly in this floating point system (8-bit mantissa, 4-bit exponent, two's complement). Write the closest possible normalised representation. Show your working. [3 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["Can't be represented exactly: rounding to the closest value.", "Between 8 and 16: exponent 4.", "Rule out: chopping the extra bits without checking the value above."],
      "script": "Think aloud. Point at 'closest possible' and say what it demands."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["1. Full fixed point binary.", "2. Normalise and count the shift.", "3. Write the two 7-bit neighbours.", "4. Decode both, pick the closer."],
      "script": "Each step is a method mark if the answer goes wrong."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["12.765625 = 1100.110001 [1]", "Rounded to 7 bits after normalising: 1100.110 (12.75 is closer than 12.875) [1]", "Mantissa 0.1100110, exponent 4 = 0100 [1]", "Answer 0.1100110 0100"],
      "script": "One line per mark. Show the comparison of the two neighbours."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "3.3 cannot be represented exactly (8-bit mantissa, 4-bit exponent, two's complement). Write the closest possible normalised representation. Show your working. [3 marks]"},
      "prompt": "Your turn. Full binary, normalise, two neighbours, pick the closer.",
      "steps": ["Model answer: 3.3 = 11.0100110011… [1]; neighbours 0.1101001 (3.28125) and 0.1101010 (3.3125); 3.3125 is closer [1]; mantissa 01101010, exponent 0010 [1]."],
      "script": "Five minutes alone. Show one answer that truncated to 3.28125, without a name, and ask what was skipped."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "Take a bit from the exponent and\nuse it in the mantissa."},
                "right": {"title": "Answer B", "value": "Add more bits to the mantissa so\nthere are more binary places."}},
      "prompt": "Question: Explain how the system could be changed to represent numbers more precisely, without changing the total number of bits. [1 mark] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer A scores more marks", "Answer B scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Ignores the fixed total of bits", "Thinks any mention of the mantissa scores", "Thinks precision needs a new format"],
      "steps": ["Model answer: A scores 1. B scores 0: adding bits changes the total, which the question rules out (AQA June 2023 6.4)."],
      "script": "Vote, then pairs for one minute, then cold call."})
    S.append({"section": "bridge", "title": "Bridge task: two splits of 12 bits", "mode": "display",
      "media": {"type": "text", "value": "Compare an 8-bit mantissa with a 4-bit exponent and a\n10-bit mantissa with a 2-bit exponent, using the largest\nvalue and the smallest positive value of each."},
      "steps": ["8/4: exponents −8 to 7; largest 0.1111111 × 2^7 = 127", "8/4: smallest positive 0.1 × 2^−8 = 1/512", "10/2: exponents −2 to 1; largest 0.111111111 × 2 = 511/256, just under 2", "10/2: smallest positive 0.1 × 2^−2 = 1/8", "10/2 has 9 binary places, so more precision, but far less range"],
      "script": "Same type as the worksheet's 3-mark comparison. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: most negative", "mode": "type", "prompt": "8-bit mantissa, 4-bit exponent. Type the most negative value that can be stored.",
      "accept": ["-128", "−128", "-2^7", "−2^7"], "wrong": [{"answers": ["-1/256", "−1/256", "-2^-8", "−2^−8"], "misconception": "Uses the most negative exponent"}, {"answers": ["-127", "−127"], "misconception": "Mirrors the largest value"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: smallest positive", "mode": "shapes", "prompt": "8-bit mantissa, 4-bit exponent. Choose the smallest positive normalised value.",
      "options": ["1/512", "1/256", "1/128", "1/32768"], "correct": 0,
      "misconceptions": [None, "Takes −7 as the most negative 4-bit exponent", "Uses the smallest mantissa place value alone", "Uses an un-normalised mantissa"],
      "script": "On your own. If more than a fifth choose 1/32768, revisit normalisation next lesson."})
    assert Fr(1, 2) * Fr(1, 128) == Fr(1, 256) and Fr(1, 128) * Fr(1, 256) == Fr(1, 32768)
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Range, precision and rounding.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at 12.765625, the examiner task on −2^31 and the C# range finder. End the board when the lesson finishes."})
    INFO = {
     "Range, precision and rounding": "Spec 4.5.4.5 rounding errors and 4.5.4.7 range and precision: compare fixed and floating point for range, precision and speed.",
     "Hinge 1: the largest value": "0.1111111 × 2^7 = 127 (checked in the build).",
     "Hinge 2: the most negative value": "AQA June 2024 4.5: −2^31. Mantissa 1.000000000 (−1), exponent 011111 (31).",
     "Hinge 3: more precise, same bits": "AQA June 2023 6.4 accepted: move bits from exponent to mantissa, or use an implied bit. NE: add more bits to the mantissa.",
     "Hinge 4: the closest value": "12.765625 = 1100.110001 → 0.1100110 0100 = 12.75 (12.875 is further). 4.4: 3 more mantissa bits for an exact value.",
     "Hinge 5: fixed or floating": "June 2024 4.1: A, D and E true. B (fixed uses mantissa/exponent) and C (fixed closer to zero) false.",
     "What if the numbers get big": "Gap = 2^(exponent − 7) with an 8-bit mantissa: 1/128 at exponent 0, 1 at exponent 7 (checked in the build).",
     "Explain why: the gap grows": "Credit: fixed number of mantissa bits; the exponent scales the smallest step.",
     "Explain why: 0.1": "Credit: recurs in binary / not a finite sum of powers of ½.",
     "Explain why: jitter": "Credit: large exponent, large gap between representable values, small movements rounded.",
     "Exam question: what I notice": "AQA June 2024 4.3.",
     "Exam question: my plan": "Method marks: 1100.110001; rounded 1100.110; mantissa 0.1100110; exponent 4.",
     "Exam question: the finished answer": "0.1100110 0100 = 12.75 (checked in the build).",
     "Your turn": "3.3 → 0.1101010 0010 = 3.3125; truncation gives 3.28125 (both checked in the build).",
     "Two answers side by side": "A: 1 mark. B: 0 (NE in the June 2023 mark scheme).",
     "Bridge task: two splits of 12 bits": "8/4: 127 and 1/512. 10/2: 511/256 and 1/8 (checked in the build). Mirrors the worksheet's 3-mark comparison.",
     "Exit 1: most negative": "−1 × 2^7 = −128.",
     "Exit 2: smallest positive": "0.1 × 2^−8 = 1/512. 1/256 uses −7; 1/32768 uses 0.0000001, which isn't normalised.",
     "Worksheet time": "Worksheet: Check (rules, limits, June 2023 6.4), Challenge (9/3 largest, 8/5 most negative, closest to 0.1 and 12.765625, extra bits), Apply (8/4 v 10/2, be the examiner on 4.5, beat the teacher on fixed v floating, Term 1 link, C# range finder), Create (16-bit weather format)."}
    MIN = {t: STD_MIN.get(s["section"], 0) for s in S for t in [s["title"]]}
    MIN.update({"Range, precision and rounding": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: two splits of 12 bits": 6, "Exit 1: most negative": 2, "Exit 2: smallest positive": 2, "Worksheet time": 7})
    finish("a12-t3-l09", "Range, precision and rounding (Y12 P2 T3 L9)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l09) and do Range, then Rounding, while the class answers the hinge questions. Then join back in.",
           "20261205130900_board_deck_a12_t3_l09.sql", seed=99)

@deck
def a12_t3_l10():
    assert fp_closest(43057152, "01010010", "011010", 8, 6) == 42991616 and fp_is("01010010", "011001", 21495808) and fp_is("01010011", "011010", 43515904)
    assert fp_closest(5000, "01001110", "001101", 8, 6) == 4992 and f"{float(Fr(8, 5000) * 100):.2f}" == "0.16"
    assert f"{float(Fr(65536, 43057152) * 100):.4f}" == "0.1522" and f"{float(Fr(1, 2) / Fr(2001, 2) * 100):.2f}" == "0.05"
    R22 = (Fr("0.2265625") - Fr("0.22558594")) / Fr("0.22558594") * 100; assert f"{float(R22):.2f}" == "0.43"
    assert fp_closest(0.1, "01100110", "1101") == Fr(51, 512) and 10 * Fr(51, 512) == Fr(255, 256)
    S = []
    S.append({"section": "hinge", "title": "Floating point errors", "mode": "display",
      "media": {"type": "text", "value": "Absolute error = |true − stored|\nRelative error = absolute ÷ |true|  (× 100 for %)\nOverflow: too big.  Underflow: too close to 0.\n\nJoin at abity.co.uk/board"},
      "script": "Join at abity.co.uk/board. You did the prep, so five quick questions first. Answer on your own, then tap how sure you are."})
    M1 = ["Mixes up overflow and underflow", "Confuses overflow with stack overflow", "Thinks every lost value is a rounding error"]
    S.append(hinge("Hinge 1: name the error", "shapes", "A result is so close to zero that zero is stored. Name the error.",
      [r_ok("Skip ahead to Hinge 2", "Underflow. Most students couldn't name all three in June 2023."),
       r_mis(M1[0], "Reteach: over the top, under the bottom", "Both words describe running out of room, so they swap easily. Overflow: too large for the bits. Underflow: too close to zero, below the smallest value, so zero is stored.",
             tf("A result too large for the available bits is underflow.", 1)),
       r_mis(M1[1], "Reteach: a number, not a stack", "Stack overflow is the overflow most people have heard of. It means a full stack. AQA rejected it in June 2023: the question is about a number too large for its bits.",
             tf("Stack overflow is an accepted name for a number too large for its bits.", 1)),
       r_mis(M1[2], "Reteach: three different errors", "The value is lost, which sounds like rounding. Rounding is when the closest value is stored. Here the value is too small for any normalised pattern, so zero is stored: underflow.",
             typed("A value is converted to floating point and can't be represented exactly. Type the name of the error.", ["rounding", "rounding error", "truncation", "truncation error", "a rounding error"], [(["underflow", "overflow"], M1[2])])),
       r_split("Full reteach: the number line", "Picture 8-bit/4-bit on a number line. Above 127: overflow. Between 0 and 1/512: underflow, stored as 0. In between, values that don't fit exactly: rounding.",
             shapes("A result is too large for the available bits. Name the error.", ["Overflow", "Underflow", "Stack overflow", "Rounding error"], mis=[None, M1[0], M1[1], M1[2]]))],
      "AQA June 2023 6.3: underflow, overflow (reject stack overflow), rounding (accept truncation).",
      options=["Underflow", "Overflow", "Stack overflow", "Rounding error"], correct=0, misconceptions=[None] + M1))
    S.append(hinge("Hinge 2: relative error", "type", "1000.5 is stored as 1000. Type the relative error as a percentage, to 2 decimal places.",
      [r_ok("Skip ahead to Hinge 3", "0.05%. 0.5 ÷ 1000.5 × 100."),
       r_mis("Leaves the relative error as a fraction", "Reteach: read the last line", "0.0005 is a correct relative error, so it feels finished. The question asked for a percentage: × 100.",
             typed("2.5 is stored as 2. Type the relative error as a percentage.", ["20", "20%"], [(["0.2"], "Leaves the relative error as a fraction")]), 20),
       r_mis("Gives the absolute error", "Reteach: divide by the true value", "0.5 is the first number you work out, so it can feel like the answer. Relative error divides it by the true value: 0.5 ÷ 1000.5.",
             typed("2.5 is stored as 2. Type the absolute error.", ["0.5"], [(["20", "20%"], "Gives the relative error for the absolute")]), 20),
       r_split("Full reteach: three steps", "Absolute: 1000.5 − 1000 = 0.5. Divide by the true value: 0.5 ÷ 1000.5 = 0.0005. × 100: 0.05%. Always in that order.",
             typed("100.5 is stored as 100. Type the relative error as a percentage, to 2 decimal places.", ["0.50", "0.5", "0.50%", "0.5%"], [(["0.005"], "Leaves the relative error as a fraction")]))],
      "Typed. Accept 0.05 or 0.05%.",
      accept=["0.05", "0.05%", "0.050", "0.05 %"], wrong=[{"answers": ["0.0005"], "misconception": "Leaves the relative error as a fraction"}, {"answers": ["0.5", "0.5%"], "misconception": "Gives the absolute error"}]))
    assert f"{float(Fr(1, 2) / Fr(201, 2) * 100):.2f}" == "0.50"
    M3 = ["Thinks bigger numbers have bigger relative errors", "Thinks equal absolute errors give equal relative errors", "Divides the true value by the error"]
    S.append(hinge("Hinge 3: which error matters more", "shapes", "Each value is stored 0.5 away from its true value. Choose the one with the largest relative error.",
      [r_ok("Skip ahead to Hinge 4", "2.5 stored as 2: 20%."),
       r_mis(M3[0], "Reteach: compare with the size", "A big number feels like it carries a big error. The relative error divides by the true value, so the same 0.5 is tiny next to 1000.5 and huge next to 2.5.",
             tf("An error of 0.5 is a larger relative error for 1000.5 than for 2.5.", 1)),
       r_mis(M3[1], "Reteach: same gap, different size", "Same absolute error sounds like same error. Relative error compares the gap with the number: 0.5 out of 2.5 is a fifth; 0.5 out of 1000.5 is one two-thousandth.",
             tf("Equal absolute errors always give equal relative errors.", 1)),
       r_mis(M3[2], "Reteach: error on top", "Dividing the bigger number by the smaller one is the habit. The error goes on top: error ÷ true value.",
             typed("2.5 is stored as 2. Type the relative error as a fraction or decimal.", ["0.2", "1/5"], [(["5"], M3[2])])),
       r_split("Full reteach: work all three", "2.5 → 2: 0.5 ÷ 2.5 = 20%. 10.5 → 10: about 4.8%. 1000.5 → 1000: 0.05%. Same absolute error, and the smallest number suffers most.",
             shapes("Each is stored 1 away from its true value. Choose the largest relative error.", ["5 stored as 4", "500 stored as 499", "All of them are equal", "50 stored as 49"], mis=[None, M3[0], M3[1], M3[2]]))],
      "Spec 4.5.4.6: compare absolute and relative errors for large and small numbers and numbers close to one.",
      options=["2.5 stored as 2", "1000.5 stored as 1000", "All three are the same", "10.5 stored as 10"], correct=0, misconceptions=[None] + M3))
    S.append(hinge("Hinge 4: a large exponent", "type", "43 057 152 has 26 binary digits. Type the exponent, in denary, for its normalised form.",
      [r_ok("Skip ahead to Hinge 5", "26. The point moves past all 26 digits."),
       r_mis("Gets the exponent one too small", "Reteach: the point moves past every digit", "25 comes from counting the digits after the first one, like a power of 2. Normalised form puts the point in front of every digit: 0.1010010001… × 2^26.",
             typed("1000 is 1111101000 in binary. Type the exponent for its normalised form.", ["10"], [(["9"], "Gets the exponent one too small")]), 20),
       r_split("Full reteach: a small example first", "6 is 110: 3 digits. Normalised it is 0.11 × 2^3 = 6. So the exponent equals the number of digits. 26 digits: exponent 26 = 011010.",
             typed("13 is 1101 in binary. Type the exponent for its normalised form.", ["4"], [(["3"], "Gets the exponent one too small")]))],
      "Typed. AQA June 2025 12.5: 25 instead of 26 was the commonest mistake.",
      accept=["26", "011010", "11010"], wrong=[{"answers": ["25", "011001"], "misconception": "Gets the exponent one too small"}]))
    M5 = ["Rounds up without comparing", "Gets the exponent one too small", "Writes the exponent as a negative number"]
    S.append(hinge("Hinge 5: the June 2025 answer", "shapes", "8-bit mantissa, 6-bit exponent. Choose the closest normalised representation of 43 057 152.",
      [r_ok("Skip ahead to Going Deeper", "0.1010010 011010 = 42 991 616."),
       r_mis(M5[0], "Reteach: compare both neighbours", "The bits after the 7th are 001…, which can feel like 'round up'. The value below is 65 536 away; the value above is 458 752 away. Round down.",
             tf("43 515 904 is closer to 43 057 152 than 42 991 616 is.", 1)),
       r_mis(M5[1], "Reteach: count every digit", "Counting from the first 1 as 2^0 gives 25. Normalised form puts the point before all 26 digits. Exponent 25 halves the value to 21 495 808.",
             tf(F("01010010", "011001") + " stores 42 991 616.", 1)),
       r_mis(M5[2], "Reteach: big numbers, positive exponents", "Two's complement makes every part feel like it might be negative. The point moves left 26 places to normalise a big number, so the exponent is +26.",
             tf("Normalising a number above 1 gives a positive exponent.", 0)),
       r_split("Full reteach: the three powers", "43 057 152 = 2^25 + 2^23 + 2^20 + 2^16. Seven bits after the point keep 2^25, 2^23 and 2^20: 42 991 616. Point moved 26 places: 011010.",
             shapes("8-bit mantissa, 6-bit exponent. Choose the closest normalised representation of 5000.", [F("01001110", "001101"), F("01001111", "001101"), F("01001110", "001100"), F("01001110", "110011")], mis=[None, M5[0], M5[1], M5[2]]))],
      "AQA June 2025 12.5. Method marks: the binary; 2^25, 2^23, 2^20 or 42 991 616; exponent 26; the mantissa.",
      options=[F("01010010", "011010"), F("01010011", "011010"), F("01010010", "011001"), F("01010010", "100110")], correct=0, misconceptions=[None] + M5))
    S.append({"section": "deeper", "title": "What if errors add up", "mode": "display",
      "media": {"type": "code", "value": "0.1 is stored as 51/512 = 0.099609375\nAdd it ten times: 0.99609375\nTrue answer:      1\nAbsolute error:    0.00390625\n\nEach error is tiny. Repeated, they grow."},
      "prompt": "Going beyond the prep: errors accumulate.",
      "steps": ["Every addition carries the rounding error forward.", "A loop of a million additions can drift a long way."],
      "script": "Going beyond the prep. Reveal the steps, then everyone types an answer to the next three."})
    S.append(explain("Explain why: errors accumulate", "Explain why adding 0.1 ten times in floating point can give a total slightly different from 1.",
      "0.1 can't be stored exactly, so each stored 0.1 is slightly wrong; adding it ten times adds the error ten times, and the total is off by ten small errors.",
      "Everyone types first. Show a strong and a weak answer without names."))
    S.append(explain("Explain why: relative error", "Explain why relative error is more useful than absolute error when comparing the accuracy of a tiny measurement and a huge one.",
      "relative error compares the error with the size of the value, so it shows whether the error matters for that number; the same absolute error can be negligible for a huge value and enormous for a tiny one.",
      "Link to Hinge 3."))
    S.append(explain("Explain why: underflow hurts", "A program divides by a value that has underflowed. Explain what goes wrong.",
      "underflow stores the tiny value as 0, so the program divides by zero: an error, or an infinite or meaningless result, even though the true value wasn't zero.",
      "Credit any sensible consequence of storing 0."))
    Q4 = "Using an 8-bit mantissa and a 6-bit exponent, both two's complement, write the closest possible normalised floating point representation of 43 057 152. Show your working. [3 marks]"
    S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["A 6-bit exponent, not 4: exponents up to 31.", "Closest possible: compare two neighbours.", "Rule out: exponent 25."],
      "script": "Think aloud. Say what changes with a 6-bit exponent."})
    S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["1. Binary, in groups of four.", "2. Count the digits: that is the exponent.", "3. Keep 7 bits after the point; check the value above.", "4. Exponent to 6-bit binary."],
      "script": "Each step is a method mark if the answer goes wrong."})
    S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display", "media": {"type": "text", "value": Q4},
      "steps": ["43 057 152 = 10 1001 0001 0000 0000 0000 0000 [1]", "Closest value 2^25 + 2^23 + 2^20 = 42 991 616 (the next value up, 43 515 904, is further) [1]", "Exponent 26 = 011010 [1]", "Answer 0.1010010 011010"],
      "script": "One line per mark. Then 12.6: relative error 65 536 ÷ 43 057 152 × 100 = 0.1522%."})
    S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
      "media": {"type": "text", "value": "(a) Using an 8-bit mantissa and a 6-bit exponent (two's complement), write the closest normalised representation of 5000. [3 marks]\n(b) Calculate the relative error as a percentage to 2 decimal places. [1 mark]"},
      "prompt": "Your turn. Count digits, keep 7 bits, compare neighbours, then the error.",
      "steps": ["Model answer: (a) 5000 = 1 0011 1000 1000 (13 digits) [1]; closest 0.1001110 × 2^13 = 4992 (5056 is further) [1]; mantissa 01001110, exponent 001101 [1]. (b) 8 ÷ 5000 × 100 = 0.16% [1]."],
      "script": "Five minutes alone. Show one answer with exponent 12, without a name."})
    S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
      "media": {"type": "compare", "left": {"title": "Answer A", "value": "0.2265625 − 0.22558594 = 0.00097656\n0.00097656 ÷ 0.22558594 × 100\n= 0.43%"},
                "right": {"title": "Answer B", "value": "0.2265625 − 0.22558594 = 0.00097656\nSo the relative error is\n0.00097656%"}},
      "prompt": "Question: −0.22558594 is stored as −0.2265625. Calculate the relative error as a percentage to 2 decimal places. [2 marks] Vote: which answer scores more. Then explain the difference.",
      "options": ["Answer A scores more marks", "Answer B scores more marks", "They both score the same marks", "Neither answer scores any marks"], "correct": 0,
      "misconceptions": [None, "Thinks the absolute error is the relative error", "Thinks the method mark is all that counts", "Thinks a percentage needs no division"],
      "steps": ["Model answer: A scores 2. B scores 1: the absolute error, but never divided by the true value (AQA June 2022 5.5)."],
      "script": "Vote, then pairs for one minute, then cold call."})
    S.append({"section": "bridge", "title": "Bridge task: 12.6", "mode": "display",
      "media": {"type": "text", "value": "43 057 152 was stored as 42 991 616.\nCalculate the relative error as a percentage\nto at least four decimal places."},
      "steps": ["Absolute error: 43 057 152 − 42 991 616 = 65 536", "Divide by the true value: 65 536 ÷ 43 057 152 = 0.0015220…", "× 100: 0.1522%", "Dividing by the stored value would give 0.1524%: wrong"],
      "script": "Same type as the worksheet's error questions. Step 1 together, step 2 from the class, then the rest alone."})
    S.append({"section": "exit", "title": "Exit 1: relative error", "mode": "type", "prompt": "2.5 is stored as 2. Type the relative error as a percentage.",
      "accept": ["20", "20%", "20.0", "20 %"], "wrong": [{"answers": ["0.2"], "misconception": "Leaves the relative error as a fraction"}, {"answers": ["25", "25%"], "misconception": "Divides by the stored value"}, {"answers": ["0.5"], "misconception": "Gives the absolute error"}],
      "script": "On your own. Names behind wrong answers come in the end-of-lesson email."})
    S.append({"section": "exit", "title": "Exit 2: overflow", "mode": "shapes", "prompt": "8-bit mantissa, 4-bit exponent. Choose the calculation that overflows.",
      "options": ["100 + 100", "1/512 ÷ 4", "−64 − 64", "0.1 × 3"], "correct": 0,
      "misconceptions": [None, "Mixes up overflow and underflow", "Thinks −128 is out of range", "Thinks every rounded result overflows"],
      "script": "On your own. If more than a fifth choose 1/512 ÷ 4, start next lesson with Hinge 1's reteach."})
    S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
      "media": {"type": "text", "value": "Open the worksheet: Floating point errors and exam practice.\nCheck → Challenge → Apply → Create."},
      "script": "Open the worksheet in admin. Point students at the June 2025 question, the beat-the-teacher task and the C# error calculator. End the board when the lesson finishes."})
    INFO = {
     "Floating point errors": "Spec 4.5.4.6 absolute and relative errors; 4.5.4.9 underflow and overflow.",
     "Hinge 1: name the error": "AQA June 2023 6.3: underflow; overflow (R. stack overflow); rounding (A. truncation). 2 marks for all three, 1 for two.",
     "Hinge 2: relative error": "0.5 ÷ 1000.5 × 100 = 0.05% (checked in the build).",
     "Hinge 3: which error matters more": "20%, about 4.8% and 0.05% for 2.5, 10.5 and 1000.5.",
     "Hinge 4: a large exponent": "26 binary digits → exponent 26 = 011010. June 2025 report: 25 was the commonest mistake.",
     "Hinge 5: the June 2025 answer": "01010010 011010 = 42 991 616. 0.1010011 gives 43 515 904; exponent 25 gives 21 495 808 (all checked in the build).",
     "What if errors add up": "10 × 51/512 = 255/256 = 0.99609375 (checked in the build), assuming each sum is exact.",
     "Explain why: errors accumulate": "Credit: each stored value has a rounding error; repeated operations add the errors.",
     "Explain why: relative error": "Credit: error compared with the size of the value.",
     "Explain why: underflow hurts": "Credit: stored as zero; division by zero / wrong result.",
     "Exam question: what I notice": "AQA June 2025 12.5: 8-bit mantissa, 6-bit exponent.",
     "Exam question: my plan": "Method marks: binary; 2^25, 2^23, 2^20 or 42 991 616; exponent 26; mantissa.",
     "Exam question: the finished answer": "12.6: 0.1522%. The report: almost everyone who got 12.5 right got 12.6.",
     "Your turn": "5000 → 0.1001110 001101 = 4992; relative error 0.16% (checked in the build).",
     "Two answers side by side": "A: 2 marks. B: 1 mark (absolute error only).",
     "Bridge task: 12.6": "65 536 ÷ 43 057 152 × 100 = 0.1522%; ÷ stored gives 0.1524% (both checked in the worksheet build).",
     "Exit 1: relative error": "0.5 ÷ 2.5 × 100 = 20%. 25% means dividing by the stored value.",
     "Exit 2: overflow": "200 > 127 overflows. 1/2048 underflows. −128 fits exactly.",
     "Worksheet time": "Worksheet: Check (definitions, names, overflow), Challenge (errors, June 2022 5.5, exponent 26, June 2025 12.5 and 12.6), Apply (large/small/close to 1, be the examiner on exponent 25, beat the teacher, Term 1 overflow link, C# relative error), Create (own three-part question)."}
    MIN = {t: STD_MIN.get(s["section"], 0) for s in S for t in [s["title"]]}
    MIN.update({"Floating point errors": 1, "Your turn": 5, "Two answers side by side": 4, "Bridge task: 12.6": 6, "Exit 1: relative error": 2, "Exit 2: overflow": 2, "Worksheet time": 7})
    finish("a12-t3-l10", "Floating point errors and exam practice (Y12 P2 T3 L10)", S, INFO, MIN,
           "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t3-l10) and do Errors, then Exam practice, while the class answers the hinge questions. Then join back in.",
           "20261205131000_board_deck_a12_t3_l10.sql", seed=110)

#@@
if __name__ == "__main__":
    for lid in (sys.argv[1:] or list(DECKS)): DECKS[lid]()
