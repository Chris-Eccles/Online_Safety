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

#@@
if __name__ == "__main__":
    for lid in (sys.argv[1:] or list(DECKS)): DECKS[lid]()
