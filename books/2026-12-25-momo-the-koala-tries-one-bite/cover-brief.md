# Cover Brief — Momo the Koala Tries One Bite

## Status: NOT GENERATED — Canva AI image generation disabled this run

Both `mcp__Canva__generate-image` calls for the cover (initial attempt and retry) returned
**"Your team admin has disabled this tool."** — the same persistent, account-level policy block
seen on the 2026-12-22 and 2026-12-24 runs, not a transient failure. No `cover.png` or `cover.pdf`
could be produced this run. This brief lets a human (or a future run, once the tool is re-enabled)
execute the cover in a few minutes.

## Wraparound cover math (8.5 x 8.5 in square trim, 26 pages, color interior paper)

- Trim size (per panel): 8.5 in x 8.5 in
- Spine width = page_count x 0.002252 in = 26 x 0.002252 in = **0.0586 in**
- Bleed = 0.125 in on all outer edges (top, bottom, outside edges of front/back; none added to the
  spine itself)
- Full wraparound width = back cover + spine + front cover + bleed
  = 8.5 + 0.0586 + 8.5 + (0.125 x 2) = **17.3086 in**
- Full wraparound height = 8.5 + (0.125 x 2) = **8.75 in**
- **Final canvas size: 17.3086 in x 8.75 in** (create at 300 DPI: 5192.6 x 2625 px, round to
  5193 x 2625 px)
- Spine text: at 0.0586 in the spine is far too thin for legible text (KDP recommends skipping
  spine text under ~0.25 in / ~100 pages) — leave the spine as a plain color/pattern continuation
  of the front cover art, no text.
- Keep all critical text and the main character at least 0.25 in from the trim line and at least
  0.125 in from the spine fold lines on both sides.

## What to generate / assemble

1. **Front cover (right-hand panel, 8.5 x 8.5 in + bleed):**
   - Prompt: "Momo the koala cub — a small, round, fluffy koala with soft grey-blue fur, a big
     shiny black nose, large gentle brown eyes, fuzzy round ears, wearing small red overalls with
     one shoulder strap — sitting on a checkered picnic blanket in a sunny forest clearing,
     holding up a slice of mango with a delighted, curious smile, surrounded by colorful mango,
     blueberries, and carrots. Soft warm watercolor children's-storybook illustration, gentle
     rounded shapes, pastel forest palette, cozy and friendly mood, no text or lettering in the
     image."
   - Overlay large, friendly, rounded title lettering: **"Momo the Koala Tries One Bite"** in the
     upper third, high-contrast color against the art (e.g. warm white with a soft dark-green
     outline), plus a smaller subtitle/byline area if desired.
2. **Spine:** plain continuation of the front cover's pastel background color (no text — too thin
   at this page count).
3. **Back cover (left-hand panel):**
   - Soft matching pastel background (same forest palette).
   - Short back-cover blurb (2-3 sentences) teasing the story, e.g.: "Momo the koala only ever
     eats eucalyptus leaves — until a forest picnic full of mangoes, berries, and carrots invites
     him to be brave. Will Momo try just one tiny bite?"
   - Small barcode placeholder box in the bottom-right corner (KDP generates the actual ISBN
     barcode automatically at upload — leave a plain white box roughly 2 in x 1.2 in clear of
     other art/text there).
4. Export the assembled wraparound as both `cover.pdf` (print-ready, 300 DPI, no color profile
   issues) and `cover.png` (flat preview) once art is available.

## Once Canva (or another image tool) is available
Re-run image generation using the front-cover prompt above (and the same fixed character/style
description used throughout `story.md`), assemble the three panels (back / spine / front) at the
dimensions above, and export `cover.pdf` + `cover.png` into this folder.
