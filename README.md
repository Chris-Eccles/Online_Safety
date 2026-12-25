# abity.co.uk

The student site for Computer Science at Maidstone Grammar School. Stage 1: Key Stage 3 (Years 7–9).

Student route: each learning group has its own class link, `abity.co.uk/c/<code>`, shared in Teams. Opening it asks for the
student's name once (kept on the device) and signs the device in to that group. KS3 goes straight into the current workbook;
GCSE goes to the group page, which lists the preps and worksheets switched on for that class.
The group page has the class board at the top (GCSE and A Level), the newest lesson, then a drop-down for each term, with earlier years' work below.
Moving up a year (Settings → Move classes up a year, or one group's year): the group row keeps its id, so its link and opened work go with it.
Groups at the end of a course are marked `finished` (`abity.groups.finished`): out of admin, link still works.
A Level classes are one group each (12A), with a teacher per paper (`teacher_id`, and `teacher_p1` for Paper 1). Old per-paper links are kept in `abity.link_alias`.
GCSE and A Level classes record the September they started (`start_year`), so the year group works itself out and they finish on their own; only KS3 is moved up by hand.
The KS4/5 class page is a "This week" checklist (anything switched on in the last 8 days) with the class board above it and earlier work below.
No site or group passwords. Everything is switched on per group in admin (`/admin`).

## Files

| File | What it is |
|---|---|
| `index.html` | Front page: tells students to use their class link |
| `c.html` | Class link (`/c/<code>`): name once, then signs the device in to the group |
| `ks3/typing.html` | Touch typing trainer (KS3 homework). Progress stays on the device |
| `group.html` | A group's terms and projects, with each lesson shown open or locked |
| `ks3/level-up.html`, `ks3/pitch-it.html` | The Year 7 workbooks. Lessons 3–7 and the Workshop are encrypted in the page; the key for a lesson is sent only when it is switched on for the student's group |
| `admin.html` | Lessons tab (KS3 workbook switches; GCSE prep and worksheet switches), Homework tab (set homework, copy links, upload), Settings (teachers, group teachers and courses, class links, admin password) |
| `api.js` | Calls the database and keeps this device's sign-in (name stays on the device) |
| `site.css`, `ks3/fonts.css`, `fonts/`, `brand/` | Look, self-hosted fonts and MGS logos |
| `fx.js` | Motion effects (press, switches, rolling scores, drag to reorder, drop-downs, hand-in tick, pulse or shake on marking). Loaded by `a11y.js` and `admin.html`; off when reduced motion is on |
| `learn.js` | Recall questions, worked answers and end-of-work reflection on worksheets, preps and homework. Unmarked and kept on the device. Add an entry here for each new lesson |
| `privacy.html` | Privacy notice |

## GCSE worksheets (trial, Dec 2026)

One worksheet per lesson at `/gcse/ws/<lesson id>` (lesson ids from `sow/`), built from `_tools/gcse_ws/<lesson id>.py`
with `python3 _tools/build_gcse_ws.py [lesson id ...]`. The build checks every question (types, mark schemes, binary
conversions worked out) and stops if anything is wrong. Engine: `gcse/ws.js` and `gcse/ws.css`, ported from the Env Sci
worksheets: Check / Challenge / Apply / Create, coloured stripes by question kind, quick questions checked in the page,
four pages (one per stage) with a show-all-on-one-page choice, one AI check per written or code answer (`ai-mark`, route `/gcse/mark`), Python code questions in the CodeBox editor,
copy and paste off, answers saved in the browser only. Still to wire up: the open/closed lock from admin and hand-in.
## GCSE prep pages (Dec 2026)

One prep page per lesson at `/gcse/<lesson id>`, built from `_tools/gcse_prep/<lesson id>.py` with `python3 _tools/build_gcse_prep.py [lesson id ...]`.
Engine `gcse/prep.js` and `gcse/prep.css`: the Env Sci pre-learning missions in navy (watch, ideas, lab, sort, quiz, exam questions marked by
`ai-mark` at `/gcse/mark`, flip cards). Extras: three-box sorts, an IPO cash-machine lab, CodeBox code labs, a video slot until `VIDEO` is set,
and a Worksheet button that stays grey until the worksheet is opened for the student's group. Year 9 (three-year course, `sow/gcse3.json`):
lessons 1 and 2 have a prep, a worksheet and a board deck (`_tools/build_board_y9.py`); the week 2 homework is in `_tools/homework/`.
Year 12 Paper 2 Term 3 (`sow/alevel.json`): lessons 1 to 10 (databases, Boolean algebra, then floating point) have a prep, a worksheet and a board deck
(`_tools/build_board_a12_t3.py`); Weeks 2 to 6 homeworks are in `_tools/homework/`. Floating point values on every page are worked out by
`labcheck.fp_is` / `fp_closest` when the page is built, and the `fp` prep lab takes `m` and `e` (mantissa and exponent bits). Boolean text uses ¬ and · so the AI marker reads it correctly;
overbars (`<span class="ov">`) appear only in prep teaching text and become ¬( ) in the marker's notes.

## Teacher board (Dec 2026)

A live lesson board on three screens. Teacher laptop `/board/teach` (admin password to start; then the session's own
key), class screen `/board/screen` (opened from the laptop, read-only key), students `/board` (signed in as usual).
Scenes are shown, answered with shapes or true/false, or drawn on (drawings stored as 0-100 percentages of the diagram).
The teacher chooses what the class screen shows: the question, the answer chart, a heatmap of every drawing, or one
anonymous drawing, and can close answers, reveal the answer and clear. Students are "Student 1, 2, 3"; answers are deleted
when the board ends and always within a day. Decks are JSON files uploaded on `/board/teach` (format and a sample in
`_tools/board_decks/`, built by `_tools/build_board_deck.py`). Database: `supabase/migrations/20261203100000_teacher_board.sql`.

Board v2 (Dec 2026, `supabase/migrations/20261205090000_board_v2_typed_routes.sql`): typed-answer questions (grouped on the
laptop with names, which appear nowhere else; tap one to show it on the class screen without a name; mark an answer correct
by hand), routes (a results panel after answers close suggests skip ahead, a targeted reteach or a full reteach, and pushes
the route's check question to the board), lesson sections (Hinge Questions, Going Deeper, Modelled Exam Answer, Compare and
Contrast, Bridge Task), step-by-step reveals and side-by-side comparisons. Every new field is optional; the guide is
`_tools/board_decks/README.md`. Lessons are written to `_tools/lesson_template.md`; the first is
`_tools/build_board_a12_l11_v2.py` (Y12 P2 T2 L11).

## Back end

Supabase project "Abity CPD" (London), schema `abity` (not exposed). The browser calls `site_link` (class link), `site_state`, `site_course`, `site_admin` and the homework, board and badge
functions with the publishable key. Admin and master passwords are bcrypt-hashed in `abity.config`.
Lesson keys live in `abity.lessons`. No personal data is stored.

Adding a new KS3 project later: add the page under `ks3/`, then rows in `abity.items` and `abity.lessons`.

## Archive

The old front door (links to CS Online, CPD and Teach Tools) is on the `home-archive-2026-11` branch.
The Online Ready site is on `online-ready-archive`.
