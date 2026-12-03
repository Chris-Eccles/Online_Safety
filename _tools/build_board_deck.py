"""Build the sample teacher-board deck for Year 10 Term 1 Lesson 8 (binary to denary and back) as JSON, ready to
upload on /board/teach, and the SQL that seeds it. python3 _tools/build_board_deck.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PV = [128, 64, 32, 16, 8, 4, 2, 1]

def table(bits=None, title=""):
    w, h, x0, cw = 880, 230 if bits else 150, 40, 100
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif">',
         f'<rect width="{w}" height="{h}" fill="#ffffff"/>']
    if title: s.append(f'<text x="{w/2}" y="34" text-anchor="middle" font-size="26" font-weight="700" fill="#1E3A5F">{title}</text>')
    y = 60
    for i, v in enumerate(PV):
        x = x0 + i * cw
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="70" fill="#EDF2F8" stroke="#1E3A5F" stroke-width="2"/>')
        s.append(f'<text x="{x + cw/2}" y="{y + 46}" text-anchor="middle" font-size="32" font-weight="700" fill="#1E3A5F">{v}</text>')
        if bits:
            s.append(f'<rect x="{x}" y="{y + 70}" width="{cw}" height="80" fill="#ffffff" stroke="#1E3A5F" stroke-width="2"/>')
            s.append(f'<text x="{x + cw/2}" y="{y + 124}" text-anchor="middle" font-size="44" font-family="Consolas, monospace" fill="#0f172a">{bits[i]}</text>')
    s.append("</svg>")
    return "".join(s)

def working():
    w, h = 880, 300
    lines = [("Convert 77 into 8-bit binary. Show your working. [2]", 26, "#1E3A5F", 700),
             ("77 − 64 = 13", 34, "#0f172a", 400), ("13 − 8 = 5", 34, "#0f172a", 400), ("5 − 4 = 1,   1 − 1 = 0", 34, "#0f172a", 400),
             ("Answer: 1001101", 40, "#0f172a", 700)]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif"><rect width="{w}" height="{h}" fill="#ffffff"/>']
    y = 44
    for t, size, col, wt in lines:
        s.append(f'<text x="40" y="{y}" font-size="{size}" font-weight="{wt}" fill="{col}">{t}</text>'); y += 58 if size < 40 else 62
    s.append("</svg>")
    return "".join(s)

assert sum(p for p, b in zip(PV, "01000110") if b == "1") == 70 and format(200, "08b") == "11001000" and format(6, "08b") == "00000110"

DECK = {
 "title": "Binary to denary and back (Y10 T1 L8)", "course": "gcse2",
 "scenes": [
  {"title": "Binary to denary and back", "mode": "display", "media": {"type": "text", "value": "Today: convert between binary and denary, up to 8 bits.\nThen prove your answer is right by converting it back."},
   "script": "Settle and sign in: abity.co.uk/board. Hinge questions next. Don't re-teach the prep; go straight to the checks and respond to what the votes show."},
  {"title": "How many values?", "mode": "shapes", "prompt": "How many different values can 8 bits store?", "options": ["8", "128", "255", "256"], "correct": 3,
   "media": {"type": "text", "value": "8 bits = 1 byte"},
   "script": "Hinge 1. Common wrong answer: 255 (the largest value, not the number of values). Under 30% right: re-explain with 2 bits (00, 01, 10, 11 = 4 values). 30 to 70%: pair talk for 2 minutes, then vote again with Clear answers. Over 70%: confirm and move on."},
  {"title": "Leading zeros", "mode": "tf", "prompt": "11010 and 00011010 have the same value.", "correct": 0,
   "media": {"type": "code", "value": "11010\n00011010"},
   "script": "True: both are 26. Then the exam point: when a question asks for 8-bit binary, the leading zeros must be written or the mark is lost (OCR examiners' reports)."},
  {"title": "Binary to denary", "mode": "display", "media": {"type": "svg", "value": table("01000110", "01000110 in denary"), "alt": "Place value table 128 to 1 with the bits 0 1 0 0 0 1 1 0"},
   "prompt": "Add the place values that have a 1 underneath.",
   "script": "Model it: 64 + 4 + 2 = 70. Think aloud: start at the left, say each place value, only add where there's a 1. Then convert 70 back to check."},
  {"title": "Your turn", "mode": "shapes", "prompt": "What is 01000110 in denary?", "options": ["68", "70", "134", "198"], "correct": 1,
   "media": {"type": "code", "value": "01000110"},
   "script": "68 = adding slip. 134/198 = place values read right to left. Ask a 70 voter to explain to a 134 voter."},
  {"title": "Which place values make 105?", "mode": "draw", "prompt": "Circle the place values you need to make 105.",
   "media": {"type": "svg", "value": table(None, "105 = ?"), "alt": "Place value table 128 64 32 16 8 4 2 1"},
   "script": "Answer: 64, 32, 8 and 1, so 01101001. Show the heatmap: look for clusters on 128 (doesn't fit) or a missing 1. Spotlight one good answer and one common slip."},
  {"title": "Denary to binary", "mode": "shapes", "prompt": "Convert 200 into 8-bit binary.", "options": ["11001000", "1100100", "11000100", "10011000"], "correct": 0,
   "media": {"type": "text", "value": "200"},
   "script": "1100100 is 100 (and only 7 bits). 11000100 = 196: they put the 8 in the 4 column. Make students check by converting back."},
  {"title": "The biggest number", "mode": "tf", "prompt": "The largest denary number you can store in 8 bits is 256.", "correct": 1,
   "media": {"type": "code", "value": "11111111"},
   "script": "False: 255. 256 needs 9 bits (100000000). Link to next lesson: what happens when an answer needs a ninth bit (overflow)."},
  {"title": "Predict the output", "mode": "shapes", "prompt": "What does this program print when the input is 6?", "options": ["110", "00000110", "011", "01100000"], "correct": 1,
   "media": {"type": "code", "value": "number = int(input())\nbits = \"\"\nfor i in range(8):\n    bits = str(number % 2) + bits\n    number = number // 2\nprint(bits)"},
   "script": "Links back to MOD and DIV (lesson 5). Trace it on the board for 6: remainders 0, 1, 1, then 0s. The loop runs 8 times, so the leading zeros are kept: 00000110. 011 = forgot to add on the front."},
  {"title": "Be the examiner", "mode": "draw", "prompt": "Circle the part of this answer that loses a mark.",
   "media": {"type": "svg", "value": working(), "alt": "A student's working for 77, ending with the answer 1001101"},
   "script": "The working is right (1 mark), but 1001101 has only 7 bits: no leading 0, so the second mark is lost. Show the heatmap: most should circle the answer line."},
  {"title": "Worksheet time", "mode": "display", "media": {"type": "text", "value": "Open the worksheet: Binary to denary and back.\nCheck → Challenge → Apply → Create."},
   "script": "Open the worksheet in admin (This week → Open worksheet). Then end the board so its answers are deleted."},
 ]}

json.dump(DECK, open(os.path.join(HERE, "board_decks", "y10-t1-l08.json"), "w"), ensure_ascii=False, indent=1)
sql = ("-- Sample teacher-board deck (built by _tools/build_board_deck.py)\n"
       "insert into abity.board_decks (title, course, scenes)\nselect $t$" + DECK["title"] + "$t$, 'gcse2', $deck$" + json.dumps(DECK["scenes"], ensure_ascii=False) + "$deck$::jsonb\n"
       "where not exists (select 1 from abity.board_decks where title = $t$" + DECK["title"] + "$t$);\n")
open(os.path.join(os.path.dirname(HERE), "supabase", "migrations", "20261203100100_board_sample_deck.sql"), "w").write(sql)
print("deck:", len(DECK["scenes"]), "scenes")
