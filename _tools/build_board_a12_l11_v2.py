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
  "script": "Join at abity.co.uk/board. You did the prep, so I'm not reteaching it. Five quick questions first. Answer on your own, then tap how sure you are. Anyone who hasn't finished the prep gets a catch-up task on their screen."})

# ---------- 1. HINGE QUESTIONS ----------
S.append({"section": "hinge", "title": "Hinge 1: wrap round", "mode": "type",
  "prompt": "Encrypt SECURITY with a Caesar key of 4. Type the ciphertext.",
  "media": {"type": "text", "value": "SECURITY, key 4"},
  "accept": [SEC],
  "wrong": [{"answers": [SEC_WRAP], "misconception": "Loses a step when wrapping from Z back to A"},
            {"answers": [SEC_START], "misconception": "Counts the starting letter as the first step of the shift"},
            {"answers": [SEC_BACK], "misconception": "Shifts backwards: mixes up encrypting and decrypting"}],
  "script": f"AQA June 2023 3.1. Most wrong answers had one slip, on the Y. {SEC_WRAP}: the Y only moved 3. {SEC_START}: every letter moved 3. {SEC_BACK}: shifted the wrong way.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 2",
     "script": "Nearly all of you wrapped the Y round correctly. Moving on."},
    {"trigger": {"type": "wrong", "misconception": "Loses a step when wrapping from Z back to A", "min": 20}, "label": "Reteach: the wrap-round",
     "script": "This feels right because Z looks like the end of the line, so the jump to A doesn't feel like a move. It is a move. Count on your fingers from Y: Z is one, A is two, B is three, C is four. Every step counts, including Z to A.",
     "check": {"mode": "shapes", "prompt": "Encrypt XYZ with a Caesar key of 3.", "options": [XYZ, caesar("XYZ", 2), caesar("XYZ", 4), caesar("XYZ", -3)], "correct": 0,
               "misconceptions": [None, "Loses a step at the wrap-round", "Adds an extra step", "Shifts backwards"]}},
    {"trigger": {"type": "wrong", "misconception": "Counts the starting letter as the first step of the shift", "min": 20}, "label": "Reteach: where the count starts",
     "script": "Counting the letter you start on feels natural, like counting stairs from the one you're standing on. A shift of 4 means 4 moves. S to T is the first move. So S becomes W, not V. Put your finger on S and say one as you land on T.",
     "check": {"mode": "type", "prompt": "Encrypt the letter S with a Caesar key of 4. Type one letter.", "accept": ["W"],
               "wrong": [{"answers": ["V"], "misconception": "Still counting the starting letter"}, {"answers": ["O"], "misconception": "Shifts backwards"}]}},
    {"trigger": {"type": "wrong", "misconception": "Shifts backwards: mixes up encrypting and decrypting", "min": 20}, "label": "Reteach: which way to shift",
     "script": "Both directions use the same key, so it's easy to swap them. Encrypting moves forward through the alphabet. Decrypting moves back by the same number. Forward to hide, back to read.",
     "check": {"mode": "type", "prompt": f"Decrypt {KHOOR}. The Caesar key is 3.", "accept": ["HELLO"],
               "wrong": [{"answers": [caesar(KHOOR, 3)], "misconception": "Shifted forward instead of back"}]}},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the alphabet strip",
     "script": "Fresh example. Write the alphabet in a line and draw an arrow from Z back to A, so it's a loop. Encrypt ZEBRA with a key of 3 together: Z, A, B, C, so Z becomes C. E becomes H. The whole word is CHEUD. Then try the check question.",
     "check": {"mode": "type", "prompt": "Encrypt ZOO with a Caesar key of 2.", "accept": [ZOO],
               "wrong": [{"answers": [caesar("ZOO", -2)], "misconception": "Shifts backwards"}, {"answers": ["AQQ"], "misconception": "Loses a step at the wrap-round"}]}}]})

