# Extra "This is too hard" help steps added on 17 Dec 2026, so every question that isn't a simple pick-an-option
# (multiple choice, true/false, matching, select-all, fill the gaps) has a help ladder. Merged into each worksheet's HELP
# by _tools/add_help.py. Each entry: [nudge, hint, start] (2 or 3 steps).
H = {}

H["a12-t2-l11"] = {
 5: ["Shift each letter 5 places forward in the alphabet.", "When you pass Z, carry on from A. Z + 5 = E.", "<pre>A → F\nZ → ___\nU → ___\nR → ___\nE → ___</pre>"],
 6: ["Decrypting means shifting back the other way, by the key.", "Count 4 places back for each letter: L → H.", "<pre>L → H\nI → ___\nP → ___\nP → ___\nS → ___</pre>"],
 8: ["XOR the ciphertext with the key again: that gives the plaintext back.", "XOR gives 1 when the two bits are different and 0 when they are the same.", "<pre>  00011011\n⊕ 01010010\n= ________\nThen compare with A = 01000001: count up from A.</pre>"],
 9: ["Think about how many different keys a Caesar cipher can have.", "There are only 25 useful keys, so every one can be tried. Letter frequencies are also kept: the most common letter is probably E.", "It can be cracked by brute force because ... It can also be cracked by frequency analysis because ..."],
 10: ["Every condition is about the key. Name the key each time.", "Think about how the key is made, how long it is, how often it is used and who knows it.", "The key must be ... The key must also be ..."],
 11: ["Start with the message as text and finish after it has been sent.", "The computer can only XOR bits, so the text is turned into binary before anything else. The key is thrown away last."],
 12: ["(a) Think about what happens to the same plaintext letter every time it appears.", "(a) Each letter always maps to the same letter, so frequency analysis still works. (b) There are 26! possible alphabets instead of 25 keys.", "(a) Like the Caesar cipher, ... (b) It is harder to crack because ..."],
 13: ["Check each condition against the mark scheme. A mark needs the key to be named.", "\"It must only be used once\" doesn't say what \"it\" is. \"The key must be random\" matches a mark point.", "Condition 1 gets ___ because ... Condition 2 gets ___ because ... Total: ___ / 2"],
 14: ["Check the logic operation, the reason it is secure, and the key length.", "Vernam uses XOR, not AND. Its security comes from the key, not from keeping the method secret. The key must be at least as long as the message.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 15: ["Write C1 XOR C2 out in full and look for two K terms.", "K XOR K = 0, and anything XOR 0 is itself. So the keys cancel.", "C1 XOR C2 = M1 XOR K XOR M2 XOR K = ___. This matters because ..."],
 17: ["Vernam can't be cracked even with unlimited time. Most modern ciphers rely on cracking taking too long.", "Computationally secure means it could in theory be cracked by trying every key, but it would take an impractical amount of time.", "The Vernam cipher is ... because ... Ciphers that rely on computational security are ... because ... However, ..."],
 18: ["Ask which of these could be cracked by trying every key.", "All the others keep letter patterns, so frequency analysis or brute force works on them.", "The odd one out is ___ because ..."],
 19: ["Plan three parts: why it's secure, the conditions on the key, the problems in practice.", "A key as long as every email has to be made truly randomly and shared securely before each email is sent, then destroyed.", "<pre>To: Head of IT\nThe Vernam cipher gives perfect security because ...\nFor this, the key must ...\nThe problem is ...\nI recommend ... because ...</pre>"],
}

H["a12-t3-l01"] = {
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

H["a12-t3-l02"] = {
 5: ["1NF: repeating groups or lists. 2NF: depends on only part of a composite key. 3NF: depends on another non-key attribute.", "If the key is a single attribute, it can't break 2NF. Check those for 3NF instead."],
 6: ["Ask: if you knew one other attribute, would you know the tutor?", "Every pupil in the same form has the same form tutor."],
 8: ["Think about the same fact stored in many places.", "Wasted storage, copies that disagree after an update, or deleting one thing also deletes another.", "Problem 1: data is stored more than once, so ... Problem 2: ..."],
 11: ["The scheme says the name of a problem alone doesn't score. Check each one for a description.", "\"Data inconsistency\" is only a name. Problem 2 describes what happens.", "Problem 1 gets ___ because ... Problem 2 gets ___ because ... Total: ___ / 2"],
 12: ["Check the name of the dependency, what is moved, and the claim about speed.", "Car has a single key, so this is a non-key (3NF) dependency. ModelID stays in Car as a foreign key. Normalised databases often need joins, which can be slower.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Ask how many order lines one product can appear on, and how many products one order line has.", "ProductID is in both relations. In OrderLine it's part of the key and a foreign key.", "The relationship is ___ because ... The link is made by ..."],
 14: ["Use the dictionary to remember the first b seen for each a.", "If seen already has a and the stored value is different from b, print Fails and a, then stop. Otherwise add it.", "<pre>if (seen.ContainsKey(a) && seen[a] != b)\n{\n    Console.WriteLine(\"Fails \" + a);\n    return;\n}\nseen[a] = b;</pre>"],
 15: ["Pick a topic first, then build the table so it breaks each rule on purpose.", "Repeating group: several songs in one row. Partial dependency: a composite key where one attribute depends on half of it. Non-key: something that depends on another non-key attribute.", "Starting table: ... 1NF: removed the repeating group by ... 2NF: ... 3NF: ..."],
}

H["a12-t3-l03"] = {
 4: ["Imagine the same member booking the same class again.", "With MemberID + ClassID as the key, a member could only ever book that class once.", "This means a member could not ..."],
 5: ["TutorID is a single value in each student record.", "That only works if each student has one tutor.", "The design assumes that each student ..."],
 6: ["Advantage: what becomes quicker? Disadvantage: what might go wrong with two copies?", "Finding an animal's zoo needs no join, but the two copies could disagree after a move.", "One advantage is ... One disadvantage is ..."],
 8: ["Think about the same fact stored in many places.", "Wasted storage, copies that disagree after an update, or deleting one thing also deletes another.", "Problem 1: ... Problem 2: ..."],
 10: ["Check each relation and its key against the scheme.", "Name isn't a suitable key, Customer is missing attributes, and the third relation (seats) is missing.", "Customer: ... Booking: ... Missing: ... So the mark is ___ / 5"],
 12: ["One way is built into the database itself. One happens when the ID is typed in.", "Referential integrity: a foreign key must match an existing key. Validation: a check digit or a lookup check.", "First, ... Second, ..."],
 13: ["For each design, ask what it would stop you storing.", "A composite of BookID + MemberID stops the same member borrowing the same book twice. Adding the date fixes some of this.", "I would use design ___ because ... Design ___ would not work because ..."],
 14: ["Put your first answer next to the mark scheme and tick each point.", "Check: three relations, a sensible key for each, no repeated data, no repeating groups.", "My first answer earned ... because ... It missed ... My improved design: ... I changed ... because ..."],
}

H["a12-t3-l04"] = {
 5: ["Check each line against a rule you know, such as absorption or X + ¬X = 1.", "B and ¬B only cancel when they are in the same kind of term, for example A·B + A·¬B. Also X + 1 = 1 and X·0 = 0."],
 6: ["Use X·1 = X, then X + 0 = X.", "The 1 and the 0 don't change anything."],
 7: ["This matches a rule: X·(X + Y).", "Absorption. Expand it: A·A + A·B = A + A·B = A."],
 11: ["Check each line in order. The first wrong line stops the working marks.", "¬B and B are in different AND terms, so they can't be cancelled like that.", "Line ___ is the first wrong step because ... Final answer should be ... Mark: ___ / 3"],
 12: ["Check A·A, B·¬B and the last step.", "A·A = A (no 2A in Boolean algebra). B·¬B = 0, not 1. Then A + 0 = A.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Simplify A·B + A·¬B first.", "It simplifies to A, so the circuit needs no gates at all: the output is just A.", "A·B + A·¬B simplifies to ___, so the circuit ... One benefit is ..."],
 14: ["Loop through the four rows with a and b each false then true.", "Compare L(n, a, b) with R(n, a, b). On the first mismatch, print Differ and the values, then return.", "<pre>bool[] vals = { false, true };\nforeach (bool a in vals)\n  foreach (bool b in vals)\n    if (L(n, a, b) != R(n, a, b))\n    {\n      // print Differ and a, b as 0 or 1\n      return;\n    }\nConsole.WriteLine(\"Equivalent\");</pre>"],
 15: ["Work backwards: start from a single letter and make it longer with rules you know.", "A = A·(B + ¬B) = A·B + A·¬B, then add a term that absorption will remove, such as A·B·C.", "Start: ...\n= ... (rule)\n= ... (rule)\nTruth table: A B C | start | end"],
}

H["a12-t3-l05"] = {
 5: ["De Morgan: break the bar, change the sign. Keep brackets round anything that was grouped.", "Check three things in each line: was the sign changed, were brackets kept, were double NOTs cancelled correctly."],
 6: ["Both letters have a NOT and are joined by AND.", "Join the bar, change the sign: ¬A·¬C becomes ¬(A + C)."],
 10: ["Check the very first line. Working marks stop at the first wrong step.", "¬(A·B + ¬A·C) should become (¬A + ¬B)·(A + ¬C). The brackets were dropped.", "The first wrong line is ___ because ... So the mark is ___ / 3"],
 11: ["Check the sign in the law, the NOTs, and whether ¬A·¬C is finished.", "¬(A + B) = ¬A·¬B. ¬(¬A·¬B) = A + B. ¬A·¬C can be written with fewer operators as ¬(A + C).", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 12: ["NAND is ¬(X·Y). Use De Morgan on ¬(¬A·¬B).", "¬(¬A·¬B) = A + B. A NAND with both inputs the same makes a NOT gate.", "Make ¬A with a NAND gate by ..., make ¬B the same way, then NAND them: ¬(¬A·¬B) = ___ by De Morgan."],
 13: ["Find the operator first: check if inside contains '.'.", "Go through inside one character at a time. Letters get ¬ in front. The operator gets swapped.", "<pre>bool isAnd = inside.Contains(\".\");\nforeach (char c in inside)\n{\n    if (c == '.') answer += \"+\";\n    else if (c == '+') answer += \".\";\n    else answer += \"¬\" + c;\n}</pre>"],
 14: ["Pick an expression with a long bar over an AND and an OR, such as ¬(A·B + C).", "Classic mistakes: not changing the sign, losing the brackets, cancelling NOTs over different parts, stopping at ¬A·¬C.", "Expression: ... Wrong answer: ... Mistake 1 (rule broken): ... Mistake 2: ... Correct working: ..."],
}

H["a12-t3-l06"] = {
 3: ["Start with the original expression and end with the shortest one.", "The first move is to factorise the two terms that share A."],
 5: ["This is one of the identities: X + ¬X·Y.", "X + ¬X·Y = X + Y."],
 6: ["Factorise the first two terms, then look at what is left.", "B·C·D + B·C·¬D = B·C. Then B·C + B is absorption."],
 8: ["Count the operators in ¬A·¬C and in ¬(A + C).", "AQA wants the form with fewer operators. ¬A·¬C has three, ¬(A + C) has two.", "The mark was not given because ..."],
 11: ["Check each line of working, then check the final line against the scheme.", "All the working is right, but the scheme rejects ¬A·¬C as a final answer.", "Working: ___ / 3 because ... Final answer: ___ / 1 because ... Total: ___ / 4"],
 12: ["Think about the method you used in Term 1 to compare two circuits.", "A truth table checks every possible input. If the outputs match on every row, the expressions are equivalent.", "You could ... This proves it because ..."],
 13: ["Loop through every character of e.", "Add 1 to count if the character is ¬, ., + or ^.", "<pre>foreach (char c in e)\n{\n    if (c == '¬' || c == '.' || c == '+' || c == '^') count++;\n}</pre>"],
 14: ["Find your answer to the past paper question and the mark scheme rules.", "Check each line in order and stop at the first wrong one. Then check whether the last line has the fewest operators.", "Question: ... My mark: ___ / 4 (answer ___, working ___) because ... Marks stop at line ... Habit to change: ..."],
}

H["a12-t3-l07"] = {
 5: ["Work out the exponent first, then move the point that many places.", "Exponent 0011 = 3, so move the point 3 places right: 0101.1 = 5.5."],
 6: ["The exponent starts with 1, so it is negative.", "1110 = −2, so move the point 2 places left: 0.0011 = 3/16."],
 7: ["The mantissa starts with 1, so it is negative. Its first bit is worth −1.", "Mantissa 1.011 = −1 + ¼ + ⅛ = −0.625. Exponent 0010 = 2, so multiply by 4."],
 10: ["Start by writing the number in binary with a point.", "Then move the point so the mantissa starts 0.1, and count how far it moved."],
 12: ["Compare each line of working with the method marks.", "Writing −23 as 101001 and then adding .01 treats the whole and the fraction separately. −23.25 should be made from +23.25 all at once.", "Method marks earned: ... Lost because ... Mark: ___ / 3"],
 13: ["Check the mantissa value, the exponent value, and the last sentence.", "1.011 = −1 + ¼ + ⅛ = −0.625. 1100 is two's complement, so it is −4. A negative exponent makes the number smaller, not positive.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["In fixed point, the number of bits after the point never changes.", "96 needs bits before the point and 0.078125 needs bits after it. Floating point moves the point using the exponent.", "In fixed point, ... so ... Floating point can store both because ..."],
 15: ["Do the exponent first: add up the place values of each bit.", "For the exponent the first bit is worth −2^(length−1). For the mantissa the first bit is −1, then ½, ¼ and so on.", "<pre>for (int i = 0; i < e.Length; i++)\n    if (e[i] == '1') exponent += (i == 0 ? -(int)Math.Pow(2, e.Length - 1) : (int)Math.Pow(2, e.Length - 1 - i));\nfor (int i = 0; i < m.Length; i++)\n    if (m[i] == '1') mantissa += (i == 0 ? -1 : Math.Pow(2, -i));</pre>"],
 16: ["Choose a value such as −5.75 or −3.125 (fractions made of halves, quarters and eighths).", "Correct method: write the positive value in binary, take two's complement of the whole thing, then normalise. The mistake does the whole number and the fraction separately.", "Question: ... Correct answer: ... Wrong answer: ... The wrong answer really stores ..."],
}

H["a12-t3-l08"] = {
 4: ["A normalised mantissa starts 0.1 (positive) or 1.0 (negative).", "If the first two bits are the same, a bit is wasted, so it isn't normalised."],
 5: ["Move the point right until the mantissa starts 0.1.", "One shift left, so take 1 off the exponent: 3 − 1 = 2."],
 6: ["A negative mantissa is normalised when it starts 1.0.", "Shift left until the first two bits are different, then take that many off the exponent."],
 7: ["Think about the bits at the start of an un-normalised mantissa.", "Normalising gives the most precision for the bits available, and gives each number one representation.", "Reason 1: ... Reason 2: ..."],
 8: ["Write 0.15625 in binary first.", "0.15625 = 0.00101. Move the point so it starts 0.1 and count the places moved.", "0.00101 = 0.101 × 2^___, so mantissa 0.1010000, exponent ___"],
 12: ["Check the direction the exponent moved.", "Shifting the mantissa left makes it bigger, so the exponent must go down to keep the same value.", "The mantissa mark is ___ because ... The exponent mark is ___ because ... Total: ___ / 2"],
 13: ["Check how many places to shift, which way the exponent goes, and the claim at the end.", "1.1110100 needs 3 shifts to reach 1.0100000. The exponent goes down by 3 to 1101. The teacher's answer changes the value.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["In two's complement, adding 1s to the left of a negative number keeps its value.", "11101 and 101 are both −3, so the extra 1s at the front add no information.", "Because 11101 and 101 both mean −3, ... so the leading 1s in 1.1101000 ..."],
 15: ["Keep shifting while the first two bits are the same.", "Each shift: drop the first bit, add a 0 at the end, and take 1 off e.", "<pre>while (m[0] == m[1] && m.Contains(\"1\") && m.Contains(\"0\"))\n{\n    m = m.Substring(1) + \"0\";\n    e--;\n}\nConsole.WriteLine(m + \" \" + ToBits(e));</pre>"],
 16: ["Start from a normalised number and un-normalise it on purpose.", "Shift the mantissa right and add 1 to the exponent each time (copy the sign bit for a negative). For a negative exponent, start with a small value such as 0.0625.", "Card 1: un-normalised ... normalised ... value before ... after ..."],
}

H["a12-t3-l09"] = {
 5: ["Largest value: biggest positive mantissa times the biggest exponent.", "Mantissa 0.11111111 = 255/256. Exponent 011 = 3, so multiply by 8."],
 6: ["The most negative value uses the most negative mantissa and the largest positive exponent.", "Mantissa 1.0000000 = −1. The largest 5-bit two's complement exponent is 01111.", "Most negative mantissa = ___ Largest exponent = ___ So the value is −1 × 2^___ = ___"],
 7: ["0.1 can't be stored exactly. Write it as a mantissa between 0.5 and 1 times a power of 2.", "0.1 = 0.8 × 2^−3. Find the 7-bit binary fraction closest to 0.8."],
 9: ["Write 12.765625 in binary first.", "Count how many bits from the first 1 to the last 1, then add the sign bit. Compare with the 8 bits you have."],
 11: ["Check the mantissa and the exponent the student chose.", "For the most negative number you want −1 times the biggest power of 2, so the exponent should be the largest positive one, 011111.", "The mantissa is ___ because ... The exponent should be ___ because ... Mark: ___ / 2"],
 12: ["Check each bullet: precision, what is stored as mantissa and exponent, and speed.", "Fixed point can be more precise for the same bits. Floating point uses mantissa and exponent. Fixed point calculations are faster.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Think about how many bits 100 needs before the point and 0.002 needs after it.", "With the point fixed, bits used for big numbers can't also be used for small ones.", "In 12-bit fixed point, ... Floating point copes because the exponent ..."],
 14: ["Largest exponent with e bits: 2^(e−1) − 1.", "Largest mantissa: 1 − 2^−(m−1). Most negative mantissa is −1. Both use the largest exponent.", "<pre>int maxExp = (int)Math.Pow(2, e - 1) - 1;\ndouble maxMant = 1 - Math.Pow(2, -(m - 1));</pre>"],
 15: ["The exponent sets the range and the mantissa sets the precision.", "To reach 60 you need an exponent of at least 6. Then check the gap between values near 60 with the mantissa bits left.", "Mantissa: ___ bits, exponent: ___ bits. Largest value: ... Gap near 60: ... Moving one bit the other way would ..."],
}

H["a12-t3-l10"] = {
 5: ["Absolute error = the difference between the true value and the stored value.", "1/3 = 0.33333..., so subtract 0.33203125 and ignore the sign."],
 6: ["Relative error = absolute error ÷ true value.", "Absolute error 0.5. Divide by 1000.5, then multiply by 100 for a percentage."],
 8: ["Count the binary digits.", "The point moves to just before the first 1, so the exponent is the number of digits."],
 10: ["Find the absolute error first, then divide by the true value.", "43 057 152 − 42 991 616 = 65 536. Divide by 43 057 152 and multiply by 100."],
 11: ["Use the same absolute error, 0.5, for a big number, a small number and a number near 1.", "Relative error = 0.5 ÷ value. It is tiny for 1000, huge for 0.6, and about 0.5 for values near 1.", "For large numbers, ... For small numbers, ... For numbers close to 1, ..."],
 12: ["Compare each step with the method marks, especially the exponent.", "The value has 26 binary digits, so the exponent is 26, not 25.", "Marks earned: ... Lost because ... Mark: ___ / 3"],
 13: ["Check the sign of the absolute error, what you divide by, and the percentage.", "Absolute error is a size, so no minus sign. Divide by the true value (1/3). Multiply by 100 for a percentage.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["Two positive numbers added together gave a negative answer.", "The result is too big for 8 bits, so it wraps into the sign bit. In floating point, overflow means the exponent is too big to store.", "This is overflow because ... In floating point, overflow happens when ..."],
 15: ["Absolute error first, then relative, then percentage.", "Use Math.Abs so a negative true value still gives a positive error.", "<pre>double abs = Math.Abs(trueValue - stored);\ndouble rel = abs / Math.Abs(trueValue);\ndouble percent = rel * 100;</pre>"],
 16: ["The largest value is just under 128 and the smallest positive is 1/512 in this format.", "Overflow: a result over 127. Underflow: a result closer to zero than 1/512. Rounding: a value such as 0.1.", "(a) ... (b) ... (c) ... Mark scheme: ..."],
}

H["y10-t1-l08"] = {
 5: ["Write the place values 128, 64, 32, 16, 8, 4, 2, 1 over the bits.", "Add up the place values that have a 1 under them."],
 6: ["Start with 128: it doesn't fit into 105, so write 0.", "64 fits (41 left), then 32 (9 left), then 8 (1 left), then 1."],
 7: ["Write the place values 128, 64, 32, 16, 8, 4, 2, 1 over the bits.", "Add up the place values that have a 1 under them."],
 9: ["You need the place values before you can compare anything.", "Work from the biggest place value down, and check at the end."],
 10: ["Count the patterns: 4 bits, each 0 or 1.", "2 × 2 × 2 × 2 = 16 patterns, from 0000 to 1111.", "A nibble can store ___ values. The smallest is ___ and the largest is ___. The largest is not 16 because ..."],
 11: ["Write 1 for on and 0 for off: 10011011.", "Add up the place values that have a 1: 128 + ..."],
 12: ["Check the place values, the adding up and the biggest number.", "Place values double: 1, 2, 4, 8 ... 64 + 4 + 2 = 70. A byte stores 0 to 255.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 13: ["Check the working and the answer against the two mark points.", "The working is right. Count the bits in the answer.", "Mark 1: ___ because ... Mark 2: ___ because ... Total: ___ / 2"],
 15: ["Find the largest number one byte can hold.", "8 bits store 0 to 255, so 256 needs a ninth bit.", "One byte can only store values from ___ to ___. Level 256 would need ..."],
 16: ["Convert each one to denary.", "Three of them are 10. Leading zeros don't change the value.", "The odd one out is ___ because ..."],
 17: ["Pick your own number between 1 and 255 and use it all the way through.", "Show the place values, how you subtract, why you keep leading zeros, and how you convert back to check.", "Step 1: Write the place values 128, 64, ... Step 2: ... Check: ..."],
}

H["y9-t1-l01"] = {
 3: ["Input: data going in. Process: the computer working something out. Output: what comes out to the customer.", "Scanning and sensors are inputs. Looking up and adding are processes. Screens and speakers are outputs."],
 6: ["Think about what you type or click when you shop online.", "Input: an item you search for. Process: working out the total. Output: the order confirmation.", "Input: ... Process: ... Output: ..."],
 8: ["An input is data, not an object.", "The book itself doesn't go into the computer. What data about the book is typed or scanned?", "This would not get the mark because ... A better answer is ..."],
 9: ["Start with what the player does.", "The game must read the button before it can move anything, and drawing the screen comes last."],
 10: ["Pick something you use every day: a microwave, a games console, a vending machine.", "Make the input data, not a device: \"the time typed in\", not \"the keypad\".", "System: ... Input: ... Process: ... Output: ..."],
 12: ["Think about planning a system before building it.", "It splits a system into parts, so you can work out what data is needed and what hardware is needed for each part.", "The IPO model is helpful because ... It also helps programmers to ..."],
 13: ["Check each sentence: is the thing named really an input, a process or an output?", "The fingerprint (data) is the input, not the reader. Showing a price is an output. Checking the balance is a process.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 14: ["For each answer, ask: does the user really put this in, or get this out?", "The user doesn't upload a video. The rating is typed in by the user, so it is an input, not an output.", "Input mark: ___ because ... Output mark: ___ because ... Total: ___ / 2"],
 15: ["Sort each one into input, process or output.", "Three of them are data going in.", "The odd one out is ___ because ..."],
 16: ["Imagine using the machine yourself, from walking up to it to leaving with a ticket.", "Inputs: the film chosen, number of tickets, payment. Processes: work out the price, check seats. Outputs: ticket printed, receipt.", "Inputs: ...\nProcesses: ...\nOutputs: ...\nHardware: ..."],
}

H["y9-t1-l02"] = {
 2: ["Sequence: steps in order. Selection: a choice. Iteration: something repeated.", "Look for words like 'if' (selection) and numbers of times or 'every' (iteration)."],
 4: ["Look back at the example in the information box.", "Output is what the program shows or sends out to the user.", "Output is ..."],
 5: ["Sequence: steps in order. Selection: a choice. Iteration: something repeated.", "Look for 'if' (selection) and 'every' or a number of times (iteration)."],
 7: ["Python cares about capital letters.", "Check the first word of the line.", "The error is ... The fixed line is:"],
 8: ["Check that every quote mark has a partner.", "Text in print needs a quote mark at the start and at the end.", "The error is ... The fixed line is:"],
 9: ["input() stores exactly what the user types.", "The question in the brackets is only shown on screen. It isn't stored."],
 10: ["Think about what happens when a program runs input().", "It shows a prompt, waits for the user to type, then stores what they typed in a variable.", "The input() function is used to ..."],
 11: ["Work out what is stored in name and animal first.", "print puts a space between each item separated by a comma."],
 12: ["Use one print() for each line.", "Text goes inside quote marks inside the brackets.", "<pre>print(\"Your name\")\nprint(\"Your form\")</pre>"],
 13: ["You need three print() lines.", "Put each piece of information in its own print().", "<pre>print(\"Address: ...\")\nprint(\"Phone: ...\")\nprint(\"Email: ...\")</pre>"],
 14: ["An empty print() makes a blank line.", "Print the name, then a blank line, and repeat.", "<pre>print(\"Maidstone\")\nprint()\nprint(\"Maidstone\")\n...</pre>"],
 15: ["One print() for each line of the song.", "Copy each line inside quote marks.", "<pre>print(\"First line of the song\")\nprint(\"Second line\")</pre>"],
 18: ["Store the time with input(), then use it in the last line.", "Put the variable after a comma in print, outside the quote marks.", "<pre>time = input(\"What time? \")\nprint(\"Southeast Railway wish to announce that\")\nprint(\"the London Express will depart\")\nprint(\"from platform 5 at\", time)</pre>"],
 19: ["You need two input() lines now: platform first, then time.", "Use both variables in the last print.", "<pre>platform = input(\"Which platform? \")\ntime = input(\"What time? \")\nprint(\"from platform\", platform, \"at\", time)</pre>"],
 20: ["The three constructs are sequence, selection and iteration. Check each answer is one of them.", "input is a function, not a construct. The lines run in order, so sequence is used too.", "Answer 1 gets ___ because ... Answer 2 gets ___ because ... Total: ___ / 2"],
 21: ["Look at your program line by line: what goes in, what happens, what comes out.", "Input: the time typed by the user. Process: joining it into the message. Output: the announcement on screen.", "Input: ... Process: ... Output: ..."],
 22: ["Use the sentence starters and give an everyday example for each idea.", "Sequence keeps steps in order, selection lets a program make choices, iteration repeats steps without copying code.", "These ideas are important for computer programs because they help to ..."],
}
