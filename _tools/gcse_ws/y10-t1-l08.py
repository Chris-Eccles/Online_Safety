# GCSE worksheet: Binary to denary and back (OCR J277 1.2.4). Two-year scheme of work, Year 10 Term 1 Lesson 8.
# Build with: python3 _tools/build_gcse_ws.py y10-t1-l08
# Misconceptions targeted (OCR examiners' reports 2022-2026): denary to binary is converted less accurately than
# binary to denary; leading zeros left off when 8-bit binary is asked for; smallest value given as 1, not 0;
# largest 8-bit value given as 256 or 127; number of values in n bits confused with the largest value.

TITLE = "Binary to denary and back"
SPEC = "OCR J277 1.2.4 Data storage: numbers"
LESSON = "Year 10 · Term 1 · Lesson 8"
MINUTES = 50

# Topic notes for the AI marker (what the prep and the lesson taught)
CONTEXT = (
    "Binary is base 2: each digit (bit) is 0 or 1. Computers use binary because their circuits are made of switches "
    "(transistors) with two states, on and off. In an 8-bit binary number the place values from right to left are "
    "1, 2, 4, 8, 16, 32, 64, 128: each place value is double the one to its right. Binary to denary: add the place values "
    "that have a 1 under them, e.g. 01000110 = 64 + 4 + 2 = 70. Denary to binary (subtraction method): start at 128; if "
    "the number is at least the place value write 1 and subtract it, otherwise write 0; move right and repeat for all "
    "8 places. Denary to binary (division method): repeatedly divide by 2 (DIV) and record the remainder (MOD); the "
    "remainders read from last to first give the binary number. 8 bits store 256 different values, 0 to 255 "
    "(00000000 to 11111111). n bits store 2 to the power n values, from 0 to 2^n - 1; a nibble (4 bits) stores 16 values, "
    "0 to 15. Leading zeros do not change the value (11010 = 00011010) but an answer asked for in 8-bit binary must "
    "show all 8 bits. 256 needs 9 bits (100000000) so cannot be stored in one byte. Check a conversion by converting "
    "the answer back. OCR J277 1.2.4 requires conversion of positive denary whole numbers 0-255 to binary of up to "
    "8 bits and back. Earlier lessons: units (bit, nibble = 4 bits, byte = 8 bits), Python arithmetic operators "
    "including MOD (%) and DIV (//), and selection with if/elif/else."
)

