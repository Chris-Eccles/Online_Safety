# A Level prep: Symmetric encryption, Caesar and Vernam (AQA 7517 4.5.6.10). Year 12 Paper 2, Term 2 Lesson 11.
# Build with: python3 _tools/build_gcse_prep.py a12-t2-l11
# AQA 7517/2 June 2023 Q3 and its examiner's report: Caesar slips are nearly always on the letter that wraps round
# (Y in SECURITY); "brute force" is wrongly given as the weakness shared with other substitution ciphers (the shared
# weakness is that each letter always maps to the same letter, so frequency analysis works); Vernam conditions must
# name "the key", not "it"; vague use of "random" ("the method is more random") earns nothing.
COURSE = "alevel"
SPEC = "AQA 7517 4.5.6.10 Encryption"
LESSON = "Year 12 · Paper 2 · Term 2 · Lesson 11"
VIDEO = ""          # e.g. "/gcse/video/a12-t2-l11.mp4" once the video is made
MINUTES = 8

PAGE = {
 "title": "Encryption: Caesar and Vernam", "tint": "#E8EEF6",
 "ranks": ["Plaintext", "Shifter", "Code Breaker", "Key Keeper", "Cryptanalyst"],
 "watch": {
  "heading": "Two ciphers at opposite extremes", "sub": "Make a prediction, then read the key idea.",
  "predict": {"q": "A message is encrypted with a Caesar cipher. How many different keys would an attacker need to try, at most, to read it?",
              "options": ["25", "26 factorial (about 4 × 10<sup>26</sup>)", "2<sup>128</sup>", "It can't be cracked"], "answer": 0,
              "right": "Correct. A shift of 0 or 26 leaves the text unchanged, so only 25 shifts are worth trying. A computer tries them all instantly.",
              "wrong": "The key is just a shift along the alphabet. Count how many useful shifts there are."},
  "definition": "<p><b>Encryption</b> is turning data into a form that cannot be understood without the key, so only the intended recipient can read it.</p><ul>"
                "<li><b>Plaintext:</b> the original, readable message.</li>"
                "<li><b>Ciphertext:</b> the encrypted message.</li>"
                "<li><b>Cipher:</b> the algorithm used to encrypt and decrypt.</li>"
                "<li><b>Key:</b> the value the cipher uses, so the same algorithm gives different ciphertext with different keys.</li></ul>"
                "<p>The Caesar cipher and the Vernam cipher are both <b>symmetric</b>: the same key encrypts and decrypts. "
                "Caesar is trivially cracked. Vernam, used properly, offers <b>perfect security</b>.</p>",
  "defcheck": {"q": "Which word describes the scrambled message that is sent?", "options": ["Ciphertext", "Plaintext", "Cipher", "Key"], "answer": 0,
               "right": "Correct. Plaintext goes in, ciphertext comes out. The cipher is the method itself.",
               "wrong": "The cipher is the algorithm and plaintext is the readable original."}},
 "ideas": [
  {"tab": "Caesar cipher", "heading": "Shift every letter by the same amount", "sub": "Easy to use, and just as easy to break.",
   "learn": [
    {"t": "flow", "h": "Encrypting with a key of 3", "steps": [["📝", "<b>Plaintext</b><br>ZEBRA"], ["➡️", "<b>Shift each letter 3 places on</b><br>Z wraps round to C"], ["🔒", "<b>Ciphertext</b><br>CHEUD"]]},
    {"t": "read", "html": "<p>The key is the size of the shift. To encrypt, move each letter that many places forward; to decrypt, move it back the same number of places. "
                          "Letters near the end of the alphabet <b>wrap round</b> to the start: with a shift of 4, Y becomes C.</p>"
                          "<p>Two reasons it is easily cracked:</p><ul>"
                          "<li><b>Very few keys.</b> Only 25 useful shifts, so a <b>brute-force attack</b> (trying every key) succeeds in moments.</li>"
                          "<li><b>Each letter always becomes the same letter.</b> E is the most common letter in English, so the most common ciphertext letter is probably E. "
                          "This is <b>frequency analysis</b>, and it also breaks other substitution ciphers that have far more keys.</li></ul>"},
    {"t": "mistake", "html": "shifting the last few letters of the alphabet wrongly. AQA's examiners found that most wrong answers to \"encrypt SECURITY with a key of 4\" had one slip, nearly always the Y, which wraps round to C."}],
   "checks": [
    {"type": "choice", "q": "Encrypt <b>HELLO</b> with a Caesar cipher and a key of 3.", "options": ["KHOOR", "EBIIL", "KHOOQ", "IFMMP"], "answer": 0,
     "right": "Correct: H→K, E→H, L→O, L→O, O→R.", "wrong": "Move each letter three places forward in the alphabet."},
    {"type": "choice", "q": "A different substitution cipher swaps each letter for a randomly chosen letter, with no pattern. Which weakness does it <b>share</b> with the Caesar cipher?",
     "options": ["Each plaintext letter is always replaced by the same ciphertext letter, so frequency analysis works", "It has only 25 keys", "It can be cracked by trying every key quickly", "It needs a key as long as the message"], "answer": 0,
     "right": "Correct. That cipher has about 4 × 10<sup>26</sup> keys, so brute force is not the shared weakness; letter frequencies are.", "wrong": "This cipher has a huge number of keys, so it is not the number of keys. What stays the same in both?"}]},
  {"tab": "Vernam cipher", "heading": "XOR every bit with a one-time pad", "sub": "The only cipher proved mathematically to be unbreakable.",
   "learn": [
    {"t": "read", "html": "<p>The Vernam cipher (one-time pad) works on the binary codes of the characters. Each bit of the plaintext is combined with the matching bit of the key using <b>XOR</b>:</p>"
                          "<ul><li>0 XOR 0 = 0 and 1 XOR 1 = 0 (the same bits give 0)</li><li>0 XOR 1 = 1 and 1 XOR 0 = 1 (different bits give 1)</li></ul>"
                          "<p>To decrypt, XOR the ciphertext with the <b>same key</b>. XORing twice with the same bit always gives back the original bit, so the plaintext reappears.</p>"},
    {"t": "compare", "h": "Encrypting the letter H with the key letter Z", "cols": [["Plaintext H", "📝", ["ASCII 72", "01001000"]], ["Key Z", "🔑", ["ASCII 90", "01011010"]], ["Ciphertext", "🔒", ["XOR of the two rows", "00010010 (denary 18)"]]]},
    {"t": "tip", "html": "lay XOR questions out in columns: plaintext bits on one row, key bits underneath, result below. Line the bits up carefully, because a single slip changes the character."}],
   "checks": [
    {"type": "choice", "q": "What is <b>01001001</b> XOR <b>01010001</b>?", "options": ["00011000", "01011001", "01000001", "10110110"], "answer": 0,
     "right": "Correct. Only the columns where the bits differ give 1.", "wrong": "Compare each column: same bits give 0, different bits give 1. 01011001 is OR and 01000001 is AND."},
    {"type": "choice", "q": "Ciphertext 00010010 was made with the key 01011010. What is the plaintext?", "options": ["01001000 (H)", "01011010 (Z)", "00010010", "10110111"], "answer": 0,
     "right": "Correct. XOR the ciphertext with the same key and the original H comes back.", "wrong": "Decrypting uses the same operation with the same key: XOR again."}]},
  {"tab": "Perfect security", "heading": "Why Vernam can't be cracked, and everything else can", "sub": "Perfect security versus computational security.",
   "learn": [
    {"t": "read", "html": "<p>The Vernam cipher has <b>perfect security</b> only when the key:</p><ul>"
                          "<li>is <b>truly random</b>, chosen uniformly so every key is equally likely</li>"
                          "<li>is <b>at least as long as the plaintext</b></li>"
                          "<li>is <b>used only once</b>, then destroyed</li>"
                          "<li>is <b>kept secret</b>, known only to the sender and the receiver</li></ul>"
                          "<p>Because every key is equally likely, every ciphertext is equally likely too. A ciphertext of five characters could be the encryption of <i>any</i> five-character message, "
                          "so it gives the attacker no information. Trying every key is pointless: it produces every possible message, with nothing to show which was sent.</p>"},
    {"t": "read", "html": "<p>Every other cipher depends on <b>computational security</b>. In theory it can be broken given enough ciphertext and time, "
                          "but with a large enough key the time needed (for example, longer than the age of the universe on current hardware) makes it secure in practice. "
                          "Faster computers make computationally secure ciphers weaker over time; they make no difference to a properly used one-time pad.</p>"},
    {"t": "mistake", "html": "writing \"it must be used once\". AQA's examiners gave no mark for this, because \"it\" could mean the cipher. Always write <b>the key</b> must be used once."}],
   "checks": [
    {"type": "choice", "q": "Which of these is <b>not</b> a condition for the Vernam cipher to be perfectly secure?", "options": ["The algorithm must be kept secret", "The key must be truly random", "The key must be used only once", "The key must be at least as long as the plaintext"], "answer": 0,
     "right": "Correct. The XOR method is public knowledge; all of the secrecy is in the key.", "wrong": "Everyone knows the Vernam method. Which item is about the algorithm rather than the key?"},
    {"type": "order", "q": "Put these in order, from least secure to most secure.", "steps": ["Caesar cipher (25 keys)", "Substitution cipher with a random alphabet (about 4 × 10<sup>26</sup> keys)", "A modern computationally secure cipher (for example a 256-bit key)", "Vernam cipher with a truly random one-time key"],
     "done": "Correct. Only the last one stays secure however much computing power the attacker has."}]}],
 "labs": [
  {"kind": "cipher", "title": "Encrypt, crack and XOR",
   "intro": "<p>Use the three tools below. Encrypt with Caesar, crack a Caesar message by trying every key, then build a Vernam ciphertext bit by bit and see what goes wrong when a key is reused.</p>",
   "crack": {"cipher": "TLLA HA UVVU", "shift": 7, "plain": "MEET AT NOON"},
   "second": "NO",
   "challenges": [
    {"text": "Encrypt <b>ZEBRA</b> with a Caesar key of 3. Check the Z wraps round.", "result": "caesar", "plain": "ZEBRA", "shift": 3},
    {"text": "Crack TLLA HA UVVU by trying all 25 shifts.", "result": "crack"},
    {"text": "Encrypt the message <b>OK</b> with the Vernam cipher, using a random key.", "result": "vernam", "plain": "OK"},
    {"text": "Decrypt your Vernam ciphertext with the same key.", "result": "vdecrypt"},
    {"text": "Try to encrypt a message with a key that is too short.", "result": "short"},
    {"text": "Reuse the same key on a second message and see what the attacker gets.", "result": "reuse"}],
   "explain": [{"q": "In the lab, the attacker cracked the Caesar message by trying every key. Explain why trying every key against a Vernam ciphertext would not work, even with unlimited computing power.", "m": 3,
                "scheme": "Every possible key gives a different possible plaintext / trying all keys produces every message of that length (1). "
                          "Because the key is truly random, every plaintext is equally likely / the ciphertext gives no information about the plaintext (1). "
                          "So the attacker has no way of telling which plaintext is the real one (1). Accept: ciphertext is uniformly distributed."}]}],
 "sort": {"heading": "Sort it: Caesar, Vernam or both?", "sub": "Decide which cipher each statement is true for.",
  "a": "🔤 Caesar only", "b": "🔑 Vernam only", "c": "🤝 Both", "hint": "Think about the key: its size, how it is used, and how it is applied.",
  "cards": [["Can be cracked by trying every key in moments", "A", "Only 25 useful keys."], ["Each letter is always replaced by the same letter", "A", "So frequency analysis works."],
            ["The key is a single number from 1 to 25", "A", "The shift."], ["Combines the plaintext and key using XOR", "B", "Bit by bit."],
            ["The key must be at least as long as the plaintext", "B", "Every bit needs its own key bit."], ["Mathematically proved to have perfect security", "B", "If the key rules are followed."],
            ["The key must be used only once", "B", "Reusing it leaks M1 XOR M2."],
            ["The same key is used to encrypt and to decrypt", "C", "Both are symmetric ciphers."], ["Turns plaintext into ciphertext", "C", "That is what any cipher does."],
            ["Useless if an attacker finds out the key", "C", "Neither cipher is secure once the key is known."]]},
 "quiz": [
  ["The readable message before encryption is the…", ["Plaintext", "Ciphertext", "Cipher", "Key"], "Plain = readable."],
  ["Caesar, key 4: S becomes…", ["W", "O", "V", "X"], "S, T, U, V, W."],
  ["Caesar, key 4: Y becomes…", ["C", "B", "Z", "D"], "Y, Z, A, B, C: it wraps round."],
  ["1 XOR 1 =", ["0", "1", "2", "10"], "Same bits give 0."],
  ["0 XOR 1 =", ["1", "0", "01", "Undefined"], "Different bits give 1."],
  ["To decrypt a Vernam ciphertext you…", ["XOR it with the same key", "XOR it with the plaintext", "Shift each bit back", "AND it with the key"], "XOR twice with the same key gives the original."],
  ["A Vernam key must be…", ["Truly random, used once, at least as long as the message", "Short and easy to remember", "Changed every week", "Made from a dictionary word"], "These are the conditions for perfect security."],
  ["Computational security means a cipher…", ["Could be broken in theory, but would take too long in practice", "Can never be broken", "Uses a computer to encrypt", "Has a secret algorithm"], "Given enough time and ciphertext it can be broken."],
  ["Which attack works on any simple substitution cipher, whatever the number of keys?", ["Frequency analysis", "Brute force", "Phishing", "SQL injection"], "Each letter maps to one letter, so letter frequencies survive."],
  ["Which is the only cipher mathematically proved to be completely secure?", ["Vernam", "Caesar", "AES", "RSA"], "With a truly random one-time key."]],
 "exam": [
  {"m": 1, "q": "Encrypt the plaintext <b>FLY HOME</b> using the Caesar cipher with a key of 10. Leave the space as a space.",
   "scheme": "PVI RYWO (1). All letters must be correct, including the wrap-round of Y to I."},
  {"m": 2, "q": "Explain why the Caesar cipher is easily cracked.",
   "scheme": "Any two of: there are only 25 (useful) keys (1) so every key can be tried quickly / brute force (1); each letter is always encrypted to the same letter (1) so frequency analysis can be used / letter frequencies of the plaintext are kept (1). Max 2."},
  {"m": 2, "q": "The Vernam cipher, unlike the Caesar cipher, can be perfectly secure. State <b>two</b> conditions that must be met for the Vernam cipher to offer perfect security.",
   "scheme": "Any two (AQA 7517/2 June 2023): the key must be at least as long as the plaintext (1); the key must only be used once / not reused (1); the key must be truly random (1); the key must be kept secret / only known by the users (1). Accept: the key must be destroyed after use. Answers that say \"it\" instead of \"the key\" get no credit."},
  {"m": 3, "q": "Compare the Vernam cipher with ciphers that depend on computational security.",
   "scheme": "Vernam is mathematically proved to be (perfectly) secure / cannot be cracked however much time or computing power is used (1). "
             "Computationally secure ciphers could in theory be broken given enough time / ciphertext (1). "
             "They are secure only because breaking them would take an impractically long time / they may become insecure as computers get faster (1)."}],
 "flips": [["Encryption", "Turning data into a form that can't be understood without the key."],
           ["Plaintext / ciphertext", "The readable message / the encrypted message."],
           ["Cipher", "The algorithm used to encrypt and decrypt."],
           ["Caesar cipher", "Shift every letter by the key (1 to 25), wrapping round from Z to A."],
           ["Frequency analysis", "Matching the most common ciphertext letters to the most common letters in the language."],
           ["XOR", "Same bits give 0, different bits give 1. XOR with the key twice gives back the original."],
           ["One-time pad", "A Vernam key: truly random, at least as long as the message, used once, kept secret."],
           ["Computational security", "Breakable in theory, but it would take too long in practice."]],
 "think": {"q": "A student says: \"The Vernam cipher is perfect, so everyone should use it for all their messages.\" In two or three sentences, explain why it is rarely used in practice. Think about what has to happen to the key.",
           "keys": ["key", "long", "random", "once", "share", "secure", "distribute", "same"]}
}
