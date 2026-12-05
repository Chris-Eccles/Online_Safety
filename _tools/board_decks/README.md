# Teacher board decks

A deck is a JSON file you upload on `/board/teach` (Add a deck). The page checks it before saving and lists anything wrong.
Every field added in December 2026 (marked **new**) is optional: a deck without them works exactly as before.

```json
{
  "title": "Binary to denary and back (Y10 T1 L8)",
  "course": "gcse2",
  "scenes": [
    {
      "title": "How many values?",
      "mode": "shapes",
      "media": { "type": "text", "value": "8 bits = 1 byte" },
      "prompt": "How many different values can 8 bits store?",
      "options": ["8", "128", "255", "256"],
      "correct": 3,
      "script": "Only on the teacher laptop."
    }
  ]
}
```

## Every slide

| Field | What it does |
|---|---|
| `title` | Shown on every screen. Required. |
| `mode` | `display` (nothing to answer), `shapes` (■ ● ▲ ✖), `tf` (true / false), `draw` (draw on the diagram) or **new** `type` (students type a short answer). |
| `media` | What goes on the board: `svg` (diagram markup), `image` (a path on this site, e.g. `/board/media/cpu.png`), `code`, `text` or **new** `compare` (below). Leave it out for a question with no diagram. |
| `prompt` | The question or instruction under the media. |
| `options` | Four labels for the shapes, in the order square, circle, triangle, cross. Leave it out to show the shape names. |
| `correct` | 0 to 3 for shapes; 0 (true) or 1 (false) for true/false. Students and the class screen only see it once you reveal it. |
| `script` | Your notes. Only ever on the teacher laptop. |
| **new** `info` | Background for you: the key facts, the reasoning behind the answer and any exam pointers. Shown under the script on the teacher laptop only. Keep the `script` for what you say; put what you need to know here. |
| `minutes` | Planned minutes for the slide. The laptop shows each section's total, the time since the board started, the plan to this slide, and a warning when you fall 5 minutes behind. |
| **new** `section` | Puts the slide in a lesson section: `hinge`, `deeper`, `modelled`, `compare`, `bridge` or `exit` (Hinge Questions, Going Deeper, Modelled Exam Answer, Compare and Contrast, Bridge Task, Exit Check). The teacher laptop then shows a running order with section headings and a tab for each section. |
| **new** `steps` | A list of text. The steps of a worked solution: the teacher laptop shows them all, and you reveal them on the board one at a time (Show next step, Hide last step, Show all). Works on any slide; meant for the Bridge Task and the Modelled Exam Answer. |

Up to 60 slides. A `draw` slide needs an `svg` or `image` diagram.

## New: multiple choice misconceptions

| Field | What it does |
|---|---|
| `misconceptions` | A list with one entry per option, in option order: the misconception that choosing it reveals. Use `null` for the right answer. Shown next to each option on the teacher laptop only, and used by routes. |

```json
"options": ["To hold programs and data in use", "To keep files when the power is off", "To start the computer up", "To make the CPU faster"],
"correct": 0,
"misconceptions": [null, "Thinks RAM is long-term storage", "Confuses RAM with ROM", "Thinks RAM speeds up the CPU itself"]
```

## New: typed-answer questions (`"mode": "type"`)

| Field | What it does |
|---|---|
| `prompt` | The question. Required. |
| `accept` | A list of accepted answers. Required. Alternative wordings go here. |
| `wrong` | Optional list of common wrong answers. Each is `{ "answers": [...], "misconception": "..." }`: the wrong wordings, and the misconception they show. |

Add `"long": true` for an explain or exam answer: students get a large box (up to 600 characters), `accept` isn't needed,
and the laptop lists every answer with its name instead of grouping them. Put the model answer in `steps`.

Matching ignores capital letters, extra spaces and a full stop (or ! or ?) at the end. So `Volatile.` and `  volatile ` both match `volatile`.
Anything else typed is "other". Students can send up to 200 characters and change their answer until you close answers.

```json
{
  "title": "Hinge 2: volatile", "mode": "type", "section": "hinge",
  "prompt": "What word describes memory that loses its contents when the power is turned off?",
  "accept": ["volatile", "volatile memory", "it is volatile"],
  "wrong": [
    { "answers": ["non-volatile", "non volatile", "nonvolatile"], "misconception": "Mixes up volatile and non-volatile" },
    { "answers": ["temporary"], "misconception": "Describes RAM's use, not the technical term" }
  ]
}
```

