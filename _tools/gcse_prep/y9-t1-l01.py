# GCSE prep: The IPO model (OCR J277 2.1.2, with links to 1.1.1). Three-year scheme of work, Year 9 Term 1 Lesson 1.
# Build with: python3 _tools/build_gcse_prep.py y9-t1-l01
# Examiners' reports (J277/02, 2022 and 2024): inputs must be precise ("keywords searched for", not "video");
# weaker answers rewrite the question instead of naming the raw data the user enters.
COURSE = "gcse3"
SPEC = "OCR J277 2.1.2 Inputs, processes and outputs"
LESSON = "Year 9 · Term 1 · Lesson 1"
VIDEO = ""          # e.g. "/gcse/video/y9-t1-l01.mp4" once the video is made

PAGE = {
 "title": "The IPO model", "tint": "#E8EEF6",
 "ranks": ["Button Presser", "Data Spotter", "System Tracer", "System Designer", "Systems Analyst"],
 "watch": {
  "heading": "Every system does three things", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "You type 7 × 6 into a calculator and press =. Which part is the <b>process</b>?",
              "options": ["Working out 7 × 6", "Pressing the 7, × and 6 keys", "42 appearing on the screen", "The battery"], "answer": 0,
              "right": "Correct. The keys are the input, the calculation is the process and 42 on the screen is the output.",
              "wrong": "Pressing keys puts data in and the screen shows the result. The process is the work done in between."},
  "definition": "<p>Every computer system can be broken into three stages. This is the <b>IPO model</b>:</p><ul>"
                "<li><b>Input:</b> data goes into the system (a key press, a tap, a scan, a reading from a sensor).</li>"
                "<li><b>Process:</b> the system does something with that data (calculates, compares, checks, decides, sorts, stores).</li>"
                "<li><b>Output:</b> a result comes out (on a screen, as sound, as a printout, or as something physical like cash).</li></ul>"
                "<p>Data always flows the same way: <b>Input → Process → Output</b>.</p>",
  "defcheck": {"q": "Which of these is an <b>output</b> from a satnav?", "options": ["A spoken instruction to turn left", "The destination postcode you type in", "Working out the quickest route", "Your GPS position"], "answer": 0,
               "right": "Correct. The postcode and GPS position are inputs; working out the route is the process.",
               "wrong": "An output is a result that comes out of the system for the user."}},
 "ideas": [
  {"tab": "Input, process, output", "heading": "What each stage does", "sub": "The same three stages, from a calculator to Amazon.",
   "learn": [
    {"t": "flow", "h": "Data flows one way", "steps": [["⌨️", "<b>Input</b><br>something is entered"], ["⚙️", "<b>Process</b><br>something is done with it"], ["🖥️", "<b>Output</b><br>a result comes out"]]},
    {"t": "read", "html": "<p>The model works for tiny systems and huge ones. A calculator takes key presses, does the sum and shows the answer. "
                          "An online shop takes your search words, finds matching products and shows a list. Both are input, process, output.</p>"
                          "<p>Many systems run the cycle again and again: a game reads the controller, updates the game world and draws a new frame, about sixty times a second.</p>"},
    {"t": "mistake", "html": "calling the <b>device</b> the input. The keyboard is an input <i>device</i>; the input is the <i>data</i>, such as the PIN 4821 or the word \"trainers\" typed into a search box."}],
   "checks": [
    {"type": "choice", "q": "A smart speaker hears \"play some music\" and starts playing a song. What is the <b>input</b>?", "options": ["The spoken words \"play some music\"", "The song playing", "Finding a song to play", "The speaker"], "answer": 0,
     "right": "Correct. The spoken command is the data that goes in.", "wrong": "The input is the data that goes into the system."},
    {"type": "order", "q": "Put the stages of using a vending machine in order.", "steps": ["You key in the code B4 and pay", "The machine checks the payment covers the price of B4", "It works out any change", "The drink drops and the change is returned"], "done": "Correct: input, then two processes, then the outputs."}]},
  {"tab": "Real systems", "heading": "Using IPO on real systems", "sub": "Name the actual data. The device is not enough.",
   "learn": [
    {"t": "compare", "h": "A cash machine (ATM)", "cols": [["Input", "⌨️", ["Card inserted (account number read)", "PIN typed on the keypad", "Amount chosen"]],
                                                              ["Process", "⚙️", ["Check the PIN matches the account", "Check there is enough money", "Take the amount off the balance"]],
                                                              ["Output", "💷", ["Cash dispensed", "Error message such as \"Insufficient funds\"", "Receipt printed"]]]},
    {"t": "compare", "h": "Two more", "cols": [["Online shopping", "🛒", ["<b>Input:</b> items in basket, delivery address, card details", "<b>Process:</b> total the basket, take the payment", "<b>Output:</b> order confirmation and email"]],
                                               ["Video game", "🎮", ["<b>Input:</b> the button the player presses", "<b>Process:</b> the game engine moves the character and checks for collisions", "<b>Output:</b> the new frame on screen and a sound"]]]},
    {"t": "tip", "html": "in the exam, be precise. OCR examiners gave no credit for \"video\" as the input to a video site, because users don't type in a video. "
                         "\"The name of the video searched for\" or \"the rating the user gives\" scored the mark."}],
   "checks": [
    {"type": "choice", "q": "A school system lets students book a laptop. Which is the most precise <b>input</b>?", "options": ["The student's ID number and the date needed", "A laptop", "The booking system", "The keyboard"], "answer": 0,
     "right": "Correct. It names the actual data the user enters.", "wrong": "Name the data the user types in, not an object or a device."},
    {"type": "choice", "q": "In an ATM, \"Insufficient funds\" appears on the screen. Which stage produced the decision to show it?", "options": ["Process", "Input", "Output", "Storage"], "answer": 0,
     "right": "Correct. The process stage compared the amount with the balance; the message itself is the output.", "wrong": "Something had to compare the amount with the balance first."}]},
  {"tab": "IPO and hardware", "heading": "Each stage has its own hardware", "sub": "The IPO model matches how a computer is built.",
   "learn": [
    {"t": "figure", "items": [["⌨️", "Input devices", "keyboard, mouse, touchscreen, microphone, card reader, sensors"], ["🧠", "Processor (CPU)", "runs the instructions, does calculations and makes decisions"], ["🖥️", "Output devices", "monitor, speakers, printer, cash dispenser, motors"]]},
    {"t": "read", "html": "<p>Programmers use the IPO model when they plan a new program. Before writing any code they decide:</p>"
                          "<ul><li>what inputs the program needs</li><li>what processing has to happen to those inputs</li><li>what outputs the user should get</li></ul>"
                          "<p>This is part of designing an algorithm, and the exam asks you to identify the inputs, processes and outputs for a problem.</p>"}],
   "checks": [
    {"type": "choice", "q": "Which piece of hardware carries out the <b>process</b> stage?", "options": ["The CPU", "The monitor", "The keyboard", "The printer"], "answer": 0,
     "right": "Correct. The CPU runs the instructions.", "wrong": "Which part runs instructions and does calculations?"},
    {"type": "choice", "q": "A programmer is planning a program that converts miles to kilometres. What should they decide first?", "options": ["The inputs, processes and outputs it needs", "The colour of the screen", "Which printer to buy", "How fast the CPU is"], "answer": 0,
     "right": "Correct: input a number of miles, multiply by 1.6, output the kilometres.", "wrong": "Planning starts with the IPO model."}]}],
 "labs": [
  {"kind": "ipo", "title": "Run a cash machine",
   "intro": "<p>Use the cash machine on the left. Watch the three boxes on the right: the inputs appear first, then the process stage runs its checks one at a time, then the output appears.</p>",
   "atm": {"pin": "1234", "balance": 60, "amounts": [10, 20, 50, 100]},
   "challenges": [
    {"text": "Take out £20. Watch the process stage work out the new balance.", "result": "cash"},
    {"text": "Make the process stage reject a wrong PIN.", "result": "pin"},
    {"text": "Ask for more money than the account holds.", "result": "funds"},
    {"text": "Get your card kept by the machine (wrong PIN three times in a row).", "result": "kept"}],
   "explain": [{"q": "The bank wants customers to be able to check their balance at the cash machine. Identify one input, one process and one output this new feature would need.", "m": 3,
                "scheme": "Input: e.g. choosing the 'check balance' option / the card and PIN (1). Process: e.g. look up the balance stored for the account / check the PIN matches (1). "
                          "Output: e.g. the balance shown on the screen / printed on a receipt (1). Each must be in the right stage and refer to the balance feature."}]}],
 "sort": {"heading": "Sort it: input, process or output?", "sub": "Each card is part of a system. Decide which stage it belongs to.",
  "a": "⌨️ Input", "b": "⚙️ Process", "c": "🖥️ Output", "hint": "Is data going in, being worked on, or coming out?",
  "cards": [["The PIN typed at a cash machine", "A", "Data the user enters."], ["Checking the PIN matches the account", "B", "A comparison: processing."],
            ["Cash coming out of the machine", "C", "The result for the user."], ["The word \"trainers\" typed into a shop's search box", "A", "The search words go in."],
            ["Finding every product that matches the search", "B", "Searching is processing."], ["A list of matching trainers on the screen", "C", "Shown to the user."],
            ["Adding up the prices in a basket", "B", "A calculation."], ["An order confirmation email", "C", "Sent out at the end."],
            ["A temperature reading from a sensor", "A", "Sensors give input data."], ["Deciding whether to switch the heating on", "B", "A decision is processing."],
            ["The heating switching on", "C", "The physical result."], ["Pressing the jump button on a controller", "A", "The player's action goes in."]]},
 "quiz": [
  ["IPO stands for…", ["Input, Process, Output", "Input, Program, Output", "Information, Process, Output", "Input, Process, Operate"], "The three stages of every system."],
  ["Which stage does the CPU carry out?", ["Process", "Input", "Output", "None of them"], "It runs the instructions."],
  ["A printed receipt is…", ["An output", "An input", "A process", "A device"], "It comes out of the system."],
  ["Checking whether a password is correct is…", ["A process", "An input", "An output", "Storage"], "It is a comparison."],
  ["Which is the most precise input for a music app?", ["The name of the song searched for", "Music", "A phone", "The speaker"], "Name the actual data entered."],
  ["A touchscreen is…", ["An input device (and an output device)", "A processor", "Only an output device", "A process"], "You tap it and it also displays."],
  ["Which is an input to a self-checkout?", ["The barcode scanned", "The total shown", "Adding up prices", "The receipt"], "The scanner reads the barcode."],
  ["Working out the quickest route in a satnav is…", ["A process", "An input", "An output", "A device"], "A calculation."],
  ["Programmers use the IPO model to…", ["Plan what a program needs before coding", "Make programs run faster", "Choose a programming language", "Fix broken hardware"], "It is a design tool."],
  ["Data flows through a system in the order…", ["Input → Process → Output", "Process → Input → Output", "Output → Process → Input", "Input → Output → Process"], "Always the same direction."]],
 "exam": [
  {"m": 3, "q": "A cinema has a self-service machine that sells tickets. Identify <b>one</b> input, <b>one</b> process and <b>one</b> output for the machine.",
   "scheme": "Input: e.g. film chosen / number of tickets / seat chosen / card details (1). Process: e.g. calculate the total cost / check seats are free / take payment (1). "
             "Output: e.g. ticket printed / total cost shown / confirmation message (1). Must be precise data or actions, not devices; one mark per correct stage."},
  {"m": 2, "q": "A student says: \"The input to a satnav is the keyboard.\" Explain why this answer would not get the mark.",
   "scheme": "The keyboard is an input device, not the input / not data (1). The input is the data entered, e.g. the destination postcode (1)."},
  {"m": 2, "q": "State which hardware component carries out the process stage of a computer system and describe what it does.",
   "scheme": "The CPU / processor (1). It runs / executes instructions, does calculations or makes decisions / comparisons on the input data (1)."},
  {"m": 3, "q": "Explain why programmers use the IPO model when designing a new program.",
   "scheme": "It helps them decide what inputs the program needs (1), what processing must happen to the data (1), and what outputs the user should get (1). "
             "Also credit: breaks the problem into smaller parts / makes sure nothing is missed before coding."}],
 "flips": [["IPO model", "Input → Process → Output: the three stages of every computer system."],
           ["Input", "Data entering the system, e.g. a PIN, a search word, a sensor reading."],
           ["Process", "What the system does with the data: calculate, compare, check, decide, sort."],
           ["Output", "The result that comes out: on screen, as sound, printed, or physical (cash)."],
           ["Input device", "Hardware that captures input: keyboard, mouse, touchscreen, card reader, sensor."],
           ["CPU", "The processor: runs instructions and carries out the process stage."],
           ["Output device", "Hardware that presents output: monitor, speakers, printer."],
           ["Be precise", "Name the data (\"the PIN entered\"), not the device (\"the keypad\")."]],
 "think": {"q": "Pick a system you used today that is not in this prep (a school lunch till, a lift, a phone app…). In two or three sentences, describe its input, process and output. Name the actual data at each stage.",
           "keys": ["input", "process", "output", "data", "check", "calculate", "screen", "cpu"]}
}