S.append({"section": "hinge", "title": "Hinge 2: the shared weakness", "mode": "shapes",
  "prompt": "A substitution cipher swaps each letter using a randomly arranged alphabet. Which weakness does it share with the Caesar cipher?",
  "options": ["Each letter always becomes the same letter, so frequency analysis works", "It has only 25 possible keys, so an attacker can try every one of them", "Brute force cracks it in seconds, because computers try keys so quickly", "Its method is public, so anyone who knows the method can easily undo it"],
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
  "prompt": "A Vernam key is truly random, kept secret and at least as long as the message. Which other condition gives perfect security?",
  "options": ["The key is used only once, then destroyed", "The XOR method is kept secret from attackers", "The key is changed at least once every week", "The key is at least twice as long as the message"], "correct": 0,
  "misconceptions": [None, "Thinks the method must be kept secret", "Thinks changing the key regularly is enough", "Thinks a longer key adds more security"],
  "script": "The fourth condition is the key is used once. The method is public, a weekly key is reused all week, and extra length adds nothing once the key covers the message.",
  "routes": [
    {"trigger": {"type": "correct", "min": 80}, "label": "Skip ahead to Hinge 5",
     "script": "Good. Say the key every time in the exam. AQA gave no mark for 'it must be used once'."},
    {"trigger": {"type": "wrong", "misconception": "Thinks the method must be kept secret", "min": 25}, "label": "Reteach: the method is public",
     "script": "Hiding the method feels like extra protection. But XOR is in every textbook, and the Vernam cipher is still perfectly secure. All the secrecy is in the key. If the security relied on hiding the method, one leak would break every message.",
     "check": check_tf("The Vernam cipher's security comes from the key, not from hiding the XOR method.", 0)},
    {"trigger": {"type": "wrong", "misconception": "Thinks changing the key regularly is enough", "min": 25}, "label": "Reteach: once means once",
     "script": "Changing the key every week sounds careful. But every message sent that week uses the same key, so that key is reused many times. XOR any two of those ciphertexts and the key cancels out. Each message needs its own fresh key.",
     "check": check_tf("Using one Vernam key for every message sent in a single day is safe.", 1)},
    {"trigger": {"type": "wrong", "misconception": "Thinks a longer key adds more security", "min": 25}, "label": "Reteach: long enough is enough",
     "script": "Longer keys usually mean more security, so this feels right. Here, each plaintext bit is XORed with one key bit. Once every bit has its own random key bit, extra key is never used. What matters is that no key bit is ever used twice.",
     "check": {"mode": "shapes", "prompt": "A message is 10 characters long. Which Vernam key gives perfect security?",
               "options": ["10 random characters, used once", "20 random characters, used twice", "5 random characters, repeated", "10 characters from a dictionary"], "correct": 0,
               "misconceptions": [None, "Thinks extra length makes reuse safe", "Thinks a short key can be repeated", "Thinks any key of the right length will do"]}},
    {"trigger": {"type": "split", "max": 40}, "label": "Full reteach: the spy's notepad",
     "script": "Fresh example. A spy and their handler each have the same pad of random letters. Each message uses a fresh page, as long as the message, and the page is burned afterwards. Random, long enough, once, secret. Nothing in that story needs the method to be hidden.",
     "check": {"mode": "type", "prompt": "How many times can a Vernam key be used? Type a word or a number.",
               "accept": ["once", "only once", "one", "1", "one time", "used once", "used only once"],
               "wrong": [{"answers": ["twice", "two", "2"], "misconception": "Thinks a key can be reused once"}, {"answers": ["unlimited", "any", "as many as you like", "many"], "misconception": "Thinks a secret key can be reused"}]}}]})

S.append({"section": "hinge", "title": "Hinge 5: computational security", "mode": "shapes",
  "prompt": "A cipher with a 256-bit key is computationally secure. What does this mean?",
  "options": ["It could be broken in theory, but it would take far too long in practice", "It can never be broken, however much time or computing power is used", "It is secure because a computer is needed to encrypt and decrypt it", "It stays just as secure however fast computers become in the future"], "correct": 0,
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
     "check": {"mode": "shapes", "prompt": "'Computationally secure' describes…", "options": ["How much work it takes to break the cipher", "Which computer is used to run the cipher", "How quickly the cipher encrypts a message", "Whether the cipher works on binary or letters"], "correct": 0}},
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
  "script": "Going beyond the prep: a changed condition. Same key, two messages. Reveal the steps once they've compared the bottom two rows. Everyone types an answer to each of the next three."})
S.append({"section": "deeper", "title": "Explain why: the key cancels", "mode": "type", "long": True,
  "prompt": "Explain why C1 XOR C2 gives the attacker M1 XOR M2.",
  "steps": ["Model answer: C1 XOR C2 = M1 XOR K XOR M2 XOR K. K XOR K = 0, and anything XOR 0 is unchanged. So the key cancels and M1 XOR M2 is left."],
  "script": "Everyone types an answer first, then cold call. Pick a strong and a weak answer to show without names. Listen for 'K XOR K is 0'. Reveal the model answer after two or three answers."})
