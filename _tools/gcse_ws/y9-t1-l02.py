# GCSE worksheet: Sequence, selection, iteration; print() and input() (OCR J277 2.2.1). Three-year scheme, Year 9 Term 1 Lesson 2.
# Build with: python3 _tools/build_gcse_ws.py y9-t1-l02
# Misconceptions targeted (OCR J277/02 examiners' reports 2023-2025): naming inputs, variables or function calls when asked which
# constructs a program uses; mixing up selection (choose once) and iteration (repeat). Beginner errors: Print with a capital P
# (NameError), a string with no closing quote (SyntaxError), believing input() returns a number.
COURSE = "gcse3"
TITLE = "Sequence, selection, iteration and your first programs"
SPEC = "OCR J277 2.2.1 Programming fundamentals"
LESSON = "Year 9 · Term 1 · Lesson 2"
MINUTES = 60

RUNS = {"name": "Runs without errors", "input": "", "expect": "", "contains": True}
def prints(n, what):
    return {"name": f"Uses at least {n} print() lines", "mustUse": "(?:print\\s*\\((?:(?!print)[\\s\\S])*){" + str(n) + "}", "hint": f"You need {what}."}

CONTEXT = (
    "Year 9, second GCSE lesson (three-year course), Python. The three programming constructs are sequence (instructions carried out in "
    "order, one after another), selection (a choice: a condition is checked and the program takes one path or another, if/elif/else) and "
    "iteration (repeating steps a set number of times, for, or until a condition is met, while). Examples: following a recipe in order = "
    "sequence; if the light is green drive, if red stop = selection; brushing hair 100 times = iteration. When asked which constructs a "
    "program uses, the only valid answers are sequence, selection and iteration, not inputs, variables or print. Output means data the "
    "program sends out to the user, e.g. text on the screen. print() displays output; each print() starts a new line; print() on its own "
    "prints a blank line; text in quotation marks is a string. Python is case sensitive: Print(...) gives a NameError and must be print. "
    "print(\"Hello World) is missing the closing quotation mark, a SyntaxError; fix: print(\"Hello World\"). input() pauses the program, shows "
    "the prompt in the brackets, waits for the user to type and press Enter, and returns what they typed as a string (even digits); it is "
    "usually stored in a variable, a named place in memory, e.g. city = input(\"Which city? \") stores \"London\" if the user types London. "
    "Input -> process -> output from lesson 1 applies: input() is input, storing/joining is processing, print() is output. "
    "Code tasks are checked by running them; accept any working code that meets the task."
)

