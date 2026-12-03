"""Teacher-board decks for Year 9 (three-year GCSE) Term 1 Lessons 1 and 2, as JSON to upload on /board/teach, plus the SQL
that adds them to the database. python3 _tools/build_board_y9.py
Each lesson uses MGS Check / Challenge / Apply: hinge questions on the prep first (Check), a drawing or sorting task (Challenge),
then a predict-and-explain task (Apply) before the worksheet is opened."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NAVY = "#1E3A5F"

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif"><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>'

def three_boxes(title, sub=(), labels=("INPUT", "PROCESS", "OUTPUT")):
    b = f'<text x="440" y="40" text-anchor="middle" font-size="26" font-weight="700" fill="{NAVY}">{html.escape(title)}</text>'
    for k, line in enumerate(sub):
        b += f'<text x="440" y="{74 + k * 28}" text-anchor="middle" font-size="20" fill="#0f172a">{html.escape(line)}</text>'
    top = 70 + len(sub) * 28
    for i, (lab, col) in enumerate(zip(labels, ("#2563eb", "#7c3aed", "#16a34a"))):
        x = 30 + i * 285
        b += f'<rect x="{x}" y="{top}" width="250" height="300" rx="16" fill="#ffffff" stroke="{col}" stroke-width="4"/>'
        b += f'<text x="{x + 125}" y="{top + 40}" text-anchor="middle" font-size="26" font-weight="700" fill="{col}">{lab}</text>'
        if i < 2: b += f'<text x="{x + 267}" y="{top + 160}" text-anchor="middle" font-size="34" fill="{NAVY}">→</text>'
    return svg(880, top + 330, b)

def code_svg(title, lines):
    b = f'<text x="30" y="40" font-size="24" font-weight="700" fill="{NAVY}">{html.escape(title)}</text>'
    b += f'<rect x="20" y="60" width="840" height="{len(lines) * 44 + 30}" rx="12" fill="#1e1e1e"/>'
    for i, l in enumerate(lines):
        b += f'<text x="40" y="{100 + i * 44}" font-size="26" font-family="Consolas, monospace" fill="#d4d4d4" xml:space="preserve">{html.escape(l)}</text>'
    return svg(880, len(lines) * 44 + 110, b)

L1 = {
 "title": "The IPO model (Y9 T1 L1)", "course": "gcse3",
 "scenes": [
  {"title": "The IPO model", "mode": "display", "media": {"type": "text", "value": "Every computer system: Input → Process → Output.\nToday: apply it precisely, link it to hardware, design with it."},
   "script": "First GCSE lesson. Students join at abity.co.uk/board. They did the prep, so don't re-teach it: CHECK with the hinge questions, respond to the votes."},
  {"title": "Check 1", "mode": "shapes", "prompt": "You type 7 × 6 into a calculator and press =. Which part is the PROCESS?", "options": ["The 7, × and 6 keys", "Working out 42", "42 on the screen", "The battery"], "correct": 1,
   "media": {"type": "text", "value": "7 × 6 ="},
   "script": "CHECK. Under 70% right: ask a correct voter to explain the data flow, key press → calculation → screen. Then re-vote with Clear answers."},
  {"title": "Check 2", "mode": "shapes", "prompt": "Which is the most precise INPUT for a video streaming site?", "options": ["A video", "The keyboard", "The name of the video searched for", "The video playing"], "correct": 2,
   "media": {"type": "text", "value": "OCR examiners' report, J277/02 2024"},
   "script": "Key exam point: 'a video' got no mark because users don't put a video in. 'The keyboard' is a device, not data. Insist on naming the DATA all lesson."},
  {"title": "Check 3", "mode": "tf", "prompt": "Checking whether the PIN is correct is part of the OUTPUT stage.", "correct": 1,
   "media": {"type": "text", "value": "Cash machine: 'Incorrect PIN'"},
   "script": "False. The check is processing; the message it produces is output. This is the most common mix-up: decision vs the message about the decision."},
  {"title": "Challenge: place the cards", "mode": "draw", "prompt": "Draw a line from each card to the stage it belongs in. Write the card's letter in the right box.",
   "media": {"type": "svg", "value": three_boxes("Self-checkout", ("A: barcode scanned   B: price looked up   C: total on screen", "D: bag weight   E: running total updated   F: 'Unexpected item' spoken")),
             "alt": "Three empty boxes labelled input, process and output, with six self-checkout events above"},
   "script": "CHALLENGE (self-checkout). Answers: Input A, D; Process B, E; Output C, F. Show the heatmap: look for D (bag weight, a sensor reading) put in process, and F put in process."},
  {"title": "Challenge: the CPU", "mode": "shapes", "prompt": "Which hardware carries out the PROCESS stage?", "options": ["Monitor", "Touchscreen", "CPU", "Card reader"], "correct": 2,
   "media": {"type": "text", "value": "Input devices · CPU · Output devices"},
   "script": "Link to the hardware unit (1.1). Then cold call: 'Name an input device and an output device for a cash machine.' Touchscreen is both: a good discussion point."},
  {"title": "Apply: design it", "mode": "draw", "prompt": "A cinema wants a ticket machine with no staff. Write ONE input, ONE process and ONE output in the boxes.",
   "media": {"type": "svg", "value": three_boxes("Cinema ticket machine"), "alt": "Three empty boxes labelled input, process and output"},
   "script": "APPLY. Spotlight one precise answer (input: number of tickets / seat chosen) and one vague one (input: 'a ticket', 'the screen'). Ask the class to improve the vague one."},
  {"title": "Exit check", "mode": "shapes", "prompt": "A programmer plans a miles-to-kilometres converter. Which is the PROCESS?", "options": ["Typing 26.2", "Multiplying the miles by 1.6", "Showing 41.9 km", "The keyboard"], "correct": 1,
   "media": {"type": "text", "value": "Plan with IPO before you code"},
   "script": "Quick exit hinge. Over 80%: open the worksheet. Fewer: one more worked example (a smart thermostat) first."},
  {"title": "Worksheet time", "mode": "display", "media": {"type": "text", "value": "Open the worksheet: The IPO model.\nCheck → Challenge → Apply → Create."},
   "script": "Open the worksheet in admin (Worksheets → Year 9 → this lesson). End the board so its answers are deleted."}]}

L2 = {
 "title": "Sequence, selection, iteration and first programs (Y9 T1 L2)", "course": "gcse3",
 "scenes": [
  {"title": "Three building blocks", "mode": "display", "media": {"type": "text", "value": "Sequence · Selection · Iteration\nThen: print() and input() in Python."},
   "script": "Join at abity.co.uk/board. CHECK the prep with hinge questions; the code part is hands-on in the worksheet."},
  {"title": "Check 1", "mode": "shapes", "prompt": "'If you score more than 80% you get a certificate.' Which construct?", "options": ["Sequence", "Selection", "Iteration", "Input"], "correct": 1,
   "media": {"type": "text", "value": "> 80% → certificate"},
   "script": "CHECK. Anyone choosing Input: stress that the three constructs are the only answers when asked which construct (examiners' reports 2023 and 2025)."},
  {"title": "Check 2", "mode": "shapes", "prompt": "'Keep asking for the password until it is correct.' Which construct?", "options": ["Sequence", "Selection", "Iteration", "Output"], "correct": 2,
   "media": {"type": "text", "value": "until it is correct"},
   "script": "Selection voters: there is a condition, but the key word is UNTIL: it repeats. Selection decides once; iteration repeats."},
  {"title": "Check 3", "mode": "tf", "prompt": "input() always returns an integer.", "correct": 1,
   "media": {"type": "code", "value": "age = input(\"How old are you? \")"},
   "script": "False: always a string, even '14'. Plant the seed: next lessons turn it into a number with int()."},
  {"title": "Challenge: spot the error", "mode": "shapes", "prompt": "Which line will NOT run?", "options": ["print(\"Hello World\")", "Print(\"Hello World\")", "print(\"Hello\", \"World\")", "print()"], "correct": 1,
   "media": {"type": "code", "value": "print(\"Hello World\")\nPrint(\"Hello World\")\nprint(\"Hello\", \"World\")\nprint()"},
   "script": "Capital P: Python is case sensitive, NameError. Then ask: what does print() on its own do? (A blank line.) Then show print(\"Hello World) and ask for the error: missing closing quote, SyntaxError."},
  {"title": "Challenge: name the constructs", "mode": "draw", "prompt": "Circle the selection in this program. Label the rest with SEQ, SEL or IT.",
   "media": {"type": "svg", "value": code_svg("Which constructs does this program use?", ["name = input(\"Name? \")", "score = int(input(\"Score? \"))", "if score > 80:",
                                                                                         "    print(\"Certificate for\", name)", "else:", "    print(\"Keep going\", name)"]),
             "alt": "A Python program that asks for a name and score, then uses if and else to print a message"},
   "script": "Answer: sequence (lines run in order) and selection (if/else). No iteration: no loop. Exam link: J277/02 2023 Q6(c)(v), where many named 'inputs' or 'variables'."},
  {"title": "Apply: predict", "mode": "shapes", "prompt": "The user types Bruno, then dog. What is printed?", "options": ["Bruno is a dog", "name is a animal", "Brunoisadog", "What is your pet called?"], "correct": 0,
   "media": {"type": "code", "value": "name = input(\"What is your pet called? \")\nanimal = input(\"What kind of animal is it? \")\nprint(name, \"is a\", animal)"},
   "script": "APPLY. 'name is a animal' = thinks variables print their names: show quotes vs no quotes. Commas in print add a space between items."},
  {"title": "Apply: IPO in code", "mode": "draw", "prompt": "Write which line is INPUT, which is PROCESS and which is OUTPUT.",
   "media": {"type": "svg", "value": code_svg("Link back to lesson 1", ["time = input(\"Time? \")", "message = \"Departs at \" + time", "print(message)"]),
             "alt": "Three lines of Python: input the time, join it into a message, print the message"},
   "script": "Retrieval of L1: input() = input, joining the text = process, print() = output."},
  {"title": "Worksheet time", "mode": "display", "media": {"type": "text", "value": "Open the worksheet: Sequence, selection, iteration and your first programs.\nCode in the editor: Run, then Check."},
   "script": "Open the worksheet in admin. Remind them the code tasks are checked by running them, and input() answers go in the program input box. End the board."}]}

SQL = ["-- Teacher-board decks for Year 9 (three-year GCSE) Term 1 Lessons 1 and 2 (built by _tools/build_board_y9.py)"]
for lid, D in (("y9-t1-l01", L1), ("y9-t1-l02", L2)):
    assert len(D["scenes"]) <= 60
    for s in D["scenes"]:
        assert s["mode"] in ("display", "shapes", "tf", "draw")
        if s["mode"] == "shapes": assert len(s["options"]) == 4 and 0 <= s["correct"] <= 3
        if s["mode"] == "tf": assert s["correct"] in (0, 1)
        if s["mode"] == "draw": assert s["media"]["type"] in ("svg", "image")
    json.dump(D, open(os.path.join(HERE, "board_decks", lid + ".json"), "w"), ensure_ascii=False, indent=1)
    SQL.append("insert into abity.board_decks (title, course, scenes)\nselect $t$" + D["title"] + "$t$, 'gcse3', $deck$" + json.dumps(D["scenes"], ensure_ascii=False) +
               "$deck$::jsonb\nwhere not exists (select 1 from abity.board_decks where title = $t$" + D["title"] + "$t$);")
    print(lid, len(D["scenes"]), "scenes")
open(os.path.join(ROOT, "supabase", "migrations", "20261203160000_board_decks_y9.sql"), "w").write("\n".join(SQL) + "\n")