S.append({"section": "deeper", "title": "Explain why: one message gives away the other", "mode": "type", "long": True,
  "prompt": "The attacker guesses that M1 starts 'Dear'. Explain why this reveals the start of M2.",
  "steps": ["Model answer: the attacker XORs their guess of M1 with M1 XOR M2. M1 XOR M1 cancels, leaving M2. So one known or guessed message unlocks the other, with no key needed."],
  "script": "Everyone types, then cold call. Push for the mechanism, not 'they can work it out'. This is why the key must be used only once."})
S.append({"section": "deeper", "title": "Explain why: random, not just long", "mode": "type", "long": True,
  "prompt": "A key is as long as the message and used once, but it comes from a predictable number generator. Explain why the cipher is no longer perfectly secure.",
  "steps": ["Model answer: perfect security needs every key to be equally likely, so that every plaintext is equally likely. A predictable generator makes some keys far more likely, so the ciphertext now gives the attacker information about the plaintext."],
  "script": "Everyone types, then cold call. Edge case: three conditions met, one missed. Link back to the spec: the key is chosen uniformly at random, so the ciphertext is uniformly distributed."})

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
S.append({"section": "modelled", "title": "Your turn", "mode": "type", "long": True,
  "media": {"type": "text", "value": "Explain why the Caesar cipher does not offer perfect security. [3 marks]"},
  "prompt": "Your turn. Use the same chain: cause, effect, consequence. One sentence per mark.",
  "steps": ["Model answer: there are only 25 possible keys [1], so an attacker can try every key and see which one gives readable text [1]. Also each letter always becomes the same letter, so the ciphertext keeps the plaintext's letter frequencies and reveals information about it [1]."],
  "script": "Five minutes, on their own. Show two answers without names: one strong, one that lists facts with no because. Then reveal the model."})

# ---------- 4. COMPARE AND CONTRAST ----------
S.append({"section": "compare", "title": "Two answers side by side", "mode": "shapes",
  "options": ["Answer A scores more", "Answer B scores more", "They score the same", "Neither of them scores"], "correct": 1,
  "misconceptions": ["Thinks 'not random enough' names a weakness", None, "Thinks the 25 keys point is all that counts", "Thinks both answers are too vague to score"],
  "media": {"type": "compare",
            "left": {"title": "Answer A: 1 mark", "value": "There are only 25 keys so it is easy to crack. Also the letters are not random enough."},
            "right": {"title": "Answer B: 2 marks", "value": "There are only 25 possible keys, so an attacker can try every key in moments (brute force).\nEach letter is always encrypted to the same letter, so frequency analysis can be used."}},
  "prompt": "Question: Explain why the Caesar cipher is easily cracked. [2 marks] Vote: which answer scores more marks. Then explain the key difference.",
  "steps": ["Model answer: both use the 25 keys point, but B gives a second, different weakness with its consequence: the same letter always maps to the same letter, so frequency analysis works. A's second point, 'not random enough', is vague and names no way of cracking the cipher, so it scores nothing."],
  "script": "Vote first, then pairs for one minute, then cold call. Listen for 'different reason' and 'consequence'. Reveal the model answer. Link to Hinge 2: frequency analysis is the weakness that survives a bigger key space."})

# ---------- 5. BRIDGE TASK (same type as the hardest worksheet question: the reused key) ----------
S.append({"section": "bridge", "title": "Bridge task: crack a reused key", "mode": "display",
  "media": {"type": "code", "value": f"Two messages were sent with the same Vernam key.\n\nC1  {C1}\nC2  {C2}\n\nThe attacker knows the first message was the letter I ({M1}).\nFind the second letter. You never learn the key."},
  "steps": [f"Plan: C1 XOR C2 = M1 XOR M2, because the key cancels (K XOR K = 0).",
            f"C1 XOR C2 = {C1} XOR {C2} = {C12}. That is M1 XOR M2.",
            f"M2 = M1 XOR (M1 XOR M2) = {M1} XOR {C12} = {REC}.",
            f"{REC} is {int(REC, 2)} in denary, which is ASCII L. The second letter is L.",
            "Why it matters: the attacker found M2 without ever knowing the key. So the key must be used only once."],
  "script": "Same type as the worksheet's hardest question. Fade the support: do step 1 together, ask the class for step 2, reveal step 3 only if needed, then they finish steps 4 and 5 alone before you reveal."})
