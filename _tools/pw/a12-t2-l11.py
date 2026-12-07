# Prep notes sheet: Caesar and Vernam ciphers (AQA 7517 4.5.6.10). Year 12 Paper 2, Term 2 Lesson 11.
# Content from the approved Vernam mock-up (canvas "Prep sheet options"). Tip from AQA 7517/2 June 2023 examiner's report.
COURSE = "alevel"
LESSON = "Year 12 · Paper 2 · Term 2 · Lesson 11"
KICKER = "A Level · AQA 7517 · 4.5.6.10 Encryption"
SPEC = "4.5.6.10"
TITLE = "Caesar and Vernam ciphers"

SECTIONS = [
 ("The language of encryption", "Define encryption, cipher, plaintext, ciphertext and key."),
 ("Caesar cipher", "How a shift works, one short example, and two reasons it is easily cracked."),
 ("Vernam cipher (one-time pad)", "How XOR is used to encrypt and to decrypt. Every condition the key must meet."),
 ("Perfect vs computational security", "What makes Vernam perfectly secure, and why every other cipher could in theory be broken."),
]
SUMMARY = "Why Caesar and Vernam sit at opposite ends of the security scale"

TERMS = ["Cipher", "Plaintext", "Ciphertext", "Key", "One-time pad", "Computational security"]

def _row(label, bits=None, strong=False):
    th = f'<th{" style=\"font-weight:800\"" if strong else ""}>{label}</th>'
    cells = "".join(f'<td class="mono" style="text-align:center">{b}</td>' for b in bits) if bits else '<td class="w"></td>' * 8
    return f"<tr>{th}{cells}</tr>"

EXAMPLE_TITLE = "Worked example: Vernam with XOR"
EXAMPLE_NOTE = "1 XOR 1 = 0 · 0 XOR 0 = 0 · otherwise 1"
EXAMPLE = ('<table class="g">' + _row("Plaintext (H)", "01001000") + _row("Key", "10110101") +
           _row("Ciphertext", strong=True) + _row("Ciphertext XOR key") + "</table>"
           '<p style="margin-top:1.5mm;color:#444a55">Encrypt first, then decrypt your ciphertext with the same key. What do you notice about the last row?</p>')

QUESTIONS = [
 ("Encrypt KEY with a Caesar shift of 3.", 1, 1),
 ("State two conditions the key must meet for the Vernam cipher to be perfectly secure.", 2, 2),
 ("Explain why the Caesar cipher is easily cracked.", 2, 2),
 ("Explain what is meant by computational security.", 2, 2),
]
TIP = "Write \"the key must be used only once\", not \"it must…\". Answers that say \"it\" have lost marks."