WS = {
 "intro": "Work through Check, Challenge and Apply, then finish with the Create task. In the code tasks, press Run to try your program and Check to test it. "
          "If a program uses input(), type your answers in the program input box, one per line.",
 "sections": [
  {"stage": "check", "title": "The big ideas", "qs": [
   {"type": "cloze", "q": "Part 1: complete the definitions.",
    "text": "{{Sequence}} means doing steps in order, one after another. {{Selection}} means making a choice based on a {{condition}}. "
            "{{Iteration}} means repeating steps until a condition is met or a set number of {{times}}.",
    "bank": ["Output", "variable", "Input"],
    "why": "Sequence, selection and iteration are the three programming constructs in the OCR specification."},
   {"type": "sort", "q": "Part 2: spot the concept. Sort each example into sequence, selection or iteration.", "bins": ["Sequence", "Selection", "Iteration"],
    "items": [["Reading a recipe and following each step in order", 0, "One step after another."],
              ["If the traffic light is green, drive; if red, stop", 1, "The colour of the light decides."],
              ["Brushing your hair 100 times before bed", 2, "Repeated a set number of times."],
              ["Deciding whether to wear a coat depending on the weather", 1, "The weather is the condition."],
              ["Counting how many star jumps you can do in one minute", 2, "Repeated until the minute is up."],
              ["Getting dressed: underwear → shirt → trousers → shoes", 0, "A fixed order."]]},
   {"type": "tfn", "q": "Section A: understanding input(). True, false or not sure?",
    "statements": [
     ["input() is used to get data from a user.", True, "It waits for the user to type something and press Enter."],
     ["input() always returns an integer.", False, "It always returns a string, even if the user types digits."],
     ["You can add a prompt inside the brackets.", True, "e.g. input(\"What is your name? \") shows the question first."],
     ["The program carries on without waiting for a response.", False, "input() pauses the program until the user presses Enter."],
     ["Print(\"Hi\") and print(\"Hi\") do the same thing in Python.", False, "Python is case sensitive. Print with a capital P gives a NameError."]]},
   {"type": "written", "marks": 1, "q": "What is output?",
    "scheme": "Data / information that a program sends out to the user, e.g. text displayed on the screen by print() (1)."}]},

  {"stage": "challenge", "title": "Use the ideas", "qs": [
   {"type": "sort", "q": "Part 3: everyday sorting. Choose the correct construct for each situation.", "bins": ["Sequence", "Selection", "Iteration"],
    "items": [["Checking your emails every morning before breakfast", 2, "The same task repeated every day."],
              ["If you score more than 80% on a test, you get a certificate", 1, "The score is the condition."],
              ["Filling out a form one question at a time", 0, "Questions answered in order."],
              ["Watering plants every day for a week", 2, "Repeated 7 times."],
              ["If it's your birthday, you get cake; if not, no cake", 1, "Two possible outcomes."],
              ["Making a sandwich: butter bread → add filling → cut in half", 0, "Steps in a fixed order."]]},
   {"type": "written", "marks": 3, "q": "Part 4: create your own. Write one everyday example of your own for each construct, labelled Sequence, Selection and Iteration. Don't reuse examples from this sheet.",
    "scheme": "A new sequence example with steps in a fixed order (1). A new selection example with a clear condition deciding what happens (1). "
              "A new iteration example that repeats a set number of times or until a condition is met (1). No marks for examples copied from the sheet."},
   {"type": "fix", "marks": 2, "q": "Find the error in Example 1 and write the fixed line.",
    "text": "<pre>Print (\"Hello World\")</pre>",
    "scheme": "Error: Print has a capital P; Python is case sensitive / Print is not recognised, so a NameError (1). Fix: print(\"Hello World\") (1). The space before the bracket does not matter."},
   {"type": "fix", "marks": 2, "q": "Find the error in Example 2 and write the fixed line.",
    "text": "<pre>print(\"Hello World)</pre>",
    "scheme": "Error: the closing quotation mark is missing / the string is not closed, so a SyntaxError (1). Fix: print(\"Hello World\") (1)."},
   {"type": "quick", "marks": 1, "q": "Section B: the user types London when this runs. What will be stored in city?<pre>city = input(\"Which city do you live in? \")</pre>",
    "accept": ["London", "\"London\"", "'London'"], "why": "The prompt is only shown on screen. The variable stores what the user types: London."},
   {"type": "written", "marks": 2, "q": "What is the purpose of the input() function?",
    "scheme": "To get data from the user / let the user type something in (1). It pauses the program until Enter is pressed and returns what was typed (as a string), usually stored in a variable (1)."},
   {"type": "quick", "marks": 1, "q": "Predict the output. The user enters Bruno and then dog.<pre>name = input(\"What is your pet called? \")\nanimal = input(\"What kind of animal is it? \")\nprint(name, \"is a\", animal)</pre>",
    "accept": ["Bruno is a dog"], "why": "print() puts a space between each item separated by a comma: Bruno is a dog."}]},

  {"stage": "apply", "title": "Write programs", "qs": [
   {"type": "code", "tag": "code", "tagText": "💻 Output · Task 1", "marks": 2,
    "q": "Write a program that displays your name on one line and your registration group on the next line.",
    "starter": "# Your name and date\n", "tests": [RUNS, prints(2, "one print() for each line")],
    "scheme": "Uses print() to output the name (1) and a second print() for the registration group on a new line (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Output · Task 2", "marks": 2,
    "q": "Write a program that displays, on separate lines, the school address, the telephone number and the email address.",
    "starter": "# Your name and date\n", "tests": [RUNS, prints(3, "a print() for the address, the phone number and the email")],
    "scheme": "Three or more print() lines (1) that show an address, a phone number and an email address, each on its own line (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Output · Task 3", "marks": 2,
    "q": "Display the name of your village or town four times, each on a new line, with a blank line between each one.",
    "starter": "# Your name and date\n", "tests": [RUNS, prints(7, "four print() lines for the name and three empty print() lines")],
    "scheme": "The town name printed four times (1) with a blank line between each, e.g. print() on its own (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Output · Task 4", "marks": 2,
    "q": "Write a program that displays the words of the school song, line by line (at least the first verse).",
    "starter": "# Your name and date\n", "tests": [RUNS, prints(4, "one print() for each line of the song")],
    "scheme": "Uses a print() for each line of the song (1); runs without errors, with each line on a new line (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Input · Name greeting", "marks": 2,
    "q": "Write a program that asks for the user's name and displays Hello followed by their name, e.g. Hello Fred. Add a comment explaining each line.",
    "starter": "# Your name and date\n", "tests": [["Fred", "Hello Fred"], ["Aisha", "Hello Aisha"], {"name": "Uses input()", "mustUse": "input\\s*\\(", "hint": "Use input() to ask for the name."}],
    "scheme": "Uses input() to get the name and stores it in a variable (1). Outputs Hello followed by the name using print() (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Input · Name and birthday", "marks": 3,
    "q": "Write a program that asks for the user's name and then their birthday, and displays a message like:<pre>Hello Fred, your birthday is 12/3/1988</pre>",
    "starter": "# Your name and date\n",
    "tests": [["Fred\n12/3/1988", "Hello Fred"], ["Fred\n12/3/1988", "your birthday is 12/3/1988"], ["Mia\n1/9/2012", "your birthday is 1/9/2012"]],
    "scheme": "Asks for the name with input() (1). Asks for the birthday with input() (1). Outputs one message containing both, e.g. Hello Fred, your birthday is 12/3/1988 (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Input · Train announcement", "marks": 3,
    "q": "Write a program that asks for a time (e.g. 10:30 am) and displays:<pre>Southeast Railway wish to announce that\nthe London Express will depart\nfrom platform 5 at &lt;time&gt;</pre>",
    "starter": "# Your name and date\n",
    "tests": [["10:30 am", "Southeast Railway wish to announce that"], ["10:30 am", "the London Express will depart"], ["10:30 am", "from platform 5 at 10:30 am"], ["4:15 pm", "platform 5 at 4:15 pm"]],
    "scheme": "Uses input() to ask for the time and stores it (1). Prints the three lines of the announcement on separate lines (1). The last line ends with the time the user entered (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Input · Custom announcement", "marks": 3,
    "q": "Change the train program so it asks for the platform number first, then the time, and uses both in the announcement.",
    "starter": "# Your name and date\n",
    "tests": [["3\n9:15 am", "from platform 3 at 9:15 am"], ["12\n6:40 pm", "from platform 12 at 6:40 pm"], ["7\n11:00 am", "Southeast Railway wish to announce that"]],
    "scheme": "Asks for the platform number with input() (1) and the time with input() (1). Both inputs appear in the right places in the announcement (1)."},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question about the program below:",
    "original": "Identify the two programming constructs used in this program.<pre>score = int(input(\"Enter your score: \"))\nif score &gt; 80:\n    print(\"Certificate!\")\nelse:\n    print(\"Keep going\")</pre>", "origMarks": 2,
    "candidate": "1. input\n2. selection",
    "shown": "Sequence (1). Selection (1). Iteration is not used.",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/2. Marks for the explanation: selection is correct / the if statement is selection, so 1 mark (1). "
              "'input' is not a programming construct; the second construct is sequence, so no mark for it (1).",
    "comment": "Selection gets a mark. Input is a function, not a construct: the three constructs are sequence, selection and iteration, and this program uses sequence and selection. "
               "OCR examiners report that many candidates lose this mark by naming inputs or variables."},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · the IPO model (lesson 1)", "marks": 3,
    "q": "Use the IPO model from lesson 1 to describe your train announcement program.",
    "scheme": "Input: input() lets the user type the time (and platform) (1). Process: the data is stored in a variable / put into the announcement text (1). "
              "Output: print() displays the announcement on the screen (1)."}]},

  {"stage": "create", "title": "Part 5: extension challenge", "qs": [
   {"type": "create", "marks": 4, "rows": 7,
    "q": "Explain why sequence, selection and iteration are important for computer programs. You can use the sentence starters below.",
    "criteria": ["\"These ideas are important for computer programs because they help to …\"", "\"Without these concepts, programs might …\"",
                 "\"They ensure that programs can …\"", "\"Using these ideas allows programmers to …\""],
    "placeholder": "These ideas are important for computer programs because they help to ...",
    "scheme": "Sequence: instructions must run in the right order or the result is wrong (1). Selection: lets a program make decisions / respond differently to different inputs (1). "
              "Iteration: lets a program repeat steps without writing the code again / handle any amount of data (1). Overall point, e.g. every program is built from these three, "
              "without them programs could only do one fixed thing (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can explain sequence, selection and iteration using everyday examples',
 'Students can write programs that output text with print()',
 'Students can use input() to get data from the user and store it in a variable']
CORE = {1: [1, 2, 5, 6], 2: [4, 7, 8, 12, 13, 14], 3: [3, 9, 10, 11, 16, 17]}
HELP = {
 6: ['Think about your morning: what do you always do in the same order, what do you decide, and what do you repeat?', 'Sequence: steps in a fixed order. Selection: a choice that depends on a condition (if ... then ...). Iteration: repeating something.', '<pre>Sequence: getting ready for school: ___ → ___ → ___\nSelection: if it is ___, I ___\nIteration: I ___ every ___</pre>'],
 16: ['Your program needs two lines: one to ask for the name and one to say hello.', 'name = input("What is your name? ") stores what the user types. print() can show two things if you put a comma between them.', '<pre>name = input("What is your name? ")\nprint("Hello", ___)</pre>'],
 17: ['You need two input() lines, each stored in its own variable, then one print().', 'Store the name in name and the birthday in birthday. In print(), put commas between the text and the variables.', '<pre>name = input("What is your name? ")\nbirthday = input("When is your birthday? ")\nprint("Hello", ___ + ",", "your birthday is", ___)</pre>'],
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