ZOOM = caesar("ZOOM", 5); assert ZOOM == "ETTR"
S.append({"section": "exit", "title": "Exit 1: Caesar", "mode": "type",
  "prompt": "Encrypt ZOOM with a Caesar key of 5. Type the ciphertext.", "accept": [ZOOM],
  "wrong": [{"answers": ["D" + ZOOM[1:]], "misconception": "Loses a step when wrapping from Z back to A"},
            {"answers": [caesar("ZOOM", 4)], "misconception": "Counts the starting letter as the first step of the shift"},
            {"answers": [caesar("ZOOM", -5)], "misconception": "Shifts backwards: mixes up encrypting and decrypting"}],
  "script": "On your own, no discussion. This checks whether the wrap-round reteach worked."})
S.append({"section": "exit", "title": "Exit 2: a reused key", "mode": "shapes",
  "prompt": "Two messages were encrypted with the same Vernam key. What can an attacker work out without the key?",
  "options": ["The two messages XORed together", "The key, by XORing the two ciphertexts", "Nothing: each message is still perfectly secure", "The first message, but never the second one"], "correct": 0,
  "misconceptions": [None, "Thinks C1 XOR C2 gives the key", "Thinks reusing a key keeps perfect security", "Thinks one message can't reveal the other"],
  "script": "On your own. If more than a fifth get this wrong, start next lesson with the Going Deeper slides again."})
S.append({"section": "exit", "title": "Worksheet time", "mode": "display",
  "media": {"type": "text", "value": "Open the worksheet: Encryption: Caesar and Vernam.\nCheck → Challenge → Apply → Create."},
  "script": "Open the worksheet in admin. End the board when the lesson finishes: the summary email comes to you, then every answer and name is deleted."})

