# Lesson template: the live part of a flipped lesson

Use this to build the teacher-board deck for any lesson. Students have done the prep (notes, video, quizzes) at home.
The live lesson adds what the video can't: it diagnoses misconceptions, responds to them, and pushes thinking further.

The worked example is Year 12 Paper 2 Term 2 Lesson 11 (Caesar and Vernam): `_tools/build_board_a12_l11_v2.py`
builds `_tools/board_decks/a12-t2-l11-v2.json`. Copy that file, rename it for the new lesson, and replace the content.
Field-by-field details are in `_tools/board_decks/README.md`.

## What every board does automatically

These run on every board, whatever the deck, so a lesson doesn't need slides for them:

- **How sure are you:** after answering, students tap Sure, Not sure or Guessing. The results panel shows who was sure but wrong.
- **Discuss, then vote again:** after you close answers, one button starts round 2 of the same question (peer instruction).
  The panel shows round 1 to round 2. Use it when 30% to 80% are right, before choosing a route.
- **Lesson clock:** time since the board started, the plan to this slide (from `minutes`), and a warning when you're 5+ minutes behind.
- **Prep count and catch-up:** with `prep` set on the deck, the laptop shows how many devices reached 75% and 100%, and
  students who haven't reached 75% see the deck's `catchup` task on their device.
- **End-of-lesson email:** ending the board emails you every question's results, the names behind each misconception,
  and who was sure but wrong. Then every answer and name is deleted.

## Sources to read first

1. The lesson's prep (`_tools/gcse_prep/<lesson id>.py`) and worksheet (`_tools/gcse_ws/<lesson id>.py`).
2. The spec point (OCR J277 or AQA 7517), including its "additional information" column.
3. Past questions, mark schemes and examiners' reports on the topic (in the Abity Final project). Misconceptions named
   by examiners come first.

## Running order

Every slide has `"section"` set, so the teacher laptop shows the running order with tabs.

### Deck settings

- `"prep": "<lesson id>"` (the prep page) and `"catchup": "..."`: what a student who hasn't done the prep does while the
  class answers the hinges (which prep sections, then join back in).
- `minutes` on every slide, adding up to no more than 60. Routes come out of that time, so keep a few minutes spare.

### 1. Hinge Questions (`"section": "hinge"`, 4 to 5 questions)

- Open with one `display` slide: the topic in a sentence and "Join at abity.co.uk/board".
- Each question is `shapes`, `tf` or `type`.
- Aim for questions that about 80% of a class that did the prep would get right.
- Every wrong option matches a specific, named misconception (`misconceptions`, one per option, `null` for the right
  answer). No random distractors. Where you can, build wrong answers by running the misconception in code (a shift in the
  wrong direction, AND instead of XOR), so the distractor is exactly what that misconception produces.
- At least two `type` questions, to test recall rather than recognition (a calculation or a key term works well).
- Ask every question positively: no NOT or EXCEPT in the question.
- Make the wrong options the same length and style as the right one, and spread the right answers across the shapes. List alternative wordings in `accept` and the
  likely wrong answers, each with its misconception, in `wrong`.
- The slide `script` says what each wrong answer reveals.

### 2. Routes (on each hinge question)

- One skip-ahead route: `{ "type": "correct", "min": 80 }`.
- One targeted reteach route per likely misconception: `{ "type": "wrong", "misconception": "...", "min": 25 }`
  (20 for typed questions, where answers spread more). 3 to 5 minutes each. The script says why the wrong idea feels
  right, then exactly where it breaks. One follow-up `check` question that the misconception would get wrong.
- One full reteach route: `{ "type": "split", "max": 40 }`, using a fresh example that isn't in the prep, with a
  `check` question.

### 3. Going Deeper (`"section": "deeper"`, one segment beyond the prep)

- The "why" and "what if": an edge case, a changed condition, or a link to an earlier topic.
- One `display` slide that sets it up (use `steps` to reveal the key observation).
- 3 "explain why" questions as `"mode": "type", "long": true`, so everyone writes an answer before the cold call.
  The model answer is a single `steps` item, revealed after you've shown a strong and a weak answer without names.

### 4. Modelled Exam Answer (`"section": "modelled"`)

- One exam-style question in the spec's style, with its marks, as the `media` text on each slide.
- A think-aloud over three slides, each revealed with `steps`:
  1. What I notice in the question, and what I rule out.
  2. How I plan the answer.
  3. The finished answer, one sentence per mark, with the marks shown, e.g. `[1]`.
- Then **Your turn**: a parallel exam question as `"mode": "type", "long": true`, answered alone, with its model answer in `steps`.

### 5. Compare and Contrast (`"section": "compare"`)

- Two similar items side by side with `"media": { "type": "compare", ... }`: two algorithms, two answers, or a strong
  and a weak response (show the marks each earned in the titles).
- Make it a `shapes` vote first (for example "Which answer scores more marks"), with misconceptions on the wrong options,
  then the `prompt` asks students to explain the key difference. The model answer is a `steps` item.

### 6. Bridge Task (`"section": "bridge"`)

- One task done together, the same type as the hardest worksheet question.
- The worked solution split into `steps` so you can fade support: do the first step together, ask the class for the
  next, then let them finish before revealing.
### 7. Exit Check (`"section": "exit"`)

- Two questions answered alone, with no discussion: fresh items on the likeliest misconceptions from the hinges,
  at least one typed. No routes: the end-of-lesson email tells you who to follow up next lesson.
- End with a `display` slide that opens the worksheet, with time kept for the hardest questions in class.

## Content rules

- Match the file format exactly so it loads: run the deck through the checker (upload it on `/board/teach`, or
  `node` with `Board.checkDeck`). The build should work out every answer in code and stop if one is wrong.
- UK English. Plain and direct. No rhetorical questions in scripts.
- Scripts short enough to say aloud, not read: two to four short sentences.
- Every slide also has `info`: background for the teacher (key facts, why the answer is right, exam pointers).
- Vary where the right answer sits. Never leave it on the same shape every time: the build shuffles the options.
- Every misconception is specific to the topic. "Doesn't understand X" is not a misconception; "Thinks RAM keeps data
  when the power is off" is.
- Name the examiners' wording where it matters (e.g. "the key", never "it").

## Checklist before uploading

- [ ] 4 to 5 hinge questions, at least two typed, all worded positively
- [ ] Wrong options as long as the right one; right answers spread across the shapes
- [ ] Every wrong option has a named misconception
- [ ] Every hinge question has a skip-ahead, a targeted route per likely misconception, and a split route
- [ ] Every targeted and split route has a check question
- [ ] Going Deeper has 3 cold-call questions with model answers
- [ ] The modelled answer shows notice, rule out, plan, and the finished answer with marks, then a Your Turn
- [ ] Going Deeper questions are typed (long) so everyone answers
- [ ] Compare and Contrast starts with a vote
- [ ] An Exit Check with two questions before the worksheet
- [ ] `minutes` on every slide (60 or fewer in total); `prep` and `catchup` set
- [ ] The Bridge Task matches the hardest worksheet question and is split into steps
- [ ] No question marks in any script
- [ ] Every slide has `info`, and the right answers are spread across the shapes
- [ ] The deck passes the checker with no warnings (uploading shows any rule it breaks)
