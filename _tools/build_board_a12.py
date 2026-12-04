"""Teacher-board deck for Year 12 Paper 2 (AQA 7517) Term 2 Lesson 11: Caesar and Vernam ciphers, as JSON to upload
on /board/teach, plus the SQL that adds it to the database. python3 _tools/build_board_a12.py
MGS Check / Challenge / Apply: hinge questions on the prep (Check), XOR and cracking tasks on the board (Challenge),
then a key-reuse and exam-wording task (Apply) before the worksheet is opened."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NAVY = "#1E3A5F"
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
caesar = lambda t, n: "".join(A[(A.index(c) + n) % 26] if c in A else c for c in t)
b8 = lambda x: format(x, "08b")

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif"><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>'

def xor_grid(title, rows):
    """rows: [(label, '01001000', highlight)] drawn as a bit grid so students can circle a column."""
    b = f'<text x="440" y="38" text-anchor="middle" font-size="26" font-weight="700" fill="{NAVY}">{html.escape(title)}</text>'
    for r, (lab, bits, hi) in enumerate(rows):
        y = 70 + r * 80
        b += f'<text x="30" y="{y + 48}" font-size="22" font-weight="700" fill="{NAVY}">{html.escape(lab)}</text>'
        for i, bit in enumerate(bits):
            x = 300 + i * 68
            b += f'<rect x="{x}" y="{y}" width="64" height="70" rx="8" fill="{"#ecfdf5" if hi else "#EDF2F8"}" stroke="{NAVY}" stroke-width="2"/>'
            b += f'<text x="{x + 32}" y="{y + 48}" text-anchor="middle" font-size="36" font-family="Consolas, monospace" fill="#0f172a">{bit}</text>'
    return svg(880, 90 + len(rows) * 80, b)

def lines_svg(title, lines):
    b = f'<text x="30" y="40" font-size="24" font-weight="700" fill="{NAVY}">{html.escape(title)}</text>'
    for i, l in enumerate(lines):
        b += f'<text x="40" y="{96 + i * 54}" font-size="28" fill="#0f172a">{html.escape(l)}</text>'
    return svg(880, 120 + len(lines) * 54, b)

# Worked values, checked here so the deck can never show a wrong answer
H, Z = ord("H"), ord("Z")
assert caesar("SECURITY", 4) == "WIGYVMXC" and caesar("TLLA HA UVVU", -7) == "MEET AT NOON"
assert b8(H ^ Z) == "00010010" and b8(0b01001001 ^ 0b01010001) == "00011000"
WRONG = "00011010"   # the student's slip in the be-the-examiner grid: bit 5 (value 8) wrong
assert b8(H ^ Z) != WRONG and sum(a != b for a, b in zip(b8(H ^ Z), WRONG)) == 1

DECK = {
 "title": "Encryption: Caesar and Vernam (Y12 P2 T2 L11)", "course": "alevel",
 "scenes": [
  {"title": "Caesar and Vernam", "mode": "display",
   "media": {"type": "text", "value": "Two symmetric ciphers at opposite extremes.\nCaesar: cracked in seconds. Vernam: perfectly secure, if the key is used properly."},
   "script": "Join at abity.co.uk/board. They did the prep, so don't re-teach it: CHECK with the hinge questions and respond to the votes. Recall from the SoW: XOR from the logic gates lesson and ASCII from Lesson 1 this term."},
  {"title": "Check 1: wrap round", "mode": "shapes", "prompt": "Encrypt SECURITY with a Caesar key of 4.",
   "options": ["WIGYVMXC", "WIGYVMXB", "WIGYVMXD", "OAYQNEPU"], "correct": 0, "media": {"type": "text", "value": "SECURITY, key 4"},
   "script": "AQA 7517/2 June 2023 3.1. The examiners said most slips were on the Y, the only letter that wraps round: Y, Z, A, B, C. WIGYVMXB = Y moved only 3 places; WIGYVMXD = 5 places. OAYQNEPU = shifted backwards (that is decryption)."},
  {"title": "Check 2: the shared weakness", "mode": "shapes",
   "prompt": "A substitution cipher uses a randomly arranged alphabet. Which weakness does it SHARE with the Caesar cipher?",
   "options": ["Only 25 keys", "Each letter always becomes the same letter", "Brute force cracks it quickly", "The key is shorter than the message"], "correct": 1,
   "media": {"type": "text", "value": "A→C  B→D  C→J  D→R  E→K …"},
   "script": "June 2023 3.2. Mark scheme REJECTS brute force here: a random alphabet has 26! ≈ 4 × 10^26 keys. The shared weakness is the one-to-one mapping, so frequency analysis works. Expect a big 'brute force' vote: that is the misconception to fix."},
  {"title": "Check 3: XOR", "mode": "shapes", "prompt": "01001001 XOR 01010001 = ?",
   "options": ["01011001", "01000001", "00011000", "10110110"], "correct": 2, "media": {"type": "code", "value": "  01001001\n⊕ 01010001\n  ????????"},
   "script": "01011001 = OR, 01000001 = AND, 10110110 = NOT of the first. Link back to the XOR truth table: output 1 only when the inputs differ."},
  {"title": "Check 4: true or false", "mode": "tf", "prompt": "The Vernam cipher is secure because its algorithm is kept secret.", "correct": 1,
   "media": {"type": "text", "value": "Vernam cipher"},
   "script": "False. The XOR method is public; all the security is in the key. (Kerckhoffs: assume the enemy knows the system.)"},
  {"title": "Challenge: crack it", "mode": "shapes", "prompt": "TLLA HA UVVU was encrypted with a Caesar cipher. What was the key?",
   "options": ["3", "7", "13", "19"], "correct": 1, "media": {"type": "code", "value": "TLLA HA UVVU"},
   "script": "Plaintext MEET AT NOON, key 7. Ask how they found it: double letters (LL, VV) and the two-letter word HA are structural clues, exactly what the June 2023 mark scheme credits as 'structural properties'. Then: a computer would just try all 25."},
  {"title": "Challenge: XOR by hand", "mode": "draw", "prompt": "Encrypt H with the key Z. Write the 8-bit ciphertext in the bottom row.",
   "media": {"type": "svg", "value": xor_grid("H XOR Z", [("H = 72", b8(H), False), ("Key Z = 90", b8(Z), False), ("Ciphertext", "        ", True)]),
             "alt": "Bit grid: H 01001000, key Z 01011010, empty ciphertext row"},
   "script": "Answer 00010010 (denary 18, not a printable character, which is why ciphertext is shown in binary or hex). Use the heatmap to spot columns where many students slipped."},
  {"title": "Be the examiner: the slip", "mode": "draw", "prompt": "This student's ciphertext has one wrong bit. Circle it.",
   "media": {"type": "svg", "value": xor_grid("A student's answer", [("H", b8(H), False), ("Key Z", b8(Z), False), ("Ciphertext", WRONG, True)]),
             "alt": "Bit grid: H 01001000, key 01011010, student's ciphertext 00011010"},
   "script": "The 8s column: 1 XOR 1 should be 0, the student wrote 1 (they did OR in that column). Correct answer 00010010. Point: one wrong bit decrypts to a different character."},
  {"title": "Apply: decrypt", "mode": "tf", "prompt": "XORing the ciphertext 00010010 with the key 01011010 gives back H (01001000).", "correct": 0,
   "media": {"type": "code", "value": "  00010010\n⊕ 01011010\n  01001000"},
   "script": "True. A XOR K XOR K = A, because K XOR K = 0. That is why Vernam is symmetric: the same key and the same operation decrypt."},
  {"title": "Apply: reuse the key", "mode": "shapes", "prompt": "C1 = M1 XOR K and C2 = M2 XOR K. What does C1 XOR C2 give the attacker?",
   "options": ["K", "M1 XOR M2", "M1", "Nothing useful"], "correct": 1, "media": {"type": "code", "value": "C1 ⊕ C2 = (M1 ⊕ K) ⊕ (M2 ⊕ K) = ?"},
   "script": "The keys cancel, leaving M1 XOR M2. Guess part of one message (a greeting, a date) and the matching part of the other appears. This is why the key must be used ONCE. Historical hook: the Venona project broke reused Soviet one-time pads."},
  {"title": "Apply: exam wording", "mode": "draw", "prompt": "Circle the condition that would get NO mark.",
   "media": {"type": "svg", "value": lines_svg("State two conditions for the Vernam cipher to be perfectly secure. [2]",
                                               ["1. It must only be used once.", "2. The key must be truly random.", "3. The key must be as long as the plaintext.", "4. The key must be kept secret."]),
             "alt": "Four written conditions; the first says 'It must only be used once'"},
   "script": "Line 1. June 2023 examiner's report: 'it must only be used once' was not credited, because 'it' could mean the cipher. Rule for today: always write THE KEY."},
  {"title": "Apply: perfect vs computational", "mode": "shapes", "prompt": "Which statement about a computationally secure cipher is correct?",
   "options": ["It can never be broken", "It could be broken given enough time and ciphertext", "It needs a key as long as the message", "It is the same as a one-time pad"], "correct": 1,
   "media": {"type": "text", "value": "Perfect security vs computational security"},
   "script": "Only Vernam is mathematically proved secure. Every other cipher is secure only because breaking it would take impractically long, and faster hardware erodes that. Ask: so why don't we use Vernam for everything? (Key length, true randomness, sharing the key securely.)"},
  {"title": "Worksheet time", "mode": "display",
   "media": {"type": "text", "value": "Open the worksheet: Encryption: Caesar and Vernam.\nCheck → Challenge → Apply → Create."},
   "script": "Open the worksheet in admin (Lessons → Year 12 → your class → Paper 2 → Term 2). Then end the board so its answers are deleted."},
 ]}

assert len(DECK["scenes"]) <= 60
for s in DECK["scenes"]:
    assert s["mode"] in ("display", "shapes", "tf", "draw")
    if s["mode"] == "shapes": assert len(s["options"]) == 4 and 0 <= s["correct"] <= 3
    if s["mode"] == "tf": assert s["correct"] in (0, 1)
    if s["mode"] == "draw": assert s["media"]["type"] in ("svg", "image")
# Dec 2026 revision: every hinge question has four options, each wrong one tied to a named misconception (in the script),
# plus a confidence vote after Check 1 and a key-conditions hinge from the June 2023 mark scheme. The revised scenes are
# kept here verbatim so a rebuild keeps them.
DECK["scenes"] = json.loads(r"""[
 {
  "title": "Caesar and Vernam",
  "mode": "display",
  "media": {
   "type": "text",
   "value": "Two symmetric ciphers at opposite extremes.\nCaesar: cracked in seconds. Vernam: perfectly secure, if the key is used properly."
  },
  "script": "Join at abity.co.uk/board. They did the prep, so don't re-teach it: CHECK with the hinge questions and respond to the votes. Recall from the SoW: XOR from the logic gates lesson and ASCII from Lesson 1 this term."
 },
 {
  "title": "Check 1: wrap round",
  "mode": "shapes",
  "prompt": "Encrypt SECURITY with a Caesar key of 4.",
  "options": [
   "WIGYVMXC",
   "WIGYVMXB",
   "WIGYVMXD",
   "OAYQNEPU"
  ],
  "correct": 0,
  "media": {
   "type": "text",
   "value": "SECURITY, key 4"
  },
  "script": "AQA 7517/2 June 2023 3.1. The examiners said most slips were on the Y, the only letter that wraps round: Y, Z, A, B, C. WIGYVMXB = Y moved only 3 places; WIGYVMXD = 5 places. OAYQNEPU = shifted backwards (that is decryption)."
 },
 {
  "title": "How sure were you?",
  "mode": "shapes",
  "prompt": "How sure were you of your answer to Check 1?",
  "options": [
   "Certain",
   "Fairly sure",
   "Unsure",
   "Guessed"
  ],
  "media": {
   "type": "text",
   "value": "Be honest: this isn't marked."
  },
  "script": "Compare with the Check 1 results. 'Certain' but wrong = the misconception to fix now (confidently wrong students won't check their work in the exam). Unsure but right = reassure, then move on."
 },
 {
  "title": "Check 2: the shared weakness",
  "mode": "shapes",
  "prompt": "A substitution cipher uses a randomly arranged alphabet. Which weakness does it SHARE with the Caesar cipher?",
  "options": [
   "Only 25 keys, so trying every key breaks it",
   "Each letter is always replaced by the same letter",
   "The method is less random than other ciphers",
   "Everyone knows how the cipher works"
  ],
  "correct": 1,
  "media": {
   "type": "text",
   "value": "A→C  B→D  C→J  D→R  E→K …"
  },
  "script": "AQA 7517/2 June 2023. A random alphabet has 26! (about 4 × 10^26) keys, so brute force is NOT the shared weakness: the mark scheme rejects it. Each wrong shape is a different misconception. Few keys / brute force: they are describing Caesar only. 'Less random': vague, and the examiners gave nothing for 'random' used about the method. 'Everyone knows how it works': confuses the algorithm with the key (Kerckhoffs: the method is always assumed known). Right answer: one-to-one mapping, so frequency analysis works."
 },
 {
  "title": "Check 3: XOR",
  "mode": "shapes",
  "prompt": "01001001 XOR 01010001 = ?",
  "options": [
   "01011001",
   "01000001",
   "00011000",
   "10110110"
  ],
  "correct": 2,
  "media": {
   "type": "code",
   "value": "  01001001\n⊕ 01010001\n  ????????"
  },
  "script": "01011001 = OR, 01000001 = AND, 10110110 = NOT of the first. Link back to the XOR truth table: output 1 only when the inputs differ."
 },
 {
  "title": "Check 4: what makes Vernam secure?",
  "mode": "shapes",
  "prompt": "What makes the Vernam cipher perfectly secure?",
  "correct": 1,
  "media": {
   "type": "text",
   "value": "Vernam cipher"
  },
  "script": "Shape 1: thinks security is in the method (it is public; all the secrecy is in the key). Shape 3: thinks it is a bigger-keyspace version of computational security; trying every key gives every possible message, so it doesn't help. Shape 4: misunderstands XOR; XOR with the same key reverses it, which is how decryption works. Right: a truly random key makes the ciphertext uniformly distributed (spec wording).",
  "options": [
   "The XOR algorithm is kept secret",
   "Every key is equally likely, so every message is equally likely",
   "The key is so long there are too many keys to try",
   "XOR cannot be reversed"
  ]
 },
 {
  "title": "Challenge: crack it",
  "mode": "shapes",
  "prompt": "TLLA HA UVVU was encrypted with a Caesar cipher. What was the key?",
  "options": [
   "3",
   "7",
   "19",
   "6"
  ],
  "correct": 1,
  "media": {
   "type": "code",
   "value": "TLLA HA UVVU"
  },
  "script": "Plaintext MEET AT NOON, key 7. 19 = they shifted forwards to decrypt (19 forwards is the same as 7 back): ask which direction decryption goes. 3 = assumed the 'standard' Caesar key without checking. 6 = counted the starting letter as a step (off by one). Ask how they found it: double letters (LL, VV) and the two-letter word HA are structural clues. Then: a computer would just try all 25."
 },
 {
  "title": "Challenge: XOR by hand",
  "mode": "draw",
  "prompt": "Encrypt H with the key Z. Write the 8-bit ciphertext in the bottom row.",
  "media": {
   "type": "svg",
   "value": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 880 330\" width=\"880\" height=\"330\" font-family=\"Arial, sans-serif\"><rect width=\"880\" height=\"330\" fill=\"#ffffff\"/><text x=\"440\" y=\"38\" text-anchor=\"middle\" font-size=\"26\" font-weight=\"700\" fill=\"#1E3A5F\">H XOR Z</text><text x=\"30\" y=\"118\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">H = 72</text><rect x=\"300\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"368\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"436\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"504\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"572\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"640\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"708\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"776\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><text x=\"30\" y=\"198\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">Key Z = 90</text><rect x=\"300\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"368\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"436\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"504\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"572\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"640\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"708\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"776\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><text x=\"30\" y=\"278\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">Ciphertext</text><rect x=\"300\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"368\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"436\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"504\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"572\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"640\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"708\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text><rect x=\"776\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\"> </text></svg>",
   "alt": "Bit grid: H 01001000, key Z 01011010, empty ciphertext row"
  },
  "script": "Answer 00010010 (denary 18, not a printable character, which is why ciphertext is shown in binary or hex). Use the heatmap to spot columns where many students slipped."
 },
 {
  "title": "Be the examiner: the slip",
  "mode": "draw",
  "prompt": "This student's ciphertext has one wrong bit. Circle it.",
  "media": {
   "type": "svg",
   "value": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 880 330\" width=\"880\" height=\"330\" font-family=\"Arial, sans-serif\"><rect width=\"880\" height=\"330\" fill=\"#ffffff\"/><text x=\"440\" y=\"38\" text-anchor=\"middle\" font-size=\"26\" font-weight=\"700\" fill=\"#1E3A5F\">A student&#x27;s answer</text><text x=\"30\" y=\"118\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">H</text><rect x=\"300\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"368\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"436\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"504\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"572\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"640\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"708\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"776\" y=\"70\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"118\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><text x=\"30\" y=\"198\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">Key Z</text><rect x=\"300\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"368\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"436\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"504\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"572\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"640\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"708\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"776\" y=\"150\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#EDF2F8\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"198\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><text x=\"30\" y=\"278\" font-size=\"22\" font-weight=\"700\" fill=\"#1E3A5F\">Ciphertext</text><rect x=\"300\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"332\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"368\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"400\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"436\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"468\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"504\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"536\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"572\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"604\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"640\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"672\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text><rect x=\"708\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"740\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">1</text><rect x=\"776\" y=\"230\" width=\"64\" height=\"70\" rx=\"8\" fill=\"#ecfdf5\" stroke=\"#1E3A5F\" stroke-width=\"2\"/><text x=\"808\" y=\"278\" text-anchor=\"middle\" font-size=\"36\" font-family=\"Consolas, monospace\" fill=\"#0f172a\">0</text></svg>",
   "alt": "Bit grid: H 01001000, key 01011010, student's ciphertext 00011010"
  },
  "script": "The 8s column: 1 XOR 1 should be 0, the student wrote 1 (they did OR in that column). Correct answer 00010010. Point: one wrong bit decrypts to a different character."
 },
 {
  "title": "Apply: decrypt",
  "mode": "shapes",
  "prompt": "Ciphertext 00010010 was made with the key 01011010. What is the plaintext?",
  "correct": 0,
  "media": {
   "type": "code",
   "value": "  00010010\n⊕ 01011010\n  ????????"
  },
  "script": "Shape 2 (01011010) = they did OR. Shape 3 (00010010) = they did AND. Shape 4 (10110111) = NOT of the answer: they think decrypting 'reverses' the bits. Right: XOR again with the same key, because K XOR K = 0, so you get H (72) back.",
  "options": [
   "01001000",
   "01011010",
   "00010010",
   "10110111"
  ]
 },
 {
  "title": "Apply: reuse the key",
  "mode": "shapes",
  "prompt": "C1 = M1 XOR K and C2 = M2 XOR K. What does C1 XOR C2 give the attacker?",
  "options": [
   "K",
   "M1 XOR M2",
   "M1",
   "Nothing useful"
  ],
  "correct": 1,
  "media": {
   "type": "code",
   "value": "C1 ⊕ C2 = (M1 ⊕ K) ⊕ (M2 ⊕ K) = ?"
  },
  "script": "The keys cancel, leaving M1 XOR M2. Guess part of one message (a greeting, a date) and the matching part of the other appears. This is why the key must be used ONCE. Historical hook: the Venona project broke reused Soviet one-time pads."
 },
 {
  "title": "Check 5: which gets the mark?",
  "mode": "shapes",
  "prompt": "State one condition for the Vernam cipher to be perfectly secure. Which answer earns the mark?",
  "options": [
   "It must only be used once",
   "Use a one-time pad",
   "The key must be at least as long as the plaintext",
   "The cipher must be more random than Caesar"
  ],
  "correct": 2,
  "media": {
   "type": "text",
   "value": "AQA 7517/2 June 2023, question 3.4 [2 marks]"
  },
  "script": "From the June 2023 mark scheme. Shape 1: 'it' could mean the cipher, so no mark; always write 'the key'. Shape 2: 'one-time pad' alone is marked NE (not enough). Shape 4: 'random' about the method earns nothing; it must be the KEY that is random. Accepted: the key at least as long as the plaintext; the key used once / not reused; the key (truly) random; the key kept secret. 'Destroyed after use' is accepted in place of 'used once' or 'kept secret'."
 },
 {
  "title": "Apply: exam wording",
  "mode": "draw",
  "prompt": "Circle the condition that would get NO mark.",
  "media": {
   "type": "svg",
   "value": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 880 336\" width=\"880\" height=\"336\" font-family=\"Arial, sans-serif\"><rect width=\"880\" height=\"336\" fill=\"#ffffff\"/><text x=\"30\" y=\"40\" font-size=\"24\" font-weight=\"700\" fill=\"#1E3A5F\">State two conditions for the Vernam cipher to be perfectly secure. [2]</text><text x=\"40\" y=\"96\" font-size=\"28\" fill=\"#0f172a\">1. It must only be used once.</text><text x=\"40\" y=\"150\" font-size=\"28\" fill=\"#0f172a\">2. The key must be truly random.</text><text x=\"40\" y=\"204\" font-size=\"28\" fill=\"#0f172a\">3. The key must be as long as the plaintext.</text><text x=\"40\" y=\"258\" font-size=\"28\" fill=\"#0f172a\">4. The key must be kept secret.</text></svg>",
   "alt": "Four written conditions; the first says 'It must only be used once'"
  },
  "script": "Line 1. June 2023 examiner's report: 'it must only be used once' was not credited, because 'it' could mean the cipher. Rule for today: always write THE KEY."
 },
 {
  "title": "Apply: perfect vs computational",
  "mode": "shapes",
  "prompt": "Which statement about a computationally secure cipher is correct?",
  "options": [
   "It can never be broken",
   "It could be broken given enough time and ciphertext",
   "It is secure only while its algorithm is secret",
   "Faster computers make no difference to it"
  ],
  "correct": 1,
  "media": {
   "type": "text",
   "value": "Perfect security vs computational security"
  },
  "script": "Shape 1: mixes it up with perfect security. Shape 3: puts the secrecy in the method, not the key. Shape 4: misses that faster hardware erodes computational security (that is true only of a properly used Vernam cipher). Right: breakable in theory, but far too slow in practice. Then ask the class why Vernam isn't used for everything: getting a truly random key as long as every message to the receiver securely in advance."
 },
 {
  "title": "Worksheet time",
  "mode": "display",
  "media": {
   "type": "text",
   "value": "Open the worksheet: Encryption: Caesar and Vernam.\nCheck → Challenge → Apply → Create."
  },
  "script": "Open the worksheet in admin (Lessons → Year 12 → your class → Paper 2 → Term 2). Then end the board so its answers are deleted."
 }
]""")
json.dump(DECK, open(os.path.join(HERE, "board_decks", "a12-t2-l11.json"), "w"), ensure_ascii=False, indent=1)
sql = ("-- Teacher-board deck for Year 12 Paper 2 Term 2 Lesson 11, Caesar and Vernam (built by _tools/build_board_a12.py)\n"
       "insert into abity.board_decks (title, course, scenes)\nselect $t$" + DECK["title"] + "$t$, 'alevel', $deck$" + json.dumps(DECK["scenes"], ensure_ascii=False) +
       "$deck$::jsonb\nwhere not exists (select 1 from abity.board_decks where title = $t$" + DECK["title"] + "$t$);\n")
open(os.path.join(ROOT, "supabase", "migrations", "20261204210000_board_deck_a12_t2_l11.sql"), "w").write(sql)
print("a12-t2-l11", len(DECK["scenes"]), "scenes")