# ---------- background for the teacher (laptop only) ----------
INFO = {
 "Caesar and Vernam": "Spec AQA 7517 4.5.6.10. Caesar and Vernam sit at opposite extremes: Caesar has no real security, Vernam has perfect security. Ciphers in between (AES, RSA) rely on computational security. Both Caesar and Vernam are symmetric: the same key encrypts and decrypts. Students are assessed on both, and other ciphers may appear in questions to test the same ideas.",
 "Hinge 1: wrap round": f"Caesar: shift every letter by the key, wrapping Z round to A, so it works mod 26. SECURITY with key 4: S→W, E→I, C→G, U→Y, R→V, I→M, T→X, Y→C, giving {SEC}. Only Y needs to wrap (Y, Z, A, B, C). AQA 7517/2 June 2023 3.1 was worth 1 mark, all letters right. Only 25 useful keys (0 and 26 change nothing).",
 "Hinge 2: the shared weakness": "Any simple substitution cipher maps each plaintext letter to one fixed ciphertext letter, so letter frequencies survive encryption and frequency analysis works (E is about 12% of English text, then T, A, O). A random-alphabet substitution has 26! (about 4 × 10²⁶) keys, so brute force is useless against it, unlike Caesar's 25. June 2023 3.2: 'few keys' or 'brute force' got no mark because they are not true of both ciphers. 3.3 (why it is harder than Caesar): more keys, or knowing one letter's mapping reveals nothing about the others. 'More random' on its own was too vague.",
 "Hinge 3: the Vernam operation": "Vernam (one-time pad) works on binary codes: each plaintext bit is XORed with the matching key bit. XOR truth table: 0⊕0=0, 0⊕1=1, 1⊕0=1, 1⊕1=0 (same gives 0, different gives 1). XOR is its own inverse: (P ⊕ K) ⊕ K = P, so decrypting uses the same operation and the same key. AND and OR can't be undone like this: AND with a key bit of 0 always gives 0, OR with a key bit of 1 always gives 1, so information is lost.",
 "Hinge 4: what perfect security needs": "Perfect security needs all four key conditions: truly random (every key equally likely), at least as long as the plaintext, used only once, kept secret (known only to sender and receiver). The algorithm (XOR) is public. A key changed weekly is still reused for every message that week. Extra key length beyond the message adds nothing. June 2023 3.4: about half the cohort got 2/2; the commonest loss was writing 'it must be used once' instead of 'the key'.",
 "Hinge 5: computational security": "Spec wording: Vernam is the only cipher mathematically proved to be completely secure; every other cipher's worth rests on computational security. In theory any of them can be broken given enough ciphertext and time, but with a big enough key the time is impractical. Faster hardware (and better attacks) shrink that time, which is why key lengths grow over the years. A properly used one-time pad is unaffected by computing power.",
 "What if the key is used twice?": f"XOR rules used here: K ⊕ K = 0, X ⊕ 0 = X, and XOR can be done in any order. C1 = M1 ⊕ K and C2 = M2 ⊕ K, so C1 ⊕ C2 = M1 ⊕ M2. Worked numbers on the slide: H ({H}) and E ({E}) with key Z ({Z}). Historical link: the Venona project broke Soviet messages in the 1940s because one-time pad pages had been reused.",
 "Explain why: the key cancels": "C1 ⊕ C2 = (M1 ⊕ K) ⊕ (M2 ⊕ K) = M1 ⊕ M2 ⊕ (K ⊕ K) = M1 ⊕ M2 ⊕ 0 = M1 ⊕ M2. Bit by bit: wherever the key bit is 1 it flips both messages' bits, and flipping twice undoes it. Credit any answer that says the key cancels because K XOR K is 0.",
 "Explain why: one message gives away the other": "Known-plaintext ('crib dragging'): the attacker slides a likely word such as 'Dear', 'the' or a date along M1 ⊕ M2. Where the guess is right, XORing gives readable text from M2. Each recovered piece of M2 then helps guess more of M1, and so on. No key is ever needed.",
 "Explain why: random, not just long": "Spec: since the key is chosen uniformly at random, the ciphertext is also uniformly distributed. A pseudo-random generator produces a long key from a short seed, so the real key space is only the number of possible seeds. That is computational security at best, not perfect security. Hardware random sources (thermal noise, radioactive decay) are used for real one-time pads.",
 "Exam question: what I notice": "Command words: State (a fact, no reason), Describe (what it is or does), Explain (why or how: each point needs a reason), Compare (similarities and differences, both sides). For a 3-mark Explain, the mark scheme usually wants a chain of three linked points. Examiners don't credit restating the question.",
 "Exam question: my plan": "Mark points to aim for (my scheme, in AQA's style): key truly random / chosen uniformly so every key is equally likely (1); so every plaintext of that length is equally likely / ciphertext is uniformly distributed (1); so the ciphertext gives no information about the plaintext / brute force just produces every possible message with no way to choose (1). Also accept: key used once, so no patterns build up across messages.",
 "Exam question: the finished answer": "Three sentences, one per mark, each starting from the previous one. 'The key' is named every time. Common ways to lose marks: listing conditions with no reason, 'it can't be cracked' (restates the question), and vague use of 'random' about the method rather than the key.",
 "Two answers side by side": "Mark scheme points for 'why Caesar is easily cracked' (2 marks): only 25 keys (1), so every key can be tried quickly / brute force (1); each letter always becomes the same letter (1), so frequency analysis works (1). Max 2. Answer A gets 1 for the 25 keys point. 'Not random enough' names no weakness, so it scores nothing.",
 "Bridge task: crack a reused key": f"Worked values: key K = {K}, M1 = I ({M1}), M2 = L ({M2}). C1 = {C1}, C2 = {C2}. C1 ⊕ C2 = {C12} = M1 ⊕ M2. M1 ⊕ {C12} = {REC} = 76 = 'L'. The worksheet's hardest question (3 marks) asks what C1 XOR C2 gives the attacker and why it matters: the key cancels (1), giving M1 XOR M2 (1), so a known or guessed message reveals the other and the key must only be used once (1).",
 "Your turn": "Mark points (my scheme, AQA style): only 25 keys (1); so brute force / every key can be tried (1); each letter always maps to the same letter, so frequency analysis works / the ciphertext reveals the plaintext's letter pattern (1). Also credit: the ciphertext gives information about the plaintext, unlike Vernam. Students tend to list facts with no consequence: point at the missing 'so'.",
 "Exit 1: Caesar": f"ZOOM with key 5: Z→E (wraps: Z, A, B, C, D, E), O→T, O→T, M→R, giving {ZOOM}. DTTR = lost a step at the wrap. A wrong answer here after a wrap-round reteach means the reteach didn't stick for that student: their name is in the end-of-lesson email.",
 "Exit 2: a reused key": "C1 ⊕ C2 = M1 ⊕ M2: the key cancels, but it is not revealed. The attacker gets the two messages combined, and one known or guessed message then gives the other. Check the summary email for who chose 'the key' (thinks C1 XOR C2 gives K).",
 "Worksheet time": "The worksheet runs Check, Challenge, Apply, Create. Apply includes the reused-key question just modelled in the Bridge Task, a Be the Examiner on the 'it must be used once' wording, and a C# Caesar program. Ending the board emails you the summary, with the names behind each misconception, before it deletes them.",
}
for sc in S:
    assert sc["title"] in INFO, sc["title"]
    sc["info"] = INFO[sc["title"]]

