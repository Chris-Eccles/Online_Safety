# GCSE worksheet: The IPO model (OCR J277 2.1.2, links to 1.1.1). Three-year scheme of work, Year 9 Term 1 Lesson 1.
# Build with: python3 _tools/build_gcse_ws.py y9-t1-l01
# Misconceptions targeted (OCR J277/02 examiners' reports 2022 and 2024): naming a device or object instead of the data
# ("video" or "keyboard" as the input); restating the question instead of naming raw inputs; mixing up the decision
# (process) with the message it produces (output).
COURSE = "gcse3"
TITLE = "The IPO model"
SPEC = "OCR J277 2.1.2 Inputs, processes and outputs"
LESSON = "Year 9 · Term 1 · Lesson 1"
MINUTES = 50

CONTEXT = (
    "This is the first GCSE lesson (Year 9, three-year course). All computer systems can be broken into three stages: Input, Process "
    "and Output (the IPO model). Input: data entering the system, e.g. a PIN, a search word, a button press, a sensor reading. Process: "
    "what the system does with the data, e.g. calculate, compare, check, decide, search, sort, store. Output: the result that comes out, "
    "e.g. text or images on a screen, sound, a printout, cash. Data flows Input -> Process -> Output. Simple systems (a calculator) and "
    "complex systems (Amazon, flight booking) follow the same structure. ATM: input = card inserted, PIN, amount chosen; process = check "
    "the PIN matches, check there is enough money, update the balance; output = cash, error message such as 'Insufficient funds', receipt. "
    "Online shopping: enter order and payment -> payment processed -> confirmation shown. Video game: button pressed -> game engine "
    "updates -> graphics displayed. Hardware link: input stage -> input devices (keyboard, mouse, touchscreen, card reader, sensors); "
    "process stage -> CPU (runs instructions, calculations, decisions); output stage -> output devices (monitor, speakers, printer). "
    "Programmers use IPO when designing a system to decide what inputs are needed, what processing will happen and what outputs should be "
    "produced. OCR examiners require precise inputs: the data entered ('name of the video searched for'), not an object or device "
    "('video', 'keyboard'). A device is not an input; it captures the input. A decision such as 'is the PIN correct?' is processing; the "
    "message shown as a result is output. Students are Year 9 and new to GCSE: mark fairly for their level but expect precise terms."
)