WS = {
 "intro": "Work through Check, Challenge and Apply, then finish with the Create task. Try each question without the prep page first, "
          "and check every conversion by converting your answer back.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["The smallest number you can store in 8 bits is 1.", False, "The smallest is 0, stored as 00000000. Examiners see 1 as a common wrong answer."],
     ["11010 and 00011010 have the same value.", True, "Leading zeros don't change the value. Both are 16 + 8 + 2 = 26."],
     ["Each place value in binary is double the one to its right.", True, "1, 2, 4, 8, 16, 32, 64, 128: every step to the left doubles."],
     ["8 bits can store 256 different values.", True, "0 to 255 is 256 values, because 0 counts as a value too."],
     ["The leftmost bit of an 8-bit number has a place value of 256.", False, "It is 128. 256 would need a ninth bit."],
     ["Computers use binary because denary is too hard for people to work with.", False, "Computers use binary because their circuits are switches with two states, on and off."]]},
   {"type": "match", "q": "Match each 8-bit binary number to its denary value.",
    "pairs": [["00000101", "5"], ["00010000", "16"], ["10000000", "128"], ["11111111", "255"]]},
   {"type": "mcq", "q": "What is the largest denary number that can be stored in 8 bits?",
    "options": ["127", "128", "255", "256"], "answer": 2,
    "why": "11111111 = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255. 256 is the number of different values, not the largest one."},
   {"type": "cloze", "q": "Complete the method for converting denary to binary.",
    "text": "Start at the {{largest}} place value, 128. If the number is at least that value, write a {{1}} and {{subtract}} the place value; "
            "otherwise write a {{0}}. Move one place to the {{right}} and repeat until all 8 bits are filled. Check by converting your answer {{back}} to denary.",
    "bank": ["smallest", "add", "left", "2"],
    "why": "This is the subtraction method. It always gives 8 bits, including any leading zeros."}]},

  {"stage": "challenge", "title": "Convert and explain", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "🔢 Binary to denary", "numeric": True, "marks": 1,
    "q": "Convert the binary number 10110110 into denary.", "accept": [182], "tol": 0,
    "why": "128 + 32 + 16 + 4 + 2 = 182."},
   {"type": "quick", "tag": "binary", "tagText": "🔢 Denary to binary", "marks": 1,
    "q": "Convert the denary number 105 into 8-bit binary.", "accept": ["01101001"],
    "why": "105 = 64 + 32 + 8 + 1, so 01101001. It needs the leading 0 to be 8 bits."},
   {"type": "quick", "tag": "binary", "tagText": "🔢 Binary to denary", "numeric": True, "marks": 1,
    "q": "Convert the binary number 01011101 into denary.", "accept": [93], "tol": 0,
    "why": "64 + 16 + 8 + 4 + 1 = 93."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "Convert the denary number 200 into 8-bit binary. Show your working.",
    "scheme": "Working that shows the method, e.g. place values 128 + 64 + 8 = 200, or repeated subtraction (200 - 128 = 72, 72 - 64 = 8, 8 - 8 = 0), "
              "or repeated division by 2 with remainders (1). Correct 8-bit answer 11001000 (1). A correct answer with no working gets 1 mark only."},
   {"type": "order", "q": "Put the steps for converting a denary number to 8-bit binary in order.", "first": "the first step",
    "items": ["Write out the place values 128, 64, 32, 16, 8, 4, 2, 1",
              "Compare the number with 128: write 1 and subtract 128 if it fits, otherwise write 0",
              "Repeat for each smaller place value, using what is left",
              "Keep any leading zeros so the answer has 8 bits",
              "Add the place values that have a 1 to check you get the number you started with"],
    "why": "Checking at the end catches slips, which OCR examiners recommend."},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Units of data (lesson 7)", "marks": 3,
    "q": "A nibble is 4 bits. State how many different values a nibble can store, give the smallest and largest denary values, and explain why the largest is not 16.",
    "scheme": "16 different values (2 x 2 x 2 x 2 / 2 to the power 4) (1). Smallest 0 (0000) and largest 15 (1111) (1). "
              "Explanation: 1111 = 8 + 4 + 2 + 1 = 15; one of the 16 values is 0, so the values run 0 to 15 (1)."}]},

  {"stage": "apply", "title": "Use it in new situations", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "🔢 Binary to denary", "numeric": True, "marks": 1,
    "q": "A row of eight lights shows a number in binary, with the left light worth 128. The lights are: on, off, off, on, on, off, on, on. What denary number is shown?",
    "accept": [155], "tol": 0, "why": "10011011 = 128 + 16 + 8 + 2 + 1 = 155."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This explanation has three mistakes. Find each one and write the correct version.",
    "text": "To convert 01000110 to denary, add the place values that have a 1. The place values from the right are 1, 2, 3, 4, 5, 6, 7, 8. "
            "The 1s are under 64, 4 and 2, so the answer is 68. A byte can store numbers up to 256.",
    "scheme": "Place values are 1, 2, 4, 8, 16, 32, 64, 128 / they double, not go up by 1 (1). 64 + 4 + 2 = 70, not 68 (1). "
              "The largest number a byte can store is 255, not 256 (1)."},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "Convert the denary number 77 into 8-bit binary. Show your working.", "origMarks": 2,
    "candidate": "64 + 8 + 4 + 1 = 77\n1001101",
    "shown": "Working showing the place values used, e.g. 64 + 8 + 4 + 1 (1). Correct 8-bit answer 01001101 (1).",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/2. Marks for the explanation: credits the working, 64 + 8 + 4 + 1, for the first mark (1). "
              "Withholds the second mark because the answer has 7 bits / is missing the leading 0, so it is not 8-bit binary (1).",
    "comment": "The working is correct and gets the first mark. The answer has only 7 bits: the question asks for 8-bit binary, so the leading 0 "
               "is needed for the second mark. OCR examiners report that candidates often lose marks this way."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · links back to MOD and DIV (lesson 5)", "marks": 4,
    "q": "Complete this Python program so it converts a denary number from 0 to 255 into 8-bit binary. Use MOD (%) and DIV (//).",
    "starter": "# Convert a denary number (0 to 255) into 8-bit binary\nnumber = int(input(\"Denary number: \"))\nbits = \"\"\nfor i in range(8):\n    # 1. use MOD to find the remainder when number is divided by 2\n    # 2. put that bit on the FRONT of bits\n    # 3. use DIV to divide number by 2\n    pass\nprint(bits)\n",
    "tests": [["77", "01001101"], ["255", "11111111"], ["0", "00000000"], ["6", "00000110"]],
    "scheme": "Uses number % 2 to get each bit (1). Adds each new bit to the front of the string, e.g. bits = str(number % 2) + bits (1). "
              "Uses number // 2 (or number = number // 2) to move on to the next place value (1). Loops 8 times so the output always has 8 bits, "
              "including leading zeros, and the program gives the right answers (1)."},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · Units of data (lesson 7)", "marks": 3,
    "q": "A game stores each player's level in one byte. The designer wants to add level 256. Explain why this will not work.",
    "scheme": "A byte is 8 bits (1). The largest value 8 bits can hold is 255 / 11111111 (1). 256 needs 9 bits (100000000), so it cannot be stored in one byte / "
              "the extra bit would be lost (1)."},
   {"type": "odd", "marks": 2, "q": "Which is the odd one out? Explain your choice.",
    "items": ["00001010", "1010", "10 in denary", "00010100"], "answer": 3,
    "why": "The other three all have the value ten. 00010100 is 16 + 4 = 20.",
    "scheme": "States that 00001010, 1010 and denary 10 all have the same value (ten) (1), and that 00010100 is 20, so it is different; "
              "leading zeros do not change a value (1 for the reason, combined with the correct choice)."}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 9,
    "q": "Write a short guide for a Year 9 student that teaches them how to convert a denary number into 8-bit binary and how to check their answer.",
    "criteria": ["Uses a worked example of your own (not 105, 200 or 77)", "Shows the place values 128 to 1",
                 "Explains why the answer must have 8 bits, including leading zeros", "Shows how to check the answer by converting it back"],
    "placeholder": "Step 1: ...",
    "scheme": "Correct worked example with a number of their own, converted to 8-bit binary (1). Place values 128, 64, 32, 16, 8, 4, 2, 1 shown and used (1). "
              "Explains leading zeros / why 8 bits must be shown (1). Shows a check by converting back to denary (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can convert binary numbers of up to 8 bits into denary',
 'Students can convert denary numbers from 0 to 255 into 8-bit binary, showing their working',
 'Students can work out how many different values a number of bits can store']
CORE = {1: [1, 2, 3, 5, 7, 11], 2: [4, 6, 8, 9], 3: [10, 15]}
HELP = {
 8: ['Write the place values across the top: 128 64 32 16 8 4 2 1.', 'Start at 128. Does 128 fit into 200? Yes, so write 1 and take it away: 200 − 128 = 72. Carry on with 64.', '<pre>128  64  32  16   8   4   2   1\n  1   1   0   0   _   _   _   _\n200 − 128 = 72, 72 − 64 = 8, 8 − 8 = ___</pre>'],
 14: ['Try it by hand for 6: 6 MOD 2 = 0, 6 DIV 2 = 3, 3 MOD 2 = 1, and so on. The remainders give the bits from right to left.', 'Inside the loop: find number % 2, put it on the front of bits, then do number = number // 2.', '<pre>for i in range(8):\n    bits = str(number % 2) + bits\n    number = ___</pre>'],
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
