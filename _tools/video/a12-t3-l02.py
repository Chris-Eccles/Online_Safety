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
    for i, it in enumerate(["1.  The problems normalisation fixes", "2.  1NF: no repeating groups", "3.  2NF: no partial dependencies", "4.  3NF: no non-key dependencies"]):
        v.text((290, 296 + i * 38), it, 24, WHITE, fade(t, c[1] + i * 0.8), anchor="lm")
    v.text((W // 2, 500), "AQA A Level Computer Science · 4.10.3", 18, GREY, fade(t, 1.4) * 0.8)
    return v

LINES = [["7", "Pen", "0.50", "3"], ["7", "Ruler", "1.20", "1"], ["8", "Pen", "0.50", "10"], ["9", "Pen", "0.50", "2"]]
def s2(t, c):
    v = Canvas(); v.title("Why normalise?", fade(t, 0))
    up = t >= c[1] + 2.5
    rows = [r[:] for r in LINES]
    if up: rows[0][2] = "0.60"
    v.table(250, 90, ["OrderID", "Product", "Price", "Qty"], rows, [110, 130, 110, 110], a=fade(t, c[0]),
            cellcol=lambda r, i: (GREEN if up and r == 0 and i == 2 else RED if up and r in (2, 3) and i == 2 else YELLOW if t >= c[0] + 3 and i == 2 and rows[r][1] == "Pen" else None))
    pts = [("Data stored more than once wastes space.", c[1] - 0.01, WHITE),
           ("Change one copy and miss another: two prices for one pen.", c[1] + 2.5, RED),
           ("A new product can't be stored until someone orders it.", c[2], WHITE),
           ("Delete order 7 and you may lose the only record of a product.", c[3], WHITE)]
    for i, (s_, st, col) in enumerate(pts): v.text((W // 2, 280 + i * 38), s_, 21, col, fade(t, st))
    v.text((W // 2, 470), "Normalisation: split relations so each fact is stored in exactly one place.", 21, GREEN, fade(t, c[4]))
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
    v.text((W // 2, 460), "OrderID alone repeats, so the key becomes composite: OrderID + ProductID.", 20, ORANGE, fade(t, c[4]))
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
    v.text((W // 2, 160), "Qty needs both parts of the key: how many of this product, in this order.", 20, GREEN, fade(t, c[1]))
    v.text((W // 2, 195), "ProductName and Price depend on ProductID alone.", 20, RED, fade(t, c[2]))
    v.text((W // 2, 230), "That is a partial dependency, so the relation is not in 2NF.", 20, RED, fade(t, c[3]))
    v.rel(W // 2, 300, "OrderLine", ["OrderID", "ProductID", "Qty"], keys={"OrderID", "ProductID"}, size=25, a=fade(t, c[4]), anchor="m", hi={"ProductID": BLUE} if t >= c[5] else None)
    v.rel(W // 2, 350, "Product", ["ProductID", "ProductName", "Price"], keys={"ProductID"}, size=25, a=fade(t, c[4] + .6), anchor="m")
    v.text((W // 2, 410), "ProductID stays in OrderLine as a foreign key, so each line still knows its product.", 20, BLUE, fade(t, c[5]))
    v.text((W // 2, 450), "Tip: a 1NF relation with a single-attribute key is already in 2NF.", 19, GREY, fade(t, c[6]))
    return v

def s6(t, c):
    v = Canvas(); v.title("Third normal form: nothing but the key", fade(t, 0))
    hi = {"CustomerName": RED, "CustomerID": YELLOW} if t >= c[1] else None
    v.rel(W // 2, 110, "Order", ["OrderID", "OrderDate", "CustomerID", "CustomerName"], keys={"OrderID"}, size=25, a=fade(t, c[0]), anchor="m", hi=hi)
    v.text((W // 2, 165), "CustomerID  →  CustomerName", 26, YELLOW, fade(t, c[1]))
    v.text((W // 2, 210), "CustomerName depends on CustomerID, which is not the key.", 20, RED, fade(t, c[2]))
    v.text((W // 2, 245), "A non-key dependency, so the relation is not in 3NF.", 20, RED, fade(t, c[2] + 2))
    v.rel(W // 2, 315, "Order", ["OrderID", "OrderDate", "CustomerID"], keys={"OrderID"}, size=25, a=fade(t, c[3]), anchor="m", hi={"CustomerID": BLUE} if t >= c[3] + 1 else None)
    v.rel(W // 2, 365, "Customer", ["CustomerID", "CustomerName"], keys={"CustomerID"}, size=25, a=fade(t, c[3] + .6), anchor="m")
    v.text((W // 2, 430), "Each customer's name is now stored once.", 21, GREEN, fade(t, c[4]))
    return v

def s7(t, c):
    v = Canvas(); v.title("The full order, in 3NF", fade(t, 0))
    rels = [("Customer", ["CustomerID", "CustomerName"], {"CustomerID"}), ("Order", ["OrderID", "OrderDate", "CustomerID"], {"OrderID"}),
            ("OrderLine", ["OrderID", "ProductID", "Qty"], {"OrderID", "ProductID"}), ("Product", ["ProductID", "ProductName", "Price"], {"ProductID"})]
    for i, (n, at, k) in enumerate(rels): v.rel(W // 2, 120 + i * 50, n, at, keys=k, size=25, a=fade(t, c[0] + .5 * i), anchor="m")
    v.text((W // 2, 345), "OrderLine has a composite key, and it is still in 3NF.", 21, ORANGE, fade(t, c[1]))
    v.text((W // 2, 385), "AQA June 2022: \"every primary key is a single attribute\" is not a rule.", 19, GREY, fade(t, c[2]))
    v.text((W // 2, 440), "Each attribute depends on the key, the whole key and nothing but the key.", 21, GREEN, fade(t, c[3]))
    return v

def s8(t, c):
    v = Canvas(); v.title("In the exam: describe, don't name", fade(t, 0))
    v.text((W // 2, 105), "Describe a problem with a database that is not normalised.  [2]", 22, WHITE, fade(t, c[0]))
    v.box((80, 145, 470, 300), RED, fade(t, c[1])); v.text((275, 175), "No marks", 22, RED, fade(t, c[1]))
    for i, s_ in enumerate(["\"Data inconsistency.\"", "\"Update anomalies.\"", "\"Not all attributes depend", "on the key.\""]):
        v.text((275, 210 + i * 24), s_, 19, WHITE, fade(t, c[1] + .4 * min(i, 2)))
    v.box((490, 145, 880, 300), GREEN, fade(t, c[2])); v.text((685, 175), "Marks", 22, GREEN, fade(t, c[2]))
    for i, s_ in enumerate(["The price is stored in many rows,", "so every copy must change when it", "changes. Miss one and two rows", "hold different prices."]):
        v.text((685, 210 + i * 24), s_, 19, WHITE, fade(t, c[2] + .3))
    v.text((W // 2, 350), "Say what goes wrong and why. A name or a property alone was marked NE in June 2024.", 19, YELLOW, fade(t, c[3]))
    v.text((W // 2, 440), "Now try the dependency lab on the prep page.", 22, GREEN, fade(t, c[4]))
    return v

SCENES = {
 1: (s1, ["Normalisation.", "In this video: the problems normalisation fixes,", "first normal form,", "second normal form,", "and third normal form."]),
 2: (s2, ["Here is a shop that keeps every order line in one table, with the product's price in every row. The price of a pen appears three times.",
          "That wastes space. Worse, when the price of pens goes up, every copy must change. Change one and miss the others, and the table holds two prices for the same pen.",
          "It may also be impossible to store a new product until someone orders it.",
          "And deleting an order may delete the only record of a product.",
          "Normalisation splits relations so that each fact is stored in exactly one place."]),
 3: (s3, ["First normal form means no repeating groups. A repeating group is something that can occur many times for one key value.",
          "Here, order seven holds three products in one cell.", "One cell holds a list, which is hard to search, count or update.",
          "To reach first normal form, give each product its own row. Now every attribute holds one atomic value.",
          "Order ID now repeats, so on its own it can't be the key. The key becomes composite: order ID and product ID together."]),
 4: (s4, ["The next two normal forms depend on one idea: the functional dependency.", "This arrow is read as: product ID determines price.",
          "It means each value of product ID always comes with the same price.",
          "Normal forms are all about what each non-key attribute depends on.",
          "The key, the whole key, and nothing but the key."]),
 5: (s5, ["Second normal form is about the whole key. Here is an order line, keyed on order ID and product ID together.",
          "Quantity needs both parts of the key: how many of this product, in this order.",
          "But product name and price depend on product ID alone.", "That is a partial dependency, so this relation is not in second normal form.",
          "To fix it, move product name and price into a new relation, keyed on product ID.",
          "Product ID stays in order line, as a foreign key, so each line still knows which product it was for.",
          "A tip. If a relation in first normal form has a key of just one attribute, it is already in second normal form."]),
 6: (s6, ["Third normal form is about nothing but the key. Here is an order, keyed on order ID.",
          "Customer ID determines customer name.", "So customer name depends on customer ID, which is not the key. That is a non-key dependency, so this relation is not in third normal form.",
          "Move customer name into its own customer relation, and keep customer ID in order as a foreign key.",
          "Each customer's name is now stored once."]),
 7: (s7, ["Here is the whole order, in third normal form: four relations, each about one thing.",
          "Order line still has a composite key, and it is still in third normal form.",
          "In June twenty twenty two, AQA asked which rule a normalised database does not have to meet. The answer was that every key is a single attribute.",
          "Each attribute depends on the key, the whole key, and nothing but the key."]),
 8: (s8, ["One exam warning. A common question asks you to describe a problem with a database that is not normalised.",
          "Naming the problem earns nothing. Data inconsistency, update anomalies, or not all attributes depend on the key: none of these scored.",
          "You need to say what goes wrong. The price is stored in many rows, so every copy must change. Miss one, and two rows hold different prices.",
          "In June twenty twenty four, fewer than half of students scored on this question.",
          "Now try the dependency lab on the prep page."]),
}
if __name__ == "__main__": main("a12-t3-l02", SCENES)
