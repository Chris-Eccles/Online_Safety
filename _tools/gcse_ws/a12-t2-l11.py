# A Level worksheet: Symmetric encryption, Caesar and Vernam (AQA 7517 4.5.6.10). Year 12 Paper 2, Term 2 Lesson 11.
# Build with: python3 _tools/build_gcse_ws.py a12-t2-l11
# Misconceptions targeted (AQA 7517/2 June 2023 Q3, mark scheme and examiner's report): Caesar slips on the letter that
# wraps round; "brute force" or "few keys" given as the weakness shared with a substitution cipher that has many keys
# (rejected: the shared weakness is one-to-one letter mapping / frequency analysis); Vernam conditions written with
# "it" instead of "the key" (no credit); "random" used vaguely ("the method is more random") earns nothing.
# Interleaving (SoW: recall binary XOR; compare symmetric methods): ASCII codes (T2 L1), XOR gate (T1 L6), parity (T2 L2).
COURSE = "alevel"
TITLE = "Encryption: Caesar and Vernam"
SPEC = "AQA 7517 4.5.6.10 Encryption"
LESSON = "Year 12 · Paper 2 · Term 2 · Lesson 11"
MINUTES = 50

CONTEXT = (
    "AQA A Level Computer Science 7517, section 4.5.6.10 Encryption. Encryption turns data into a form that cannot be "
    "understood without the key. Plaintext is the original message, ciphertext the encrypted message, a cipher the "
    "algorithm. Caesar cipher: each letter shifted by the key (1 to 25) places, wrapping from Z to A; decrypt by shifting "
    "back. It is easily cracked because there are only 25 useful keys (brute force) and because each letter is always "
    "encrypted to the same letter, so the ciphertext keeps the letter frequencies and structure of the plaintext "
    "(frequency analysis). A general substitution cipher (random alphabet) has 26! (about 4 x 10^26) keys so brute force "
    "is impractical, but it is still broken by frequency analysis. Vernam cipher (one-time pad): each bit of the "
    "plaintext (e.g. 8-bit ASCII codes) is XORed with the matching bit of the key; XOR gives 1 when the bits differ and 0 "
    "when they are the same. Decryption XORs the ciphertext with the same key. Both ciphers are symmetric. Vernam has "
    "perfect security if the key is truly random (uniformly chosen), at least as long as the plaintext, used only once "
    "(then destroyed) and kept secret; the ciphertext is then uniformly distributed and gives no information about the "
    "plaintext, so trying every key just gives every possible message. It is the only cipher mathematically proved to be "
    "completely secure. All other ciphers rely on computational security: they could be broken given enough ciphertext "
    "and time, but doing so would take impractically long. Reusing a Vernam key lets an attacker XOR two ciphertexts to "
    "get the XOR of the two plaintexts, removing the key. Practical drawbacks of Vernam: the key is as long as all the "
    "data sent, must be generated truly randomly and must be shared securely in advance. Mark scheme convention: answers "
    "about Vernam conditions must refer to the key, not 'it'. Earlier lessons: ASCII (A = 65, 7-bit, usually stored in "
    "8 bits), the XOR logic gate and its truth table, parity bits."
)

