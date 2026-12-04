"""Full-lesson teacher-board deck for Year 12 Paper 2 (AQA 7517 4.5.6.10) Term 2 Lesson 11: Caesar and Vernam ciphers.
The first deck in the lesson template (_tools/lesson_template.md): Hinge Questions with routes, Going Deeper, Modelled Exam
Answer, Compare and Contrast, Bridge Task. Built from the prep (_tools/gcse_prep/a12-t2-l11.py), the worksheet
(_tools/gcse_ws/a12-t2-l11.py) and AQA 7517/2 June 2023 Q3 with its examiner's report.
    python3 _tools/build_board_a12_l11_v2.py
writes _tools/board_decks/a12-t2-l11-v2.json and the migration that adds it to the database. Every cipher and XOR answer
below is worked out here and checked, so a typo in a hand-written answer stops the build."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def caesar(t, n): return "".join(A[(A.index(c) + n) % 26] if c in A else c for c in t)
def b8(x): return format(x, "08b")
def xor(a, b): return b8(int(a, 2) ^ int(b, 2))
def ch(c): return b8(ord(c))

# ---------- worked answers (checked) ----------
SEC = caesar("SECURITY", 4); assert SEC == "WIGYVMXC"
SEC_WRAP = SEC[:-1] + caesar("Y", 3)          # loses a step at Z→A: Y→B
SEC_START = caesar("SECURITY", 3)              # counts the starting letter as a step: shifts 3
SEC_BACK = caesar("SECURITY", -4)              # shifts backwards
assert len({SEC, SEC_WRAP, SEC_START, SEC_BACK}) == 4
XYZ = caesar("XYZ", 3); assert XYZ == "ABC"
KHOOR = caesar("HELLO", 3); assert KHOOR == "KHOOR"
ZOO = caesar("ZOO", 2); assert ZOO == "BQQ"
H, Z = ch("H"), ch("Z"); C_HZ = xor(H, Z); assert C_HZ == "00010010"
E = ch("E"); C_EZ = xor(E, Z)
# Bridge task: the key 01010010 used twice (same key as the worksheet's decrypt question)
K = "01010010"; M1, M2 = ch("I"), ch("L"); C1, C2 = xor(M1, K), xor(M2, K)
C12 = xor(C1, C2); assert C12 == xor(M1, M2); REC = xor(M1, C12); assert REC == M2 and chr(int(REC, 2)) == "L"
AND = lambda a, b: b8(int(a, 2) & int(b, 2)); OR = lambda a, b: b8(int(a, 2) | int(b, 2))
P, Q = "01001001", "01010001"
assert xor(P, Q) == "00011000" and OR(P, Q) == "01011001" and AND(P, Q) == "01000001"

def check_tf(prompt, correct, title="Check question"): return {"title": title, "mode": "tf", "prompt": prompt, "correct": correct}

S = []
# ---------- opener ----------
S.append({"section": "hinge", "title": "Caesar and Vernam", "mode": "display",
  "media": {"type": "text", "value": "Two symmetric ciphers at opposite extremes.\nCaesar: cracked in moments.\nVernam: perfectly secure, if the key is used properly."},
  "script": "Join at abity.co.uk/board. You did the prep, so I'm not reteaching it. Five quick questions first. Answer on your own, then I'll decide where we go next."})

# ---------- 1. HINGE QUESTIONS ----------
S.append({"section": "hinge", "title": "Hinge 1: wrap round", "mode": "shapes",
  "prompt": "Encrypt SECURITY with a Caesar key of 4.",
  "media": {"type": "text", "value": "SECURITY, key 4"},
  "options": [SEC, SEC_WRAP, SEC_START, SEC_BACK], "correct": 0,
  "misconceptions": [None, "Loses a step when wrapping from Z back to A", "Counts the starting letter as the first step of the shift", "Shifts backwards: mixes up encrypting and decrypting"],
  "script": f"AQA June 2023 3.1. Most wrong answers had one slip, on the Y. {SEC_WRAP}: the Y only moved 3. {SEC_START}: every letter moved 3. {SEC_BACK}: shifted the wrong way.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 2",
     "script": "Nearly all of you wrapped the Y round correctly. Moving on."},
    {"trigger": {"type": "wrong", "misconception": "Loses a step when wrapping from Z back to A", "min": 25}, "label": "Reteach: the wrap-round",
     "script": "This feels right because Z looks like the end of the line, so the jump to A doesn't feel like a move. It is a move. Count on your fingers from Y: Z is one, A is two, B is three, C is four. Every step counts, including Z to A.",
     "check": {"mode": "shapes", "prompt": "Encrypt XYZ with a Caesar key of 3.", "options": [XYZ, caesar("XYZ", 2), caesar("XYZ", 4), caesar("XYZ", -3)], "correct": 0,
               "misconceptions": [None, "Loses a step at the wrap-round", "Adds an extra step", "Shifts backwards"]}},
    {"trigger": {"type": "wrong", "misconception": "Counts the starting letter as the first step of the shift", "min": 25}, "label": "Reteach: where the count starts",
     "script": "Counting the letter you start on feels natural, like counting stairs from the one you're standing on. A shift of 4 means 4 moves. S to T is the first move. So S becomes W, not V. Put your finger on S and say one as you land on T.",
     "check": {"mode": "type", "prompt": "Encrypt the letter S with a Caesar key of 4. Type one letter.", "accept": ["W"],
               "wrong": [{"answers": ["V"], "misconception": "Still counting the starting letter"}, {"answers": ["O"], "misconception": "Shifts backwards"}]}},
    {"trigger": {"type": "wrong", "misconception": "Shifts backwards: mixes up encrypting and decrypting", "min": 25}, "label": "Reteach: which way to shift",
     "script": "Both directions use the same key, so it's easy to swap them. Encrypting moves forward through the alphabet. Decrypting moves back by the same number. Forward to hide, back to read.",
     "check": {"mode": "type", "prompt": f"Decrypt {KHOOR}. The Caesar key is 3.", "accept": ["HELLO"],
               "wrong": [{"answers": [caesar(KHOOR, 3)], "misconception": "Shifted forward instead of back"}]}},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the alphabet strip",
     "script": "Fresh example. Write the alphabet in a line and draw an arrow from Z back to A, so it's a loop. Encrypt ZEBRA with a key of 3 together: Z, A, B, C, so Z becomes C. E becomes H. The whole word is CHEUD. Then try the check question.",
     "check": {"mode": "type", "prompt": "Encrypt ZOO with a Caesar key of 2.", "accept": [ZOO],
               "wrong": [{"answers": [caesar("ZOO", -2)], "misconception": "Shifts backwards"}, {"answers": ["AQQ"], "misconception": "Loses a step at the wrap-round"}]}}]})

S.append({"section": "hinge", "title": "Hinge 2: the shared weakness", "mode": "shapes",
  "prompt": "A substitution cipher swaps each letter using a randomly arranged alphabet. Which weakness does it share with the Caesar cipher?",
  "options": ["Each letter is always replaced by the same letter, so frequency analysis works", "It has only 25 keys", "It can be cracked by trying every key in seconds", "Its method is public, so anyone can undo it"],
  "correct": 0,
  "misconceptions": [None, "Assumes every substitution cipher has as few keys as Caesar", "Thinks brute force works whatever the number of keys", "Thinks security comes from keeping the method secret"],
  "script": "AQA June 2023 3.2. The examiners said the common error was few keys or brute force. True of Caesar, false here: this cipher has about 4 × 10²⁶ keys.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 3",
     "script": "You spotted that the weakness is the letter pattern, not the key count. That is exactly where the examiners said most students went wrong."},
    {"trigger": {"type": "wrong", "misconception": "Assumes every substitution cipher has as few keys as Caesar", "min": 25}, "label": "Reteach: count the keys",
     "script": "Caesar's 25 keys is the fact everyone remembers, so it feels like the answer to any cipher question. Count this cipher's keys. A can go to any of 26 letters, B to any of the 25 left, and so on. That's 26 factorial, about 4 × 10²⁶. So few keys is Caesar's weakness only.",
     "check": check_tf("A substitution cipher with a randomly arranged alphabet has only 25 possible keys.", 1)},
    {"trigger": {"type": "wrong", "misconception": "Thinks brute force works whatever the number of keys", "min": 25}, "label": "Reteach: brute force needs a small key space",
     "script": "Computers are fast, so trying every key sounds like it always works. At a billion keys a second, 4 × 10²⁶ keys takes over ten billion years. Brute force only works when the key space is small. Frequency analysis ignores the key space completely.",
     "check": {"mode": "shapes", "prompt": "Which attack breaks a random-alphabet substitution cipher quickly?", "options": ["Frequency analysis", "Brute force", "Guessing the algorithm", "None: it can't be broken"], "correct": 0}},
    {"trigger": {"type": "wrong", "misconception": "Thinks security comes from keeping the method secret", "min": 25}, "label": "Reteach: the method is never the secret",
     "script": "Hiding the method feels safer. In cryptography the method is always assumed to be known. All the secrecy is in the key. Knowing the method of this cipher doesn't help without the key, but the letter pattern does.",
     "check": check_tf("A cipher is secure only if attackers don't know how the algorithm works.", 1)},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the letter E",
     "script": "Fresh example. In English, E is the most common letter, about one letter in eight. Encrypt a long message with any substitution cipher and E always becomes the same letter. That letter is now the most common in the ciphertext. Match the most common ciphertext letters to E, T, A and the message starts to appear. That's frequency analysis, and it works on Caesar and on this cipher.",
     "check": {"mode": "type", "prompt": "Name the attack that matches the most common ciphertext letters to the most common letters in English.",
               "accept": ["frequency analysis", "letter frequency analysis", "frequency attack"],
               "wrong": [{"answers": ["brute force", "brute force attack"], "misconception": "Mixes up trying every key with analysing letter patterns"}]}}]})

S.append({"section": "hinge", "title": "Hinge 3: the Vernam operation", "mode": "type",
  "prompt": "Name the logical operation the Vernam cipher uses to combine each bit of the plaintext with a bit of the key.",
  "accept": ["XOR", "exclusive or", "exclusive-or", "x-or", "x or", "EOR", "XOR gate", "an XOR"],
  "wrong": [
    {"answers": ["AND", "and gate", "an AND"], "misconception": "Thinks the key masks the plaintext bits (AND)"},
    {"answers": ["OR", "or gate", "an OR"], "misconception": "Mixes up XOR with inclusive OR"},
    {"answers": ["addition", "add", "adding", "binary addition", "shift", "shifting"], "misconception": "Thinks Vernam shifts or adds like Caesar"}],
  "script": "Typed, so it's recall, not recognition. Links to the logic gates from Term 1.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 4",
     "script": "XOR it is. Keep the truth table in your head: same bits give 0, different bits give 1."},
    {"trigger": {"type": "wrong", "misconception": "Thinks the key masks the plaintext bits (AND)", "min": 20}, "label": "Reteach: AND destroys information",
     "script": "AND feels right because the key seems to cover the message. Here's where it breaks. Any plaintext bit ANDed with a key bit of 0 gives 0, so a 0 in the ciphertext could have come from a 0 or a 1. You can't get the plaintext back. XOR can always be undone with the same key.",
     "check": {"mode": "type", "prompt": f"What is {P} XOR {Q}? Type all 8 bits.", "accept": [xor(P, Q)],
               "wrong": [{"answers": [AND(P, Q)], "misconception": "Used AND"}, {"answers": [OR(P, Q)], "misconception": "Used OR"}]}},
    {"trigger": {"type": "wrong", "misconception": "Mixes up XOR with inclusive OR", "min": 20}, "label": "Reteach: OR versus XOR",
     "script": "OR and XOR agree on three rows of the truth table, so they're easy to swap. They differ on one row: 1 and 1. OR gives 1. XOR gives 0. Exclusive means one or the other, not both.",
     "check": check_tf("1 XOR 1 = 1", 1)},
    {"trigger": {"type": "wrong", "misconception": "Thinks Vernam shifts or adds like Caesar", "min": 20}, "label": "Reteach: Vernam works on bits",
     "script": "We met Caesar first, so it's natural to expect another shift. Vernam doesn't touch letters. It turns each character into its binary code and combines it bit by bit with the key. Adding would carry into the next column. XOR never carries.",
     "check": check_tf("The Vernam cipher combines the plaintext and the key one bit at a time.", 0)},
    {"trigger": {"type": "split", "max": 45}, "label": "Full reteach: a light with two switches",
     "script": "Fresh example. A landing light with a switch at the top and the bottom of the stairs. Flip either switch and the light changes. Flip both and it's back where it started. That's XOR: different gives 1, the same gives 0. And doing it twice with the same key undoes it.",
     "check": {"mode": "type", "prompt": "What is 1 XOR 0?", "accept": ["1"], "wrong": [{"answers": ["0"], "misconception": "Thinks different bits give 0"}]}}]})

S.append({"section": "hinge", "title": "Hinge 4: what perfect security needs", "mode": "shapes",
  "prompt": "Which of these is NOT needed for the Vernam cipher to be perfectly secure?",
  "options": ["The algorithm is kept secret", "The key is truly random", "The key is used only once", "The key is at least as long as the plaintext"], "correct": 0,
  "misconceptions": [None, "Thinks any unpredictable-looking key will do", "Thinks a secret key can safely be reused", "Thinks a short key can be repeated to cover the message"],
  "script": "The method is public. All four conditions are about the key: truly random, at least as long as the message, used once, kept secret.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 5",
     "script": "Good. Say the key every time in the exam. AQA gave no mark for 'it must be used once'."},
    {"trigger": {"type": "wrong", "misconception": "Thinks any unpredictable-looking key will do", "min": 25}, "label": "Reteach: truly random",
     "script": "A key that looks random feels good enough. But most computer 'random' numbers come from a formula and a seed. If an attacker can work out the seed, they can rebuild the key. Truly random means every key is equally likely, and that's what makes every message equally likely.",
     "check": check_tf("A key made by a pseudo-random number generator gives the Vernam cipher perfect security.", 1)},
    {"trigger": {"type": "wrong", "misconception": "Thinks a secret key can safely be reused", "min": 25}, "label": "Reteach: used only once",
     "script": "If nobody else knows the key, reusing it feels safe. It isn't. XOR two ciphertexts made with the same key and the key cancels out. The attacker gets the two messages XORed together without ever seeing the key. We'll prove it in Going Deeper.",
     "check": check_tf("If the same Vernam key encrypts two messages, an attacker can learn something about them without knowing the key.", 0)},
    {"trigger": {"type": "wrong", "misconception": "Thinks a short key can be repeated to cover the message", "min": 25}, "label": "Reteach: as long as the message",
     "script": "Repeating a short key feels like using it once per character. It's actually reusing the key. Every repeat gives the attacker two bits of plaintext XORed with the same key bit. Each plaintext bit needs its own fresh key bit.",
     "check": check_tf("A 4-character Vernam key can safely encrypt a 12-character message if it is repeated three times.", 1)},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the spy's notepad",
     "script": "Fresh example. A spy and their handler each have the same pad of random letters. Each message uses a fresh page, as long as the message, and the page is burned afterwards. Random, long enough, once, secret. Nothing in that story needs the method to be hidden.",
     "check": {"mode": "shapes", "prompt": "Which condition is about the algorithm, not the key?", "options": ["None of them", "Truly random", "Used only once", "At least as long as the plaintext"], "correct": 0}}]})

S.append({"section": "hinge", "title": "Hinge 5: computational security", "mode": "shapes",
  "prompt": "A cipher with a 256-bit key is computationally secure. What does this mean?",
  "options": ["It could be broken in theory, but it would take far too long in practice", "It can never be broken", "It is secure because a computer runs it", "It stays secure however fast computers become"], "correct": 0,
  "misconceptions": [None, "Confuses computational security with perfect security", "Reads 'computational' as 'done by a computer'", "Thinks faster hardware makes no difference to it"],
  "script": "Spec: every cipher except Vernam can in theory be broken, given enough ciphertext and time.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Going Deeper",
     "script": "All five hinges done. On to what happens when someone breaks the rules."},
    {"trigger": {"type": "wrong", "misconception": "Confuses computational security with perfect security", "min": 25}, "label": "Reteach: breakable in theory",
     "script": "Longer than the age of the universe sounds the same as never. It isn't. Computationally secure means there is an answer and enough work finds it. Perfect security means the ciphertext holds no information at all, so no amount of work helps. Only Vernam has that.",
     "check": check_tf("A computationally secure cipher can be broken in theory, given enough time.", 0)},
    {"trigger": {"type": "wrong", "misconception": "Reads 'computational' as 'done by a computer'", "min": 25}, "label": "Reteach: what 'computational' means",
     "script": "The word computational makes it sound like it's about using a computer. It's about the computation an attacker would need. Secure because the amount of work to break it is impractically large.",
     "check": {"mode": "shapes", "prompt": "'Computationally secure' describes…", "options": ["How much work it takes to break the cipher", "Which computer runs the cipher", "How fast the cipher encrypts", "Whether the cipher uses binary"], "correct": 0}},
    {"trigger": {"type": "wrong", "misconception": "Thinks faster hardware makes no difference to it", "min": 25}, "label": "Reteach: faster computers erode it",
     "script": "Big key numbers feel permanent. But computational security is a race. Every time hardware gets faster, the time to break the cipher drops. Keys that were safe in the 1990s are cracked today. Only a properly used one-time pad doesn't care how fast the attacker's computer is.",
     "check": check_tf("Faster computers can make a computationally secure cipher less secure.", 0)},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the padlock and the vanishing message",
     "script": "Fresh example. A combination padlock with a billion codes: someone patient enough opens it eventually. That's computational security. Now a note that could equally be any message of that length. Even with every key in the world, you can't tell which message is real. That's perfect security.",
     "check": {"mode": "shapes", "prompt": "Which cipher stays secure however much computing power the attacker has?", "options": ["Vernam with a truly random one-time key", "A cipher with a 256-bit key", "A random-alphabet substitution cipher", "Caesar"], "correct": 0}}]})

# ---------- 2. GOING DEEPER: what if the key is reused? (links to the XOR gate, Term 1) ----------
S.append({"section": "deeper", "title": "What if the key is used twice?", "mode": "display",
  "media": {"type": "code", "value": f"Key K        {Z}   (Z)\n\nMessage M1   {H}   (H)\nC1 = M1 XOR K {C_HZ}\n\nMessage M2   {E}   (E)\nC2 = M2 XOR K {C_EZ}\n\nC1 XOR C2    {xor(C_HZ, C_EZ)}\nM1 XOR M2    {xor(H, E)}"},
  "prompt": "The same key encrypted two messages. Compare the last two rows.",
  "steps": ["C1 XOR C2 and M1 XOR M2 are identical.", "The attacker never saw the key, but now holds the two messages XORed together."],
  "script": "Going beyond the prep: a changed condition. Same key, two messages. Reveal the steps once they've compared the bottom two rows. Then cold call on the next three slides."})
S.append({"section": "deeper", "title": "Explain why: the key cancels", "mode": "display",
  "prompt": "Explain why C1 XOR C2 gives the attacker M1 XOR M2.",
  "steps": ["Model answer: C1 XOR C2 = M1 XOR K XOR M2 XOR K. K XOR K = 0, and anything XOR 0 is unchanged. So the key cancels and M1 XOR M2 is left."],
  "script": "Cold call. Thinking time first, then name someone. Listen for 'K XOR K is 0'. Reveal the model answer after two or three answers."})
S.append({"section": "deeper", "title": "Explain why: one message gives away the other", "mode": "display",
  "prompt": "The attacker guesses that M1 starts 'Dear'. Explain why this reveals the start of M2.",
  "steps": ["Model answer: the attacker XORs their guess of M1 with M1 XOR M2. M1 XOR M1 cancels, leaving M2. So one known or guessed message unlocks the other, with no key needed."],
  "script": "Cold call. Push for the mechanism, not 'they can work it out'. This is why the key must be used only once."})
S.append({"section": "deeper", "title": "Explain why: random, not just long", "mode": "display",
  "prompt": "A key is as long as the message and used once, but it comes from a predictable number generator. Explain why the cipher is no longer perfectly secure.",
  "steps": ["Model answer: perfect security needs every key to be equally likely, so that every plaintext is equally likely. A predictable generator makes some keys far more likely, so the ciphertext now gives the attacker information about the plaintext."],
  "script": "Cold call. Edge case: three conditions met, one missed. Link back to the spec: the key is chosen uniformly at random, so the ciphertext is uniformly distributed."})

# ---------- 3. MODELLED EXAM ANSWER ----------
EXQ = "Explain why the Vernam cipher is considered to offer perfect security. [3 marks]"
S.append({"section": "modelled", "title": "Exam question: what I notice", "mode": "display",
  "media": {"type": "text", "value": EXQ},
  "steps": ["Command word: Explain. So each point needs a because.", "3 marks: three linked points, not three separate facts.",
            "It asks why it is perfectly secure, not what the conditions are.", "Rule out: a list of key conditions on its own. That answers a State question.",
            "Rule out: 'it can't be cracked'. That repeats the question.", "Rule out: 'the method is more random'. The 2023 examiners gave that nothing."],
  "script": "Think aloud. Read the question twice. Underline Explain and why. Reveal one step at a time as you say it. Then cross out the three things you'd be tempted to write."})
S.append({"section": "modelled", "title": "Exam question: my plan", "mode": "display",
  "media": {"type": "text", "value": EXQ},
  "steps": ["1. The key is truly random: every key is equally likely.", "2. So every ciphertext, and every plaintext, is equally likely.",
            "3. So the ciphertext gives no information. Trying every key just gives every possible message."],
  "script": "Plan as a chain: cause, effect, consequence. Each link is one mark. This is the spec's wording: key chosen uniformly at random, so the ciphertext is uniformly distributed."})
S.append({"section": "modelled", "title": "Exam question: the finished answer", "mode": "display",
  "media": {"type": "text", "value": EXQ},
  "steps": ["The key is truly random and used only once, so every possible key is equally likely. [1]",
            "This means every possible plaintext of that length is equally likely to have produced the ciphertext: the ciphertext is uniformly distributed. [1]",
            "So the ciphertext gives an attacker no information about the plaintext. Trying every key just produces every possible message, with no way to tell which one was sent. [1]"],
  "script": "Write it with them, one sentence per mark. Point out 'the key' every time, never 'it'. Then ask which sentence they'd have missed."})

# ---------- 4. COMPARE AND CONTRAST ----------
S.append({"section": "compare", "title": "Two answers side by side", "mode": "display",
  "media": {"type": "compare",
            "left": {"title": "Answer A: 1 mark", "value": "There are only 25 keys so it is easy to crack. Also the letters are not random enough."},
            "right": {"title": "Answer B: 2 marks", "value": "There are only 25 possible keys, so an attacker can try every key in moments (brute force).\nEach letter is always encrypted to the same letter, so frequency analysis can be used."}},
  "prompt": "Question: Explain why the Caesar cipher is easily cracked. [2 marks]  Explain the key difference between A and B.",
  "steps": ["Model answer: both use the 25 keys point, but B gives a second, different weakness with its consequence: the same letter always maps to the same letter, so frequency analysis works. A's second point, 'not random enough', is vague and names no way of cracking the cipher, so it scores nothing."],
  "script": "Pairs for one minute, then cold call. Listen for 'different reason' and 'consequence'. Reveal the model answer. Link to Hinge 2: frequency analysis is the weakness that survives a bigger key space."})

# ---------- 5. BRIDGE TASK (same type as the hardest worksheet question: the reused key) ----------
S.append({"section": "bridge", "title": "Bridge task: crack a reused key", "mode": "display",
  "media": {"type": "code", "value": f"Two messages were sent with the same Vernam key.\n\nC1  {C1}\nC2  {C2}\n\nThe attacker knows the first message was the letter I ({M1}).\nFind the second letter. You never learn the key."},
  "steps": [f"Plan: C1 XOR C2 = M1 XOR M2, because the key cancels (K XOR K = 0).",
            f"C1 XOR C2 = {C1} XOR {C2} = {C12}. That is M1 XOR M2.",
            f"M2 = M1 XOR (M1 XOR M2) = {M1} XOR {C12} = {REC}.",
            f"{REC} is {int(REC, 2)} in denary, which is ASCII L. The second letter is L.",
            "Why it matters: the attacker found M2 without ever knowing the key. So the key must be used only once."],
  "script": "Same type as the worksheet's hardest question. Fade the support: do step 1 together, ask the class for step 2, reveal step 3 only if needed, then they finish steps 4 and 5 alone before you reveal."})
S.append({"section": "bridge", "title": "Worksheet time", "mode": "display",
  "media": {"type": "text", "value": "Open the worksheet: Encryption: Caesar and Vernam.\nCheck → Challenge → Apply → Create."},
  "script": "Open the worksheet in admin. Then end the board so its answers and names are deleted."})

DECK = {"title": "Encryption: Caesar and Vernam, full lesson (Y12 P2 T2 L11)", "course": "alevel", "scenes": S}

if __name__ == "__main__":
    json.dump(DECK, open(os.path.join(HERE, "board_decks", "a12-t2-l11-v2.json"), "w"), ensure_ascii=False, indent=1)
    sql = ("-- Full-lesson teacher-board deck for Year 12 Paper 2 Term 2 Lesson 11 (built by _tools/build_board_a12_l11_v2.py, needs board v2)\n"
           "insert into abity.board_decks (title, course, scenes)\nselect $t$" + DECK["title"] + "$t$, 'alevel', $deck$" + json.dumps(S, ensure_ascii=False) +
           "$deck$::jsonb\nwhere not exists (select 1 from abity.board_decks where title = $t$" + DECK["title"] + "$t$);\n")
    open(os.path.join(ROOT, "supabase", "migrations", "20261205090100_board_deck_a12_t2_l11_full.sql"), "w").write(sql)
    routes = sum(len(s.get("routes", [])) for s in S)
    print("a12-t2-l11-v2:", len(S), "slides,", routes, "routes,", sum(1 for s in S for r in s.get("routes", []) if r.get("check")), "check questions")