# ---------- spread the right answers across the shapes ----------
import random
RNG = random.Random(11)
def move_correct(q, target):
    """Reorder a shapes question so the right answer sits at `target`; the wrong options are shuffled, keeping each
    option with its misconception."""
    n = len(q["options"]); mis = q.get("misconceptions") or [None] * n
    pairs = list(zip(q["options"], mis)); right = pairs.pop(q["correct"]); RNG.shuffle(pairs); pairs.insert(target, right)
    q["options"] = [p[0] for p in pairs]; q["correct"] = target
    if q.get("misconceptions"): q["misconceptions"] = [p[1] for p in pairs]
TARGETS = iter([2, 1, 3, 0, 1, 3, 0, 2, 3, 2, 0, 1, 2, 3, 1, 0] * 3)
for sc in S:
    if sc.get("mode") == "shapes": move_correct(sc, next(TARGETS))
    for r in sc.get("routes", []):
        c = r.get("check")
        if c and c.get("mode") == "shapes": move_correct(c, next(TARGETS))
    if sc.get("mode") == "shapes":
        assert sc["options"][sc["correct"]] and sc["misconceptions"][sc["correct"]] is None

MINUTES = {"Caesar and Vernam": 1, "Hinge 1: wrap round": 3, "Hinge 2: the shared weakness": 3, "Hinge 3: the Vernam operation": 3,
  "Hinge 4: what perfect security needs": 3, "Hinge 5: computational security": 3, "What if the key is used twice?": 3,
  "Explain why: the key cancels": 3, "Explain why: one message gives away the other": 3, "Explain why: random, not just long": 3,
  "Exam question: what I notice": 2, "Exam question: my plan": 2, "Exam question: the finished answer": 2, "Your turn": 5,
  "Two answers side by side": 4, "Bridge task: crack a reused key": 6, "Exit 1: Caesar": 2, "Exit 2: a reused key": 2, "Worksheet time": 7}
for sc in S: sc["minutes"] = MINUTES[sc["title"]]
assert sum(MINUTES.values()) == 60, sum(MINUTES.values())

DECK = {"title": "Encryption: Caesar and Vernam, full lesson (Y12 P2 T2 L11)", "course": "alevel", "prep": "a12-t2-l11",
  "catchup": "You haven't reached 75% of the prep yet. Open it now (abity.co.uk/gcse/a12-t2-l11) and do Caesar cipher and Vernam cipher while the class answers the hinge questions. Then join back in.",
  "scenes": S}

if __name__ == "__main__":
    json.dump(DECK, open(os.path.join(HERE, "board_decks", "a12-t2-l11-v2.json"), "w"), ensure_ascii=False, indent=1)
    META = json.dumps({"prep": DECK["prep"], "catchup": DECK["catchup"]}, ensure_ascii=False)
    # The deck was first added by 20261205090100; this migration brings it up to date (board v3 lesson rules)
    sql = ("-- Y12 P2 T2 L11 full lesson, rebuilt to the board v3 lesson rules (built by _tools/build_board_a12_l11_v2.py)\n"
           "update abity.board_decks set scenes = $deck$" + json.dumps(S, ensure_ascii=False) + "$deck$::jsonb, meta = $meta$" + META +
           "$meta$::jsonb where title = $t$" + DECK["title"] + "$t$;\n")
    open(os.path.join(ROOT, "supabase", "migrations", "20261205120100_board_deck_a12_l11_v3.sql"), "w").write(sql)
    routes = sum(len(s.get("routes", [])) for s in S)
    print("a12-t2-l11-v2:", len(S), "slides,", routes, "routes,", sum(1 for s in S for r in s.get("routes", []) if r.get("check")), "check questions")
