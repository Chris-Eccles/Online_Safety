# Teacher board decks

A deck is a JSON file you upload on `/board/teach` (Add a deck). The page checks it before saving.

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

- `mode`: `display` (nothing to answer), `shapes` (■ ● ▲ ✖), `tf` (true / false) or `draw` (draw on the diagram).
- `media.type`: `svg` (diagram markup, shown as an image), `image` (a path on this site, e.g. `/board/media/cpu.png`), `code` or `text`.
- `options`: four labels for the shapes, in the order square, circle, triangle, cross. Leave it out to show the shape names.
- `correct`: 0 to 3 for shapes; 0 (true) or 1 (false) for true/false. Students and the class screen only see it once you reveal it.
- `script`: your notes. They only ever appear on the teacher laptop.
- Up to 60 scenes. A `draw` scene needs an `svg` or `image` diagram.

`y10-t1-l08.json` is the sample deck for the binary lesson (built by `_tools/build_board_deck.py`). It is also added to
the database by `supabase/migrations/20261203100100_board_sample_deck.sql`, so it is ready to use.