On the teacher laptop the answers are grouped with counts ("18 correct, 6 said 'non-volatile', 4 other"), with each student's name.
Names never appear anywhere else. Tap any answer to show it on the class screen without a name. Each different "other" answer has
**Mark correct**, which counts it (and every identical answer) as correct for this board. The class screen shows the question while
answers are open, then only what you choose: Grouped answers (counts, no names), one answer, or the right answer once revealed.

## Deck settings

| Field | What it does |
|---|---|
| `prep` | The lesson's prep page id (e.g. `a12-t2-l11`). The laptop shows how many of the group's devices reached 75% and 100% of it. |
| `catchup` | Shown on the board page of any student whose device hasn't reached 75% of that prep: what to do instead of the hinges. |

## On every board (nothing to add to the deck)

- **How sure are you:** students tap Sure, Not sure or Guessing after answering. The results panel shows the split and who was sure but wrong.
- **Discuss, then vote again:** after answers close, start round 2 of the same question. Round 1's answers are kept and the panel shows the change.
- **End-of-lesson email:** ending (or closing) a board first emails the group's teacher every question's results, the names behind each
  misconception and who was sure but wrong. Then every answer and name is deleted.
- **Template warnings:** uploading a deck lists anything that breaks the lesson template (long right answers, negative wording, missing
  exit check, no minutes and so on). You can still upload it.

## New: routes

Any `shapes`, `tf` or `type` question can carry `routes`. When you close answers, a results panel on the teacher laptop shows the
results, highlights the suggested route and lists the others underneath so you can choose a different one. **Use this route** shows the
route's script on your laptop and, if the route has a `check` question, puts it on the class screen and student devices.
**Back to the slide question** returns to the original question (its answers are kept); **Leave this route** clears the choice.

| Field | What it does |
|---|---|
| `trigger` | When the route is suggested (below). Required. |
| `label` | The route's name on the laptop. Required. |
| `script` | What to say. Only on the teacher laptop. Keep it short enough to say aloud. |
| `check` | Optional follow-up question: a `shapes`, `tf` or `type` question with the same fields as a slide (`title` defaults to "Check question"). It can't have routes of its own. Its answers are kept separately from the slide's. |

Triggers (percentages are of the students who answered):

| Trigger | Suggested when | Use it for |
|---|---|---|
| `{ "type": "correct", "min": 80 }` | at least `min`% are right | Skip ahead |
| `{ "type": "wrong", "misconception": "Confuses RAM with ROM", "min": 25 }` | at least `min`% chose options (or typed wrong answers) with that misconception | Targeted reteach |
| `{ "type": "wrong", "answer": 2, "min": 25 }` | at least `min`% chose option 2 (multiple choice), or typed that wrong answer (typed: `"answer": "non-volatile"`) | Targeted reteach |
| `{ "type": "split", "max": 40 }` | no single answer has more than `max`% | Full reteach |

If several fire, they are listed in this order: targeted misconception first (the biggest first), then split, then skip ahead.
The first one is the suggestion. With no answers, nothing is suggested.

```json
"routes": [
  { "trigger": { "type": "correct", "min": 80 }, "label": "Skip ahead to Going Deeper", "script": "Most of you have it. On to virtual memory." },
  { "trigger": { "type": "wrong", "misconception": "Thinks RAM is long-term storage", "min": 25 }, "label": "Reteach: RAM is volatile",
    "script": "It feels like storage because your files are open in it. It breaks the moment the power goes.",
    "check": { "mode": "tf", "prompt": "RAM keeps your work when the power is cut.", "correct": 1 } },
  { "trigger": { "type": "split", "max": 40 }, "label": "Full reteach: the desk and the filing cabinet", "script": "Fresh example...",
    "check": { "mode": "shapes", "prompt": "Where does an open document live while you edit it?", "options": ["RAM", "ROM", "SSD", "Cache only"], "correct": 0 } }
]
```

## New: side-by-side comparisons

```json
"media": { "type": "compare",
  "left":  { "title": "RAM", "value": "Volatile\nRead and write" },
  "right": { "title": "ROM", "value": "Non-volatile\nRead only" } }
```

Each side has a `title` and a `value`; add `"code": true` to show the value as code (for two algorithms or two pieces of code).

## Files

- `y10-t1-l08.json` is the sample deck for the binary lesson (built by `_tools/build_board_deck.py`), also added to the database by
  `supabase/migrations/20261203100100_board_sample_deck.sql`.
- `a12-t2-l11-v2.json` is the first deck in the full lesson format (hinge questions with routes, Going Deeper, Modelled Exam Answer,
  Compare and Contrast, Bridge Task), built by `_tools/build_board_a12_l11_v2.py` from the lesson template in `_tools/lesson_template.md`.
