# GCSE prep: Sequence, selection and iteration; print() and input() (OCR J277 2.2.1). Three-year scheme, Year 9 Term 1 Lesson 2.
# Build with: python3 _tools/build_gcse_prep.py y9-t1-l02
# Examiners' reports (J277/02, 2023-2025): asked to name the constructs used in a program, many candidates named inputs,
# function calls or variables instead of sequence, selection and iteration. Link the technical terms to real code.
COURSE = "gcse3"
SPEC = "OCR J277 2.2.1 Programming fundamentals"
LESSON = "Year 9 · Term 1 · Lesson 2"
VIDEO = ""

PAGE = {
 "title": "Sequence, selection, iteration and your first programs", "tint": "#E8EEF6",
 "ranks": ["Hello Worlder", "Step Follower", "Decision Maker", "Loop Master", "Programmer"],
 "watch": {
  "heading": "Three building blocks", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "Your morning routine is: get up, shower, get dressed. If it is raining, take a coat. Brush your teeth for 2 minutes. Which part is a <b>decision</b>?",
              "options": ["If it is raining, take a coat", "Get up, shower, get dressed", "Brush your teeth for 2 minutes", "None of it"], "answer": 0,
              "right": "Correct. That step only happens when a condition is true. That is selection.",
              "wrong": "Look for the step that only happens sometimes, depending on a condition."},
  "definition": "<p>Every program, however big, is built from three <b>programming constructs</b>:</p><ul>"
                "<li><b>Sequence:</b> instructions carried out in order, one after another.</li>"
                "<li><b>Selection:</b> a choice. A condition is checked, and the program takes one path or another (<code>if</code>).</li>"
                "<li><b>Iteration:</b> repetition. Steps are repeated a set number of times or until a condition is met (<code>for</code>, <code>while</code>).</li></ul>",
  "defcheck": {"q": "\"Keep asking for the password until it is correct.\" Which construct is this?", "options": ["Iteration", "Sequence", "Selection", "Output"], "answer": 0,
               "right": "Correct. Repeating until a condition is met is iteration.", "wrong": "The step happens again and again. Which construct repeats?"}},
 "ideas": [
  {"tab": "Sequence, selection, iteration", "heading": "The three constructs", "sub": "Spot them in everyday life first, then in code.",
   "learn": [
    {"t": "compare", "cols": [["Sequence", "➡️", ["Steps in a fixed order", "Getting dressed: underwear → shirt → trousers → shoes", "Change the order and the result changes"]],
                              ["Selection", "🔀", ["A condition decides what happens", "If the light is green, drive; if it is red, stop", "In Python: <code>if</code>, <code>elif</code>, <code>else</code>"]],
                              ["Iteration", "🔁", ["Steps repeated", "Brush your hair 100 times (a set number)", "Stir until the sauce thickens (until a condition)", "In Python: <code>for</code>, <code>while</code>"]]]},
    {"t": "mistake", "html": "naming an <b>input</b>, a <b>variable</b> or <b>print</b> when asked which constructs a program uses. OCR examiners report this every year. The only three answers are sequence, selection and iteration."}],
   "checks": [
    {"type": "choice", "q": "\"If you score more than 80%, you get a certificate.\" Which construct?", "options": ["Selection", "Sequence", "Iteration", "Input"], "answer": 0,
     "right": "Correct: a condition decides the outcome.", "wrong": "What decides whether you get a certificate?"},
    {"type": "choice", "q": "\"Water the plants every day for a week.\" Which construct?", "options": ["Iteration", "Selection", "Sequence", "Output"], "answer": 0,
     "right": "Correct: the same step is repeated 7 times.", "wrong": "The same step happens again and again."},
    {"type": "choice", "q": "\"Butter the bread, add the filling, cut it in half.\" Which construct?", "options": ["Sequence", "Selection", "Iteration", "Process"], "answer": 0,
     "right": "Correct: steps in a set order.", "wrong": "No decisions and nothing repeats. The steps just follow each other."}]},
  {"tab": "print()", "heading": "Output with print()", "sub": "Your first Python instruction.",
   "learn": [
    {"t": "read", "html": "<p><b>Output</b> means data the program sends out to the user. In Python, <code>print()</code> displays text on the screen.</p>"
                          "<pre class=\"calc\">print(\"Hello World\")\nprint(\"Maidstone Grammar School\")</pre>"
                          "<p>Each <code>print()</code> starts a new line. <code>print()</code> with nothing inside the brackets prints a blank line. Text inside quotation marks is called a <b>string</b>.</p>"},
    {"t": "mistake", "html": "<code>Print(\"Hello\")</code> with a capital P. Python is <b>case sensitive</b>: <code>Print</code> is not the same as <code>print</code>, so you get a <code>NameError</code>."},
    {"t": "mistake", "html": "<code>print(\"Hello World)</code> with no closing quotation mark. Python can't find the end of the string, so you get a <code>SyntaxError</code>. Every string needs a quote at both ends."}],
   "checks": [
    {"type": "choice", "q": "Why does <code>Print(\"Hi\")</code> cause an error?", "options": ["Python is case sensitive, so it must be print with a small p", "The brackets are wrong", "Hi is too short", "Strings need single quotes"], "answer": 0,
     "right": "Correct.", "wrong": "Look at the first letter."},
    {"type": "choice", "q": "Which line prints a blank line?", "options": ["print()", "print(\" \")", "print(blank)", "Print()"], "answer": 0,
     "right": "Correct. (print(\" \") prints a space, which looks blank but isn't empty.)", "wrong": "Nothing goes inside the brackets."}]},
  {"tab": "input() and variables", "heading": "Input with input()", "sub": "Let the user type something in.",
   "learn": [
    {"t": "read", "html": "<p><code>input()</code> pauses the program and waits for the user to type something and press Enter. The prompt inside the brackets tells the user what to type. "
                          "What they type is stored in a <b>variable</b>: a named place in memory that holds a value.</p>"
                          "<pre class=\"calc\">name = input(\"What is your name? \")\nprint(\"Hello\", name)</pre>"
                          "<p>If the user types <b>Bruno</b>, the variable <code>name</code> stores \"Bruno\" and the program prints <code>Hello Bruno</code>.</p>"},
    {"t": "tip", "html": "<code>input()</code> always gives you a <b>string</b>, even if the user types 42. You'll learn to turn it into a number later."},
    {"t": "flow", "h": "This is the IPO model from lesson 1", "steps": [["⌨️", "<b>Input</b><br><code>input()</code>"], ["⚙️", "<b>Process</b><br>store and join the data"], ["🖥️", "<b>Output</b><br><code>print()</code>"]]}],
   "checks": [
    {"type": "choice", "q": "What does <code>input()</code> always return?", "options": ["A string", "An integer", "Nothing", "A print statement"], "answer": 0,
     "right": "Correct, even when the user types digits.", "wrong": "It is text, even if it looks like a number."},
    {"type": "choice", "q": "<code>city = input(\"Where do you live? \")</code><br>The user types London. What is stored in <code>city</code>?", "options": ["\"London\"", "\"Where do you live? \"", "city", "Nothing until print() runs"], "answer": 0,
     "right": "Correct. The prompt is only shown; the typed answer is stored.", "wrong": "The prompt is shown to the user. What gets stored is what they type."}]}],
 "labs": [
  {"kind": "code", "title": "Write your first programs",
   "intro": "<p>Type each program in the editor and press <b>Run</b>. When it works, press <b>Check</b>. A task turns green when every check passes. For programs that use <code>input()</code>, type your answer in the program input box.</p>",
   "challenges": [
    {"text": "Display <b>Hello World</b>. The code below has two mistakes: fix them.", "starter": "Print(\"Hello World)\n",
     "tests": [{"input": "", "expect": "Hello World", "hint": "print needs a small p, and the string needs a closing quotation mark."}]},
    {"text": "Display your name on one line and your tutor group on the next line.", "starter": "# Use two print() lines\n",
     "tests": [{"name": "Runs without errors", "input": "", "expect": "", "contains": True}, {"mustUse": "(?:print\\s*\\((?:(?!print)[\\s\\S])*){2}", "name": "Uses print() twice", "hint": "You need one print() for each line."}]},
    {"text": "Display the name of your town or village four times, with a blank line between each one.", "starter": "",
     "tests": [{"name": "Runs without errors", "input": "", "expect": "", "contains": True}, {"mustUse": "(?:print\\s*\\((?:(?!print)[\\s\\S])*){7}", "name": "Seven print() lines (four names, three blank lines)", "hint": "print() with nothing in the brackets makes a blank line."}]},
    {"text": "Ask for the user's name and reply <b>Hello</b> followed by their name.", "starter": "name = input(\"What is your name? \")\n# print Hello and the name\n",
     "tests": [["Fred", "Hello Fred"], ["Aisha", "Hello Aisha"]]}],
   "explain": [{"q": "Your program in task 4 uses input and output. Explain how it follows the IPO model from lesson 1.", "m": 3,
                "scheme": "Input: input() lets the user type their name (1). Process: the name is stored in a variable / joined to \"Hello\" (1). Output: print() displays the greeting on the screen (1)."}]}],
 "sort": {"heading": "Sort it: sequence, selection or iteration?", "sub": "Each card describes a set of steps. Pick the construct it shows.",
  "a": "➡️ Sequence", "b": "🔀 Selection", "c": "🔁 Iteration", "hint": "Fixed order? A condition deciding? Or something repeating?",
  "cards": [["Following each step of a recipe in order", "A", "One step after another."], ["If the traffic light is green, drive; if red, stop", "B", "The colour decides."],
            ["Brushing your hair 100 times before bed", "C", "Repeated a set number of times."], ["Deciding whether to wear a coat depending on the weather", "B", "The weather decides."],
            ["Doing star jumps until a minute is up", "C", "Repeated until a condition is met."], ["Getting dressed: underwear → shirt → trousers → shoes", "A", "The order matters."],
            ["If it's your birthday you get cake; if not, no cake", "B", "A condition with two outcomes."], ["Checking your emails every morning", "C", "The same task repeated each day."],
            ["Filling in a form one question at a time", "A", "Questions answered in order."], ["Keep entering the password until it is correct", "C", "Repeats until the condition is true."]]},
 "quiz": [
  ["Steps carried out in order are called…", ["Sequence", "Selection", "Iteration", "Output"], "One after another."],
  ["A program choosing a path based on a condition is…", ["Selection", "Sequence", "Iteration", "Input"], "if / elif / else."],
  ["Repeating steps is called…", ["Iteration", "Selection", "Sequence", "Variables"], "for and while loops."],
  ["Which Python keyword is used for selection?", ["if", "for", "print", "input"], "if checks a condition."],
  ["Which Python keyword starts a loop?", ["while", "if", "print", "else"], "for and while both repeat."],
  ["print() is used for…", ["Output", "Input", "Selection", "Iteration"], "It shows data on the screen."],
  ["input() always returns…", ["A string", "An integer", "A Boolean", "Nothing"], "Text, even if it looks like a number."],
  ["What is wrong with Print(\"Hi\")?", ["Capital P: Python is case sensitive", "Missing quotation mark", "Missing bracket", "Nothing"], "It must be print."],
  ["What is wrong with print(\"Hi)?", ["Missing closing quotation mark", "Capital letter", "Missing bracket", "Nothing"], "Strings need quotes at both ends."],
  ["A variable is…", ["A named place in memory that holds a value", "A type of loop", "An error message", "A print statement"], "e.g. name = input()"]],
 "exam": [
  {"m": 3, "q": "Name the <b>three</b> basic programming constructs and give an everyday example of each.",
   "scheme": "Sequence, with an example of steps in a fixed order (1). Selection, with an example of a decision based on a condition (1). "
             "Iteration, with an example of something repeated a set number of times or until a condition is met (1). Name and matching example both needed for each mark."},
  {"m": 2, "q": "A student wrote this line of code:<br><code>print(\"Welcome to MGS)</code><br>Identify the error and write the corrected line.",
   "scheme": "The closing quotation mark is missing / the string is not closed (1). Corrected: print(\"Welcome to MGS\") (1)."},
  {"m": 2, "q": "Describe what this program does:<br><code>colour = input(\"Favourite colour? \")<br>print(\"You like\", colour)</code>",
   "scheme": "Asks the user to type their favourite colour / displays the prompt and waits for input (1). Stores it in the variable colour and outputs \"You like\" followed by the colour, e.g. You like blue (1)."},
  {"m": 2, "q": "Explain the difference between selection and iteration.",
   "scheme": "Selection chooses which path / instructions to run based on a condition, and runs them once (1). Iteration repeats instructions, a set number of times or until a condition is met (1)."}],
 "flips": [["Sequence", "Instructions carried out in order, one after another."],
           ["Selection", "A condition decides which path the program takes (if / elif / else)."],
           ["Iteration", "Repeating steps a set number of times or until a condition is met (for / while)."],
           ["print()", "Outputs data to the screen. Each print() starts a new line."],
           ["input()", "Pauses, waits for the user to type and press Enter, and returns a string."],
           ["Variable", "A named place in memory that holds a value, e.g. name."],
           ["String", "Text inside quotation marks, e.g. \"Hello\"."],
           ["Case sensitive", "Print and print are different: Python only knows print."]],
 "think": {"q": "Describe something you do every school day that uses sequence, selection and iteration. Say which part is which.",
           "keys": ["sequence", "selection", "iteration", "if", "repeat", "order", "until", "condition"]}
}