WS = {
 "intro": "Work through Check, Challenge and Apply, then finish with the Create task. Be precise: name the actual data at each stage, not the device.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "match", "q": "Task A: match each letter of the IPO model to its meaning.",
    "pairs": [["I: Input", "Data entering the system"], ["P: Process", "What the system does with the data"], ["O: Output", "The result that comes out of the system"]]},
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["Only complex systems such as Amazon follow the IPO model.", False, "Every computer system does, from a calculator to a flight booking system."],
     ["A keyboard is an input.", False, "A keyboard is an input device. The input is the data typed on it."],
     ["The CPU carries out the process stage.", True, "It runs the instructions, does the calculations and makes the decisions."],
     ["Checking whether a PIN is correct is part of the output stage.", False, "Checking is processing. The message shown afterwards is the output."],
     ["In the IPO model, data flows input, then process, then output.", True, "Always in that direction."],
     ["A printed receipt is an output.", True, "It comes out of the system for the user."]]},
   {"type": "sort", "q": "Sort each part of a supermarket self-checkout into its IPO stage.", "bins": ["Input", "Process", "Output"],
    "items": [["The barcode of a tin of beans being scanned", 0, "Data read into the system."], ["Looking up the price of the product", 1, "Searching stored data."],
              ["Adding the price to the running total", 1, "A calculation."], ["The total shown on the screen", 2, "Shown to the customer."],
              ["The weight of the bag in the bagging area", 0, "A sensor reading."], ["\"Unexpected item in bagging area\" spoken aloud", 2, "Sound coming out."]]},
   {"type": "mcq", "q": "Which hardware component carries out the process stage?", "options": ["Monitor", "CPU (processor)", "Keyboard", "Printer"], "answer": 1,
    "why": "The CPU runs instructions, does calculations and makes decisions."}]},

  {"stage": "challenge", "title": "Apply the IPO model", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Task B: a cash machine (ATM). Give one input, one process and one output for the ATM. Label each one.",
    "scheme": "Input: e.g. card inserted / PIN entered / amount chosen (1). Process: e.g. check the PIN matches the account / check there is enough money / "
              "take the amount off the balance (1). Output: e.g. cash dispensed / error message such as 'Insufficient funds' / receipt printed (1). "
              "Each must be in the correct stage; a device on its own (keypad, screen) does not get the mark."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Task B: an online shopping system. Give one input, one process and one output. Label each one.",
    "scheme": "Input: e.g. items added to the basket / delivery address / card details / search words (1). Process: e.g. calculate the total / take or check the payment / "
              "check the item is in stock (1). Output: e.g. order confirmation on screen / confirmation email / receipt (1)."},
   {"type": "multi", "q": "A music app plays a song when you search for it. Select every answer that is a precise <b>input</b>.",
    "options": ["The name of the song typed in", "The song playing", "A touchscreen", "The artist's name typed in", "Music", "Finding the song in the library"], "correct": [0, 3],
    "why": "Only typed data counts as a precise input. A touchscreen is a device, 'music' is too vague, finding the song is a process and the song playing is an output."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "A student wrote: \"The input to a school's online library system is a book.\" Explain why this would not get the mark, and write a better answer.",
    "scheme": "The user does not put a book into the system / a book is an object, not data entered (1). A precise input, e.g. the title of the book searched for / "
              "the student's library number / the book's ISBN or barcode scanned (1)."},
   {"type": "order", "q": "Put what happens in a video game in order, from the player's action to what they see.", "first": "the first step",
    "items": ["The player presses the jump button", "The game reads which button was pressed", "The game engine moves the character up and checks for collisions",
              "The new frame is drawn on the screen"],
    "why": "Input (button), then processing (reading it, updating the game), then output (the frame)."}]},

  {"stage": "apply", "title": "Think hard", "qs": [
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Task B: your own example. Choose a system not used anywhere on this sheet. Name it and give one input, one process and one output.",
    "scheme": "A named system not already used on the sheet (no ATM, online shop, self-checkout, video game, music app, library) with a correct precise input (1), "
              "a correct process that acts on that input (1), and a correct output that results from the process (1)."},
   {"type": "written", "tag": "link", "tagText": "↺ Links forward · the CPU (1.1)", "marks": 3,
    "q": "Task C: how does the IPO model relate to how a computer is built (its hardware)? Give an example device for each stage.",
    "scheme": "The input stage is done by input devices, e.g. keyboard / mouse / touchscreen / sensor (1). The process stage is done by the CPU, which runs instructions / "
              "does calculations / makes decisions (1). The output stage is done by output devices, e.g. monitor / speakers / printer (1)."},
   {"type": "written", "marks": 3,
    "q": "Task C: why is it helpful to describe computer systems using the IPO model?",
    "scheme": "Any three: it breaks a system into smaller parts that are easier to understand (1); it shows how data flows through a system (1); "
              "it works for any system, simple or complex (1); programmers use it to plan a new system: what inputs are needed, what processing, what outputs (1); "
              "it helps check nothing has been missed before coding (1)."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This description of a school lunch till has three mistakes. Find each one and correct it.",
    "text": "When a student taps their fingerprint, the fingerprint reader is the input. The till then shows the price of the meal on the screen, which is a process. "
            "It checks the student has enough money on their account, which is an output. Finally it takes the money off the balance, which is processing.",
    "scheme": "The input is the fingerprint data / the student's fingerprint, not the reader, which is a device (1). Showing the price on the screen is an output, not a process (1). "
              "Checking the student has enough money is a process, not an output (1)."},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "A video streaming website lets users search for videos and give each video a rating. Identify one input and one output for the website.", "origMarks": 2,
    "candidate": "Input: a video\nOutput: the rating",
    "shown": "Input: e.g. the keywords / name of the video searched for, the rating the user gives (1). Output: e.g. the list of matching videos, the video playing, the average rating shown (1).",
    "exMark": 0,
    "scheme": "1 mark is given automatically for choosing 0/2. Marks for the explanation: 'a video' is not precise / users don't put a video in, so no input mark (1). "
              "The rating is given by the user so it is an input, not an output / the answer would need e.g. 'the average rating shown' for the output mark (1).",
    "comment": "OCR examiners reported this exact problem: 'video' is not an input because the user doesn't upload a video. The rating is something the user enters, so it is an input. "
               "Precise answers such as 'the name of the video searched for' scored."},
   {"type": "odd", "marks": 2, "q": "Which is the odd one out? Explain your choice.",
    "items": ["A PIN typed on a keypad", "A temperature from a sensor", "A barcode being scanned", "A total shown on a screen"], "answer": 3,
    "why": "The other three are inputs. A total shown on a screen is an output.",
    "scheme": "States that the PIN, the temperature and the barcode are all inputs / data going into a system (1), and the total on the screen is an output (1 for the reason, with the correct choice)."}]},

  {"stage": "create", "title": "Design a system", "qs": [
   {"type": "create", "marks": 4, "rows": 8,
    "q": "A cinema wants a machine in the foyer that sells tickets without staff. Plan it with the IPO model before any code is written.",
    "criteria": ["At least three precise inputs (data, not devices)", "At least two processes that use those inputs", "At least two outputs for the customer",
                 "The hardware you would need for each stage"],
    "placeholder": "Inputs: ...\nProcesses: ...\nOutputs: ...\nHardware: ...",
    "scheme": "Three precise inputs, e.g. film chosen, number of tickets, seats chosen, card details (1). Two processes that use those inputs, e.g. calculate the total cost, "
              "check the seats are free, take the payment (1). Two outputs, e.g. tickets printed, total shown, confirmation / receipt (1). Hardware matched to stages, e.g. "
              "touchscreen / card reader for input, CPU for processing, screen / ticket printer for output (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Double it", "marks": 2,
    "q": "This program has an input, a process and an output. Change the process line so the program outputs double the number typed in. Run it to test it.",
    "starter": "# Input, process, output\nnumber = int(input(\"Number: \"))\nanswer = number          # change this line so the answer is double the number\nprint(answer)\n",
    "tests": [["4", "8"], ["21", "42"], ["150", "300"]],
    "scheme": "Changes the process line to multiply the input by 2 or add it to itself (1). The program still takes the input and outputs the answer (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can describe the input, process and output stages of a system', "Students can link the IPO model to a computer's hardware"]
CORE = {1: [1, 2, 3, 5, 6, 7, 8], 2: [4, 9, 11]}
HELP = {
 5: ['Imagine using a cash machine step by step. What do you put in, what does the machine work out, and what comes out?', 'Input is what the user gives it (card, PIN, amount). Process is what the computer checks or works out. Output is what the user gets back.', '<pre>Input: the user types their ___\nProcess: the ATM checks ___\nOutput: the ATM gives out ___</pre>'],
 11: ['Think of one device for each stage: something you type or click with, the part that does the thinking, and something that shows or plays the result.', 'Input devices: keyboard, mouse. The process stage is done by the CPU. Output devices: monitor, speakers, printer.', '<pre>Input stage: done by input devices, e.g. ___\nProcess stage: done by the ___\nOutput stage: done by output devices, e.g. ___</pre>'],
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
 17: ['Only the middle line needs to change.', 'Double means two lots of the number. The sign for multiply is *', 'answer = number * ___'],
}