WS = {
 "intro": "Work through Check, Challenge and Apply, then the Create task. Write ciphertext in capitals and binary in full 8-bit bytes. "
          "In written answers about the Vernam cipher, always name <b>the key</b>.",
 "sections": [
  {"stage": "check", "title": "What do you remember?", "qs": [
   {"type": "tfn", "q": "True, false or not sure?",
    "statements": [
     ["The Caesar cipher has 26 useful keys.", False, "A shift of 26 (or 0) leaves the text unchanged, so there are 25 useful keys."],
     ["In the Vernam cipher, the same key is used to encrypt and to decrypt.", True, "XOR with the same key twice gives back the original, so it is symmetric."],
     ["1 XOR 0 = 1", True, "Different bits give 1."],
     ["The Vernam cipher is secure because its algorithm is kept secret.", False, "The XOR method is public. All the secrecy is in the key."],
     ["A substitution cipher with a random alphabet can be cracked by frequency analysis.", True, "Each letter still always maps to the same letter, so letter frequencies survive."],
     ["A computationally secure cipher can never be broken, however much time is available.", False, "It could be broken in theory; it would just take an impractically long time."]]},
   {"type": "match", "q": "Match each term to its meaning.",
    "pairs": [["Plaintext", "The readable message before encryption"], ["Ciphertext", "The encrypted message"], ["Cipher", "The algorithm used to encrypt and decrypt"], ["Key", "The value the algorithm uses to encrypt and decrypt"]]},
   {"type": "mcq", "q": "With a Caesar key of 4, which letter does Y become?",
    "options": ["C", "B", "U", "Z"], "answer": 0,
    "why": "Y → Z → A → B → C. AQA's examiners found the letter that wraps round was the most common slip."},
   {"type": "cloze", "q": "Complete the description of the Vernam cipher.",
    "text": "Each bit of the plaintext is combined with the matching bit of the key using {{XOR}}. The key must be truly {{random}}, at least as {{long}} as the plaintext, "
            "and used only {{once}}. To decrypt, the ciphertext is combined with the {{same}} key.",
    "bank": ["AND", "short", "twice", "public"],
    "why": "These conditions give perfect security; breaking any one of them lets an attacker learn something."}]},

  {"stage": "challenge", "title": "Encrypt, decrypt and explain", "qs": [
   {"type": "quick", "tag": "binary", "tagText": "🔤 Caesar", "marks": 1,
    "q": "Encrypt the plaintext AZURE using the Caesar cipher with a key of 5.", "accept": ["FEZWJ"],
    "why": "A→F, Z→E (wraps round), U→Z, R→W, E→J."},
   {"type": "quick", "tag": "binary", "tagText": "🔤 Caesar", "marks": 1,
    "q": "The ciphertext LIPPS was made with a Caesar key of 4. Decrypt it.", "accept": ["HELLO"],
    "why": "Shift each letter 4 places back: L→H, I→E, P→L, P→L, S→O."},
   {"type": "quick", "tag": "binary", "tagText": "⊕ XOR", "marks": 1,
    "q": "The letter C is 01000011 in ASCII. Encrypt it with the Vernam key byte 01101100. Give the 8-bit ciphertext.", "accept": ["00101111"],
    "why": "01000011 XOR 01101100 = 00101111. Only the columns where the bits differ give 1."},
   {"type": "quick", "tag": "binary", "tagText": "⊕ XOR", "marks": 1,
    "q": "A Vernam ciphertext byte is 00011011 and the key byte is 01010010. Decrypt it and give the plaintext character (A = 01000001).", "accept": ["I", "01001001"],
    "why": "00011011 XOR 01010010 = 01001001 = 73, which is I."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "Explain why the Caesar cipher is easily cracked.",
    "scheme": "Any two: there are only 25 (useful) keys (1), so every key can be tried quickly / brute force (1); each letter is always encrypted to the same letter (1), "
              "so frequency analysis can be used / the ciphertext keeps the letter frequencies or structure of the plaintext (1). Max 2."},
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "State <b>two</b> conditions that must be met for the Vernam cipher to offer perfect security.",
    "scheme": "Any two (AQA 7517/2 June 2023, 3.4): the key must be at least as long as the plaintext (1); the key must only be used once / not reused (1); "
              "the key must be truly random (1); the key must be kept secret / known only to the users (1). Accept the key must be destroyed after use. "
              "No credit for an answer that says \"it\" instead of \"the key\", or for \"one-time pad\" on its own."},
   {"type": "order", "q": "Put the steps for Vernam encryption of a text message in order.", "first": "the first step",
    "items": ["Convert each character of the plaintext into its binary character code (for example 8-bit ASCII)",
              "Generate a truly random key at least as long as the plaintext",
              "XOR each bit of the plaintext with the matching bit of the key",
              "Send the ciphertext; the receiver XORs it with their copy of the key",
              "Destroy the key so it is never used again"],
    "why": "The key has to be shared securely before any message is sent, and destroyed afterwards."}]},

  {"stage": "apply", "title": "Use it in new situations", "qs": [
   {"type": "written", "tag": "exam", "marks": 2,
    "q": "A cipher replaces each letter using a randomly arranged alphabet: A→C, B→D, C→J, D→R and so on. "
         "(a) State one weakness this cipher shares with the Caesar cipher. (b) State one reason why it is harder to crack than the Caesar cipher.",
    "scheme": "(a) Each letter is always encrypted to the same letter / the ciphertext keeps the letter frequencies of the plaintext, so frequency analysis works / "
              "structure such as word lengths and common short words is kept (1). Reject: few keys or brute force, because this cipher has a very large number of keys. "
              "(b) There are many more possible keys (about 4 × 10^26) / knowing how one letter was encrypted tells you nothing about the others / there is no pattern to the replacements (1). "
              "\"It is more random\" on its own gets no credit (AQA 7517/2 June 2023, 3.2 and 3.3)."},
   {"type": "examiner", "marks": 3, "q": "Be the examiner. A student answered this question:",
    "original": "State two conditions that must be met for the Vernam cipher to offer perfect security.", "origMarks": 2,
    "candidate": "Condition 1: It must only be used once.\nCondition 2: The key must be random.",
    "shown": "Any two: the key must be at least as long as the plaintext; the key must be used only once; the key must be truly random; the key must be kept secret.",
    "exMark": 1,
    "scheme": "1 mark is given automatically for choosing 1/2. Marks for the explanation: credits condition 2, the key must be random (1). "
              "Withholds condition 1 because it says \"it\", which could mean the cipher rather than the key (1).",
    "comment": "Condition 2 earns the mark. Condition 1 gets nothing: AQA's examiners refused \"it must only be used once\" because the question is about the cipher, "
               "so \"it\" does not clearly mean the key. \"The key must only be used once\" would have scored."},
   {"type": "spot", "marks": 3, "q": "Beat the teacher. This explanation has three mistakes. Find each one and write the correct version.",
    "text": "The Vernam cipher uses AND to combine each bit of the plaintext with the key. It is secure because nobody knows how the algorithm works. "
            "The key can be shorter than the message, because it is repeated until it covers every character.",
    "scheme": "It uses XOR, not AND (1). It is secure because of the key (truly random, used once, kept secret), not because the algorithm is secret; the method is public (1). "
              "The key must be at least as long as the message; repeating the key means parts of it are reused, which breaks perfect security (1)."},
   {"type": "written", "tag": "link", "tagText": "↺ Links back · XOR gate (Term 1)", "marks": 3,
    "q": "Two messages are sent with the same Vernam key K, giving ciphertexts C1 = M1 XOR K and C2 = M2 XOR K. An attacker intercepts both. "
         "Explain what the attacker gets by calculating C1 XOR C2, and why this matters.",
    "scheme": "C1 XOR C2 = M1 XOR K XOR M2 XOR K (1). K XOR K = 0, so the key cancels out and the result is M1 XOR M2 (1). "
              "The attacker now has information about the plaintexts without knowing the key / can use one known or guessed message to recover the other / "
              "so the key must be used only once (1)."},
   {"type": "code", "tag": "code", "tagText": "💻 Code it · Caesar cipher", "marks": 4,
    "q": "Complete this C# program so it encrypts a message with the Caesar cipher. The first input is the message in capitals, the second is the key. "
         "Spaces stay as spaces. Cast between char and int, and use % 26 for the wrap-round.",
    "starter": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.Write(\"Message: \");\n        string message = Console.ReadLine();\n"
               "        Console.Write(\"Key: \");\n        int key = Convert.ToInt32(Console.ReadLine());\n        string ciphertext = \"\";\n\n"
               "        foreach (char ch in message)\n        {\n            if (ch == ' ')\n            {\n                ciphertext += \" \";\n            }\n"
               "            else\n            {\n                // 1. turn ch into a number from 0 to 25 (A = 0), e.g. (int)ch - 65\n"
               "                // 2. add the key and use % 26 so Z wraps round to A\n"
               "                // 3. turn the number back into a letter with (char)(... + 65) and add it to ciphertext\n"
               "            }\n        }\n        Console.WriteLine(ciphertext);\n    }\n}\n",
    "tests": [["ZEBRA\n3", "CHEUD"], ["SECURITY\n4", "WIGYVMXC"], ["FLY HOME\n10", "PVI RYWO"], ["ABC\n25", "ZAB"]],
    "scheme": "Converts each letter to 0 to 25, e.g. (int)ch - 65 or ch - 'A' (1). Adds the key and uses % 26 so letters wrap round (1). "
              "Converts back with (char)(... + 65) and builds up the ciphertext string (1). Keeps spaces and gives the right output for all the checks (1)."},
   {"type": "written", "tag": "exam", "marks": 3,
    "q": "Compare the Vernam cipher with ciphers that depend on computational security.",
    "scheme": "Vernam is mathematically proved to be (perfectly) secure / cannot be cracked however much time or computing power is available (1). "
              "Computationally secure ciphers could in theory be broken given enough ciphertext and time (1). "
              "They are secure only because breaking them would take an impractically long time / faster computers may make them insecure in future (1)."},
   {"type": "odd", "marks": 2, "q": "Which is the odd one out? Explain your choice.",
    "items": ["Caesar cipher", "Substitution cipher with a random alphabet", "Vernam cipher with a one-time key", "Caesar cipher applied twice with keys 3 and 5"], "answer": 2,
    "why": "The other three all map each letter to one fixed letter, so frequency analysis breaks them. Applying Caesar twice is just a Caesar shift of 8.",
    "scheme": "Chooses the Vernam cipher (1, with a reason). Reason: the other three are simple substitutions where each letter always becomes the same letter / can be broken by frequency analysis, "
              "whereas Vernam with a one-time key has perfect security / the same letter can encrypt to different values. Credit noticing that two Caesar shifts make one shift of 8."}]},

  {"stage": "create", "title": "Make it your own", "qs": [
   {"type": "create", "marks": 4, "rows": 9,
    "q": "A company wants to use the Vernam cipher for every email its staff send. Write a short memo to the head of IT explaining whether this is a good idea.",
    "criteria": ["Explains why the Vernam cipher gives perfect security", "States the conditions the key must meet, naming the key each time",
                 "Explains at least one practical problem with the key (length, generating it, sharing it securely)", "Reaches a justified conclusion, mentioning computationally secure ciphers"],
    "placeholder": "To: Head of IT ...",
    "scheme": "Perfect security explained: a truly random key makes every plaintext equally likely / the ciphertext reveals nothing (1). "
              "Conditions on the key: truly random, at least as long as the message, used once, kept secret (1). "
              "Practical problem: the total key material is as large as all the email sent / truly random keys are hard to generate / the keys must be shared securely in advance, which is the same problem as sending the message securely (1). "
              "Justified conclusion, e.g. impractical for everyday email, so a computationally secure cipher is used instead, which is secure in practice (1)."}]},
 ],
}

