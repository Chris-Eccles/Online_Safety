"""Explainer video: E-R modelling, relationships and keys (AQA 7517 4.10.1, 4.10.2). Year 12 Paper 2, Term 3 Lesson 1.
Misconceptions from AQA 7517/2: names as identifiers (June 2023 5.1), what a composite key rules out (June 2025 6.1),
the assumption a one-to-many link makes (June 2024 8.1), drawing relationships the database doesn't store (June 2025 6.2).
python3 a12-t3-l01.py [scene numbers...]   |   --stills   |   --join"""
from vlib import *

def s1(t, c):
    v = Canvas()
    v.text((W // 2, 150), "Relational databases", 54, ORANGE, write=(t - 0.2) / 1.6)
    v.line((260, 192), (700, 192), ORANGE, 2, 1, (t - 1.2) / 1.0)
    v.text((W // 2, 232), "Entities, keys and relationships", 26, GREY, fade(t, 1.4))
    for i, it in enumerate(["1.  Why one long list goes wrong", "2.  Primary, composite and foreign keys", "3.  Relationships and E-R diagrams", "4.  Reading a design"]):
        v.text((290, 296 + i * 38), it, 24, WHITE, fade(t, c[1] + i * 0.8), anchor="l" + "m")
    v.text((W // 2, 500), "AQA A Level Computer Science · 4.10.1 and 4.10.2", 18, GREY, fade(t, 1.4) * 0.8)
    return v

MERITS = [["Amy Shah", "12C", "Mr Lee", "Ms Ward", "3 Feb"], ["Ben Ola", "12A", "Ms Fox", "Ms Ward", "3 Feb"],
          ["Amy Shah", "12C", "Mr Lee", "Mr Holt", "9 Feb"], ["Amy Shah", "12C", "Mr Lee", "Ms Ward", "14 Feb"]]
def s2(t, c):
    v = Canvas(); v.title("One long list", fade(t, 0))
    rows = [r[:] for r in MERITS]; moved = t >= c[3] + 0.8
    if moved:
        rows[0][1] = "12A"; rows[0][2] = "Ms Fox"
    v.table(150, 100, ["Student", "Form", "Tutor", "Teacher", "Date"], rows, [170, 90, 140, 150, 110], a=fade(t, c[0]),
            rowa=[fade(t, c[0] + .3 * i) for i in range(4)],
            cellcol=lambda r, i: (RED if moved and r in (2, 3) and i in (1, 2) else GREEN if moved and r == 0 and i in (1, 2) else
                                  YELLOW if t >= c[2] and r in (0, 2, 3) and i in (1, 2) else None))
    v.text((W // 2, 310), "Amy's form and tutor are copied into every one of her rows.", 22, YELLOW, fade(t, c[2]))
    v.text((W // 2, 350), "Amy moves form. Change one row and miss the others:", 22, WHITE, fade(t, c[3]))
    v.text((W // 2, 388), "the list now says she is in two forms at once.", 22, RED, fade(t, c[4]))
    v.text((W // 2, 450), "Fix: store each kind of thing in its own table, and link the tables.", 22, GREEN, fade(t, c[5]))
    return v

def s3(t, c):
    v = Canvas(); v.title("Entities, attributes and relations", fade(t, 0))
    v.ent((200, 140), "Student", BLUE, fade(t, c[1])); v.ent((480, 140), "Teacher", BLUE, fade(t, c[1] + .4)); v.ent((760, 140), "Merit", BLUE, fade(t, c[1] + .8))
    v.text((W // 2, 205), "An entity is a thing we store data about.", 21, GREY, fade(t, c[1]))
    v.text((W // 2, 245), "An attribute is one property of it. Each entity becomes a relation (a table).", 21, GREY, fade(t, c[2]))
    v.text((W // 2, 300), "The exam writes a relation like this:", 22, WHITE, fade(t, c[3]))
    v.rel(W // 2, 350, "Student", ["StudentID", "FirstName", "Surname", "Form"], keys={"StudentID"} if t >= c[4] else (), size=28, a=fade(t, c[3]), anchor="m",
          hi={"StudentID": ORANGE} if t >= c[4] else None)
    v.text((W // 2, 410), "The underlined attribute is the entity identifier: the primary key.", 21, ORANGE, fade(t, c[4]))
    v.text((W // 2, 450), "In your own typed answers, write (key) after it instead.", 19, GREY, fade(t, c[5]))
    return v

def s4(t, c):
    v = Canvas(); v.title("Choosing a primary key", fade(t, 0))
    v.text((W // 2, 105), "A primary key must be unique for every record that could ever be stored.", 21, WHITE, fade(t, c[0]))
    bad = t >= c[2]
    v.table(220, 150, ["FirstName", "Surname", "Form"], [["Sam", "Patel", "12A"], ["Sam", "Patel", "12C"]], [170, 170, 180], a=fade(t, c[1]),
            cellcol=lambda r, i: RED if bad and i < 2 else None)
    v.text((W // 2, 270), "Two students can share a name, so a name can't pick out one record.", 21, RED, fade(t, c[2]))
    v.text((W // 2, 305), "AQA rejected FirstName + Surname as a customer's identifier.", 19, GREY, fade(t, c[3]))
    v.table(220, 350, ["StudentID", "FirstName", "Surname"], [["1041", "Sam", "Patel"], ["1187", "Sam", "Patel"]], [170, 170, 180], a=fade(t, c[4]),
            cellcol=lambda r, i: GREEN if i == 0 else None, keys={"StudentID"})
    v.text((W // 2, 470), "A made-up ID is guaranteed to be unique.", 21, GREEN, fade(t, c[4] + 1))
    return v

def s5(t, c):
    v = Canvas(); v.title("Composite keys", fade(t, 0))
    v.text((W // 2, 105), "A composite primary key is two or more attributes that are unique together.", 21, WHITE, fade(t, c[0]))
    v.rel(W // 2, 160, "Merit", ["StudentID", "TeacherID", "DateAwarded", "Reason"], keys={"StudentID", "TeacherID", "DateAwarded"}, size=26, a=fade(t, c[1]), anchor="m")
    clash = t >= c[3]
    v.table(200, 210, ["StudentID", "TeacherID", "DateAwarded", "Reason"], [["1041", "T07", "3 Feb", "Homework"], ["1041", "T07", "3 Feb", "Great answer"]],
            [130, 130, 150, 150], a=fade(t, c[2]), rowa=[1, fade(t, c[3])],
            cellcol=lambda r, i: RED if clash and r == 1 and i < 3 else None, keys={"StudentID", "TeacherID", "DateAwarded"})
    v.text((W // 2, 335), "Same key as the first row, so this record can't be stored.", 21, RED, fade(t, c[3] + .8))
    v.text((W // 2, 385), "The design rules out two merits from the same teacher, to the same student, on the same day.", 19, YELLOW, fade(t, c[4]))
    v.text((W // 2, 430), "AQA June 2025: under half of students spotted this.", 19, GREY, fade(t, c[5]))
    return v

def s6(t, c):
    v = Canvas(); v.title("Foreign keys", fade(t, 0))
    v.rel(120, 140, "Teacher", ["TeacherID", "Name", "Department"], keys={"TeacherID"}, size=25, a=fade(t, c[0]), hi={"TeacherID": BLUE} if t >= c[1] else None)
    v.rel(120, 260, "Merit", ["MeritID", "StudentID", "TeacherID", "DateAwarded"], keys={"MeritID"}, size=25, a=fade(t, c[0] + .5), hi={"TeacherID": BLUE} if t >= c[1] else None)
    if t >= c[1]:
        x1 = 120 + v.width("Teacher(", 25) + v.width("TeacherID", 25) / 2
        x2 = 120 + v.width("Merit(MeritID, StudentID, ", 25) + v.width("TeacherID", 25) / 2
        v.arrow((x2, 245), (x1, 160), BLUE, 2, 1, (t - c[1]) / .8)
    v.text((W // 2, 330), "TeacherID is Teacher's primary key. In Merit, it is a foreign key.", 21, BLUE, fade(t, c[2]))
    v.text((W // 2, 370), "The merit stores one value that points to one teacher. Nothing is copied.", 21, WHITE, fade(t, c[3]))
    v.text((W // 2, 420), "A foreign key's values can repeat: one teacher gives many merits.", 21, GREY, fade(t, c[4]))
    return v

def s7(t, c):
    v = Canvas(); v.title("Degree of a relationship", fade(t, 0))
    v.ent((240, 160), "Teacher", WHITE, fade(t, c[0])); v.ent((720, 160), "Merit", WHITE, fade(t, c[0]))
    v.text((W // 2, 250), "One teacher can award how many merits?   Many", 22, WHITE, fade(t, c[1]))
    v.text((W // 2, 290), "One merit is awarded by how many teachers?   One", 22, WHITE, fade(t, c[2]))
    v.crow((315, 160), (645, 160), GREEN, fade(t, c[3]), True, (t - c[3]) / .8)
    v.text((W // 2, 135), "one-to-many", 22, GREEN, fade(t, c[3] + .8))
    v.text((W // 2, 360), "On an E-R diagram the crow's foot marks the many side.", 21, GREEN, fade(t, c[4]))
    v.text((W // 2, 410), "The foreign key goes on the many side: Merit stores TeacherID.", 21, BLUE, fade(t, c[5]))
    v.text((W // 2, 450), "Teacher can't store MeritID: one attribute can't hold a list of merits.", 19, RED, fade(t, c[6]))
    return v

def s8(t, c):
    v = Canvas(); v.title("One-to-one and many-to-many", fade(t, 0))
    a = fade(t, c[0])
    v.ent((180, 120), "Student", WHITE, a); v.ent((480, 120), "Locker", WHITE, a); v.line((255, 120), (405, 120), GREEN, 2, a)
    v.text((760, 120), "one-to-one", 22, GREEN, a)
    b = fade(t, c[1])
    v.ent((180, 230), "Student", WHITE, b); v.ent((480, 230), "Club", WHITE, b)
    v.crow((255, 230), (405, 230), RED, b); v.crow((405, 230), (255, 230), RED, b)
    v.text((760, 230), "many-to-many", 22, RED, b)
    v.text((W // 2, 300), "A relational database can't store this directly.", 21, RED, fade(t, c[2]))
    d = fade(t, c[3])
    v.ent((180, 390), "Student", WHITE, d); v.ent((480, 390), "Membership", YELLOW, d, w=170); v.ent((780, 390), "Club", WHITE, d)
    v.crow((255, 390), (395, 390), GREEN, d); v.crow((705, 390), (565, 390), GREEN, d)
    v.rel(W // 2, 470, "Membership", ["StudentID", "ClubID", "DateJoined"], keys={"StudentID", "ClubID"}, size=23, a=fade(t, c[4]), anchor="m")
    v.text((W // 2, 510), "A link entity turns it into two one-to-many relationships.", 19, GREEN, fade(t, c[5]))
    return v

def s9(t, c):
    v = Canvas(); v.title("Reading a design", fade(t, 0))
    v.text((W // 2, 100), "Every key and every foreign key is a rule about the real world.", 21, WHITE, fade(t, c[0]))
    v.rel(W // 2, 160, "Product", ["ProductID", "Name", "SupplierID"], keys={"ProductID"}, size=26, a=fade(t, c[1]), anchor="m", hi={"SupplierID": YELLOW} if t >= c[2] else None)
    v.text((W // 2, 210), "Read the foreign key as a sentence: each product has exactly one supplier.", 21, YELLOW, fade(t, c[2]))
    v.text((W // 2, 250), "So the design assumes no product comes from two suppliers. (AQA June 2024)", 19, GREY, fade(t, c[3]))
    v.box((110, 300, 850, 470), ORANGE, fade(t, c[4]))
    v.text((W // 2, 330), "Examiner tip", 22, ORANGE, fade(t, c[4]))
    v.text((W // 2, 375), "Draw only the relationships the database stores.", 21, WHITE, fade(t, c[4] + .5))
    v.text((W // 2, 410), "Students and teachers are linked in real life, but here only through Merit.", 19, GREY, fade(t, c[5]))
    v.text((W // 2, 440), "An extra Student to Teacher line lost the mark in June 2025.", 19, RED, fade(t, c[5] + 2))
    v.text((W // 2, 505), "Now try the key lab on the prep page.", 22, GREEN, fade(t, c[6]))
    return v

SCENES = {
 1: (s1, ["Relational databases.", "In this video: why storing everything in one long list goes wrong,", "the three kinds of key,",
          "how to work out a relationship and draw it,", "and how to read what a design assumes."]),
 2: (s2, ["Here is a school's merit list, all in one table.", "Every row repeats the student's form and tutor.",
          "Amy has three merits, so her form and tutor are stored three times.", "Now Amy moves to twelve A. Someone updates her first row,",
          "but misses the other two. The list now says she is in two forms at once.",
          "The fix is to store each kind of thing in its own table, and link the tables together."]),
 3: (s3, ["Each kind of thing is an entity.", "Student, teacher and merit are all entities: things we store data about.",
          "Each property, such as a surname or a form, is an attribute. Each entity becomes a relation, which is a table.",
          "In the exam, a relation is written as its name, then its attributes in brackets.",
          "The attribute that is underlined is the entity identifier, also called the primary key.",
          "When you can't underline, in a typed answer, write the word key in brackets after it."]),
 4: (s4, ["A primary key must be unique for every record that could ever be stored, not just the ones stored today.",
          "So is a name a good key? Here are two students.", "Both are called Sam Patel. A name can't pick out one record.",
          "AQA's mark scheme rejects first name and surname as an identifier.",
          "That is why most designs add a made-up ID, such as a student ID. It is guaranteed to be unique."]),
 5: (s5, ["Sometimes no single attribute is unique, so the key is made of two or more attributes together. This is a composite primary key.",
          "Here the merit is identified by the student, the teacher and the date, all together.",
          "Here is one merit.", "Now the same teacher gives the same student a second merit, on the same day. The key is identical, so it can't be stored.",
          "So this design rules out two merits from the same teacher to the same student on the same day.",
          "In June twenty twenty five, fewer than half of students saw this."]),
 6: (s6, ["Relations are linked by foreign keys.", "Teacher ID is the primary key of the teacher relation, and it also appears in merit.",
          "In merit, teacher ID is a foreign key: an attribute that is the primary key of another relation.",
          "Each merit stores one value that points to one teacher. No teacher data is copied.",
          "A foreign key's values can repeat, because one teacher can give many merits."]),
 7: (s7, ["To find the degree of a relationship, read it in both directions.", "One teacher can award how many merits? Many.",
          "One merit is awarded by how many teachers? One.", "So teacher to merit is one-to-many.",
          "On an entity relationship diagram, the crow's foot marks the many side.",
          "The foreign key always goes on the many side, so merit stores teacher ID.",
          "Teacher can't store a merit ID, because one attribute holds one value, and a teacher has many merits."]),
 8: (s8, ["If each student has exactly one locker, and each locker belongs to one student, that is one-to-one.",
          "Students can join many clubs, and each club has many students. That is many-to-many.",
          "A relational database can't store a many-to-many relationship directly.",
          "So it is split with a link entity, here called membership.",
          "Membership has one record for each student in each club. Its key is student ID and club ID together.",
          "The many-to-many relationship becomes two one-to-many relationships."]),
 9: (s9, ["AQA also asks you to read a design and say what it assumes.", "Here the product relation stores one supplier ID.",
          "Read the foreign key as a sentence. Each product has exactly one supplier.",
          "So this design assumes that no product comes from two suppliers. That came up in June twenty twenty four.",
          "One examiner tip. On an entity relationship diagram, draw only the relationships the database actually stores.",
          "Students and teachers are linked in real life, but in this database only through merit. In twenty twenty five, an extra line from student to teacher lost the mark.",
          "Now try the key lab on the prep page."]),
}
if __name__ == "__main__": main("a12-t3-l01", SCENES)
