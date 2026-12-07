"""Explainer video: Normalisation to third normal form (AQA 7517 4.10.3). Year 12 Paper 2, Term 3 Lesson 2.
Misconceptions from AQA 7517/2: naming a problem ("data inconsistency") instead of describing it (June 2024 8.5, marked NE);
believing a normalised relation's key must be one attribute (June 2022 7.1); redundant attributes kept (June 2023 5.1).
python3 a12-t3-l02.py [scene numbers...]   |   --stills   |   --join"""
from vlib import *

def s1(t, c):
    v = Canvas()
    v.text((W // 2, 150), "Normalisation", 54, ORANGE, write=(t - 0.2) / 1.6)
    v.line((300, 192), (660, 192), ORANGE, 2, 1, (t - 1.2) / 1.0)
    v.text((W // 2, 232), "First, second and third normal form", 26, GREY, fade(t, 1.4))
    for i, it in enumerate(["1.  Redundancy and the three anomalies", "2.  1NF: no repeating groups", "3.  2NF: no partial dependencies", "4.  3NF: no non-key dependencies"]):
        v.text((290, 296 + i * 38), it, 24, WHITE, fade(t, c[1] + i * 0.8), anchor="lm")
    v.text((W // 2, 500), "AQA A Level Computer Science · 4.10.3", 18, GREY, fade(t, 1.4) * 0.8)
    return v

LINES = [["7", "Pen", "0.50", "3"], ["7", "Ruler", "1.20", "1"], ["8", "Pen", "0.50", "10"], ["9", "Pen", "0.50", "2"]]
def s2(t, c):
    v = Canvas(); v.title("Why normalise?", fade(t, 0))
    up = t >= c[2] + 2.8; gone = t >= c[4] + 2.0
    rows = [r[:] for r in LINES]
    if up: rows[0][2] = "0.60"
    v.table(250, 82, ["OrderID", "Product", "Price", "Qty"], rows, [110, 130, 110, 110], a=fade(t, c[0]),
            rowa=[1 - 0.75 * ease((t - c[4] - 2.0) / .6) if r < 2 else 1 for r in range(4)],
            cellcol=lambda r, i: (RED if gone and r == 1 else GREEN if up and r == 0 and i == 2 else RED if up and r in (2, 3) and i == 2 else
                                  YELLOW if t >= c[1] and i == 2 and LINES[r][1] == "Pen" else None))
    pts = [("Redundancy", "the same fact stored more than once wastes space", c[1], YELLOW),
           ("Update anomaly", "change one copy, miss another: two prices for one pen", c[2], RED),
           ("Insertion anomaly", "a new product can't be added until someone orders it", c[3], ORANGE),
           ("Deletion anomaly", "delete order 7 and the only record of the ruler goes too", c[4], RED)]
    for i, (h, d, st, col) in enumerate(pts):
        y = 270 + i * 40; v.text((290, y), h, 22, col, fade(t, st), anchor="rm"); v.text((310, y), d, 20, WHITE, fade(t, st + .3), anchor="lm")
    v.text((W // 2, 470), "Normalisation removes all of these: each fact stored in exactly one place.", 21, GREEN, fade(t, c[5]))
    return v

def s3(t, c):
    v = Canvas(); v.title("First normal form: no repeating groups", fade(t, 0))
    v.text((W // 2, 100), "A repeating group: something that can occur many times for one key value.", 21, WHITE, fade(t, c[0]))
    v.table(200, 140, ["OrderID", "Products"], [["7", "Pen, Ruler, Glue"]], [120, 440], a=fade(t, c[1]),
            cellcol=lambda r, i: RED if i == 1 and t >= c[2] else None)
    v.text((W // 2, 228), "One cell holds a list: hard to search, count or update.", 20, RED, fade(t, c[2]))
    v.table(290, 268, ["OrderID", "ProductID"], [["7", "Pen"], ["7", "Ruler"], ["7", "Glue"]], [190, 190], a=fade(t, c[3]),
            rowa=[fade(t, c[3] + .4 * i) for i in range(3)], keys={"OrderID", "ProductID"} if t >= c[4] else ())
    v.text((W // 2, 420), "Now every attribute holds one atomic value.", 21, GREEN, fade(t, c[3] + 2))
    v.text((W // 2, 460), "OrderID now repeats. OrderID + ProductID together pick out each row.", 20, ORANGE, fade(t, c[4]))
    return v

def s4(t, c):
    v = Canvas(); v.title("Functional dependency", fade(t, 0))
    v.text((W // 2, 140), "ProductID  →  Price", 40, BLUE, write=(t - c[0]) / 1.0)
    v.text((W // 2, 210), "Read it as: ProductID determines Price.", 22, WHITE, fade(t, c[1]))
    v.text((W // 2, 250), "Each value of ProductID always comes with the same price.", 22, WHITE, fade(t, c[2]))
    v.text((W // 2, 320), "Normal forms are all about what each non-key attribute depends on:", 21, GREY, fade(t, c[3]))
    v.text((W // 2, 380), "the key,  the whole key,  and nothing but the key.", 28, ORANGE, fade(t, c[4]))
    return v

def s5(t, c):
    v = Canvas(); v.title("Second normal form: the whole key", fade(t, 0))
    hi = {"Price": RED, "ProductName": RED} if t >= c[2] else None
    v.rel(W // 2, 110, "OrderLine", ["OrderID", "ProductID", "Qty", "ProductName", "Price"], keys={"OrderID", "ProductID"}, size=25, a=fade(t, c[0]), anchor="m", hi=hi)
    v.text((W // 2, 160), "Qty needs both: how many of this product, in this order.", 20, GREEN, fade(t, c[1]))
    v.text((W // 2, 195), "ProductName and Price need only ProductID.", 20, RED, fade(t, c[2]))
    v.text((W // 2, 230), "A partial dependency: not in 2NF.", 20, RED, fade(t, c[3]))
    v.rel(W // 2, 300, "OrderLine", ["OrderID", "ProductID", "Qty"], keys={"OrderID", "ProductID"}, size=25, a=fade(t, c[4]), anchor="m", hi={"ProductID": BLUE} if t >= c[5] else None)
    v.rel(W // 2, 350, "Product", ["ProductID", "ProductName", "Price"], keys={"ProductID"}, size=25, a=fade(t, c[4] + .6), anchor="m")
    v.text((W // 2, 410), "ProductID stays behind as a foreign key.", 20, BLUE, fade(t, c[5]))
    v.text((W // 2, 450), "Shortcut: in 1NF and identified by one attribute means already in 2NF.", 19, GREY, fade(t, c[6]))
    return v

def s6(t, c):
    v = Canvas(); v.title("Third normal form: nothing but the key", fade(t, 0))
    hi = {"CustomerName": RED, "CustomerID": YELLOW} if t >= c[1] else None
    v.rel(W // 2, 110, "Order", ["OrderID", "OrderDate", "CustomerID", "CustomerName"], keys={"OrderID"}, size=25, a=fade(t, c[0]), anchor="m", hi=hi)
    v.text((W // 2, 165), "CustomerID  →  CustomerName", 26, YELLOW, fade(t, c[1]))
    v.text((W // 2, 210), "CustomerName depends on CustomerID, not on the order.", 20, RED, fade(t, c[2]))
    v.text((W // 2, 245), "A non-key dependency: not in 3NF.", 20, RED, fade(t, c[2] + 2))
    v.rel(W // 2, 315, "Order", ["OrderID", "OrderDate", "CustomerID"], keys={"OrderID"}, size=25, a=fade(t, c[3]), anchor="m", hi={"CustomerID": BLUE} if t >= c[3] + 1 else None)
    v.rel(W // 2, 365, "Customer", ["CustomerID", "CustomerName"], keys={"CustomerID"}, size=25, a=fade(t, c[3] + .6), anchor="m")
    v.text((W // 2, 430), "Each customer's name is now stored once.", 21, GREEN, fade(t, c[4]))
    return v

def s7(t, c):
    v = Canvas(); v.title("The full order, in 3NF", fade(t, 0))
    rels = [("Customer", ["CustomerID", "CustomerName"], {"CustomerID"}), ("Order", ["OrderID", "OrderDate", "CustomerID"], {"OrderID"}),
            ("OrderLine", ["OrderID", "ProductID", "Qty"], {"OrderID", "ProductID"}), ("Product", ["ProductID", "ProductName", "Price"], {"ProductID"})]
    for i, (n, at, k) in enumerate(rels): v.rel(W // 2, 120 + i * 50, n, at, keys=k, size=25, a=fade(t, c[0] + .5 * i), anchor="m")
    v.text((W // 2, 345), "OrderLine needs two attributes to identify a row. That is allowed.", 21, ORANGE, fade(t, c[1]))
    v.text((W // 2, 385), "AQA June 2022: a single-attribute identifier is not a rule.", 19, GREY, fade(t, c[2]))
    v.text((W // 2, 440), "The key, the whole key and nothing but the key.", 21, GREEN, fade(t, c[3]))
    return v

def s8(t, c):
    v = Canvas(); v.title("In the exam: describe, don't name", fade(t, 0))
    v.text((W // 2, 105), "Describe a problem with a database that is not normalised.  [2]", 22, WHITE, fade(t, c[0]))
    v.box((80, 145, 470, 300), RED, fade(t, c[1])); v.text((275, 175), "No marks", 22, RED, fade(t, c[1]))
    for i, s_ in enumerate(["\"Data inconsistency.\"", "\"Update anomalies.\""]):
        v.text((275, 210 + i * 24), s_, 19, WHITE, fade(t, c[1] + .4 * min(i, 2)))
    v.box((490, 145, 880, 300), GREEN, fade(t, c[2])); v.text((685, 175), "Marks", 22, GREEN, fade(t, c[2]))
    for i, s_ in enumerate(["The price is stored in many rows,", "so every copy must change when it", "changes. Miss one and two", "rows disagree."]):
        v.text((685, 210 + i * 24), s_, 19, WHITE, fade(t, c[2] + .3))
    v.text((W // 2, 350), "Say what goes wrong. In June 2024, naming it alone scored nothing.", 19, YELLOW, fade(t, c[3]))
    v.text((W // 2, 440), "Now try the dependency lab on the prep page.", 22, GREEN, fade(t, c[4]))
    return v

SCENES = {
 1: (s1, ["Normalisation.", "First, redundancy and the three anomalies it causes.", "Then first normal form,", "second normal form,", "and third normal form."]),
 2: (s2, ["This shop stores every order line in one table, price included. The pen's price appears three times.",
          "That's data redundancy: the same fact stored more than once, which wastes space.",
          "It also causes an update anomaly. When pens go up, every copy has to change. Miss one, and the table holds two prices for one pen.",
          "Then there's the insertion anomaly. A new product can't be added until someone orders it, because every row needs an order.",
          "And the deletion anomaly. Delete order seven, and the only record of the ruler goes with it.",
          "Normalisation removes all of these by storing each fact in exactly one place."]),
 3: (s3, ["First normal form: no repeating groups.", "Order seven lists three products in a single cell.",
          "A list in one cell is hard to search, count or change.",
          "So give each product its own row. Every cell now holds a single value.",
          "Order ID repeats now, so it can't pick out a row by itself. Order ID and product ID together can."]),
 4: (s4, ["Next, one idea the other two forms rely on.", "This arrow means product ID determines price.",
          "Whenever you see the same product ID, you see the same price.",
          "Second and third normal form are both about what each attribute depends on.",
          "The rule to remember: the key, the whole key, and nothing but the key."]),
 5: (s5, ["Second normal form. Each order line is identified by order ID and product ID together.",
          "Quantity needs both: how many of this product, in this order.",
          "Product name and price only need product ID.", "They depend on just part of the identifier, so this isn't second normal form.",
          "Move them into a product table of their own.",
          "Product ID stays behind as a foreign key, so each line still knows its product.",
          "A shortcut: a table in first normal form that's identified by one attribute is already in second normal form."]),
 6: (s6, ["Third normal form. Each order is identified by order ID.", "But customer ID determines customer name.",
          "So customer name depends on another ordinary attribute, not on the order itself. That breaks third normal form.",
          "Move customer name into a customer table, and leave customer ID behind as a foreign key.",
          "Now each customer's name is stored once."]),
 7: (s7, ["Here's the whole order in third normal form: four tables, each about one thing.",
          "Order line still needs two attributes to identify a row, and that's allowed.",
          "AQA tested this in twenty twenty two. A single-attribute identifier is not one of the rules.",
          "Every attribute depends on the key, the whole key, and nothing but the key."]),
 8: (s8, ["One exam warning. You'll often be asked to describe a problem with a database that isn't normalised.",
          "So in the exam, you need more than the name. Writing update anomaly, or data inconsistency, on its own scores nothing.",
          "Say what goes wrong. The price is stored in many rows, so every copy must change. Miss one, and two rows disagree.",
          "In twenty twenty four, fewer than half of students got this mark.",
          "Now try the dependency lab on the prep page."]),
}
if __name__ == "__main__": main("a12-t3-l02", SCENES)