# Differentiation: lesson objectives, the core questions that show each one (every other question is stretch),
# and "This is too hard" help ladders (nudge, hint, start). Each help step takes 1 point off that question.
OBJECTIVES = ['Students can encrypt and decrypt with the Caesar cipher and explain why it is easily cracked',
 'Students can encrypt and decrypt a byte with the Vernam cipher using XOR',
 'Students can state the conditions for perfect security and compare the Vernam cipher with computationally secure ciphers']
CORE = {1: [1, 3, 5, 6, 9], 2: [2, 4, 7, 8, 11], 3: [10, 12, 17]}
HELP = {
 7: ['Line the two bytes up, one above the other, and compare each column.', 'Vernam uses XOR: a column gives 1 when the two bits are different and 0 when they are the same.', '<pre>    01000011\nXOR 01101100\n    0010____</pre>Finish the last four columns.'],
 16: ['Look back at the Caesar section of your prep: each letter becomes a number, the key is added, and the number becomes a letter again.', 'A is 65 in ASCII, so (int)ch - 65 gives 0 to 25. After adding the key, % 26 keeps the answer between 0 and 25.', '<pre>int n = ((int)ch - 65 + key) % 26;\nciphertext += (char)(___ + 65);</pre>'],
 5: ["Shift each letter 5 places forward in the alphabet.", "When you pass Z, carry on from A. Z + 5 = E.", "<pre>A → F\nZ → ___\nU → ___\nR → ___\nE → ___</pre>"],
 6: ["Decrypting means shifting back the other way, by the key.", "Count 4 places back for each letter: L → H.", "<pre>L → H\nI → ___\nP → ___\nP → ___\nS → ___</pre>"],
 8: ["XOR the ciphertext with the key again: that gives the plaintext back.", "XOR gives 1 when the two bits are different and 0 when they are the same.", "<pre>  00011011\n⊕ 01010010\n= ________\nThen compare with A = 01000001: count up from A.</pre>"],
 9: ["Think about how many different keys a Caesar cipher can have.", "There are only 25 useful keys, so every one can be tried. Letter frequencies are also kept: the most common letter is probably E.", "It can be cracked by brute force because ... It can also be cracked by frequency analysis because ..."],
 10: ["Every condition is about the key. Name the key each time.", "Think about how the key is made, how long it is, how often it is used and who knows it.", "The key must be ... The key must also be ..."],
 11: ["Start with the message as text and finish after it has been sent.", "The computer can only XOR bits, so the text is turned into binary before anything else. The key is thrown away last."],
 12: ["(a) Think about what happens to the same plaintext letter every time it appears.", "(a) Each letter always maps to the same letter, so frequency analysis still works. (b) There are 26! possible alphabets instead of 25 keys.", "(a) Like the Caesar cipher, ... (b) It is harder to crack because ..."],
 13: ["Check each condition against the mark scheme. A mark needs the key to be named.", "\"It must only be used once\" doesn't say what \"it\" is. \"The key must be random\" matches a mark point.", "Condition 1 gets ___ because ... Condition 2 gets ___ because ... Total: ___ / 2"],
 14: ["Check the logic operation, the reason it is secure, and the key length.", "Vernam uses XOR, not AND. Its security comes from the key, not from keeping the method secret. The key must be at least as long as the message.", "Mistake 1: ... should be ... Mistake 2: ... Mistake 3: ..."],
 15: ["Write C1 XOR C2 out in full and look for two K terms.", "K XOR K = 0, and anything XOR 0 is itself. So the keys cancel.", "C1 XOR C2 = M1 XOR K XOR M2 XOR K = ___. This matters because ..."],
 17: ["Vernam can't be cracked even with unlimited time. Most modern ciphers rely on cracking taking too long.", "Computationally secure means it could in theory be cracked by trying every key, but it would take an impractical amount of time.", "The Vernam cipher is ... because ... Ciphers that rely on computational security are ... because ... However, ..."],
 18: ["Ask which of these could be cracked by trying every key.", "All the others keep letter patterns, so frequency analysis or brute force works on them.", "The odd one out is ___ because ..."],
 19: ["Plan three parts: why it's secure, the conditions on the key, the problems in practice.", "A key as long as every email has to be made truly randomly and shared securely before each email is sent, then destroyed.", "<pre>To: Head of IT\nThe Vernam cipher gives perfect security because ...\nFor this, the key must ...\nThe problem is ...\nI recommend ... because ...</pre>"],
}
