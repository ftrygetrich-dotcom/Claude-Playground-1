# Cover Brief — Ollie the Otter's Big Smile Day

## Status: cover produced programmatically (no Canva needed this run)

Canva's AI image-generation tool (`mcp__Canva__generate-image`) returned **"Your team admin has
disabled this tool"** on both the initial attempt and the retry — the same persistent
account-level block hit during the previous run (2026-12-22, Zara the Fox book). Rather than
ship another set of placeholder boxes, this run generated the full interior art *and* the cover
programmatically with Pillow (Python), in the same flat warm cartoon style used throughout the
book, following the precedent set by the 2026-07-30 Pip the Snail book. `cover.png` and
`cover.pdf` are finished, print-ready art — not a brief for a human to execute. The brief below is
kept for reference / in case a human wants to redo the cover in Canva once the tool is
re-enabled.

## Wraparound cover math (8.5 x 8.5 in trim, 26 pages, color interior on white paper)

- Spine width = page_count x 0.002252 in = 26 x 0.002252 = **0.0586 in**
- Bleed = 0.125 in on every outer edge
- Wraparound width = bleed + back(8.5) + spine(0.0586) + front(8.5) + bleed
  = 0.125 + 8.5 + 0.0586 + 8.5 + 0.125 = **17.309 in**
- Wraparound height = 8.5 + (0.125 x 2) = **8.75 in**
- Final canvas produced: 17.309 in x 8.75 in @ 300 dpi (`gen_book.py::gen_cover`)

## Front cover
- Title "Ollie the Otter's Big Smile Day" in large bold cream/white lettering with a soft brown
  drop-shadow, upper-right of the front panel for legibility against the sky.
- Ollie the otter (chocolate-brown fur, cream belly, yellow vest with anchor patch, sky-blue
  pebble, gap-toothed grin) front and center on a sunny riverbank, same art style as interior.

## Back cover
- Soft green background, cream rounded blurb panel with ad copy (see `gen_book.py`), small Ollie
  vignette at the bottom.

## Spine
- Solid vest-yellow-shadow color band, title repeated in white bold lettering (legible at
  0.0586 in — in practice a KDP paperback this thin typically shows no spine text; this is
  included for cover-file completeness, and a human should verify during KDP's cover preview
  whether spine text fits or should be dropped for a book this thin).

## If a human wants to regenerate this cover in Canva instead
1. Create a design at 17.309 in x 8.75 in (or Canva's closest supported custom size), 300 dpi.
2. Reuse the page-01 interior illustration (or a fresh Canva AI generation) for the front-cover
   character art, in a "soft warm watercolor children's-storybook illustration" style.
3. Add the title in a large, rounded, friendly font, cream/white with brown outline, top-right of
   the front panel.
4. Add back-cover blurb text (see Amazon description in `metadata.md` for ad copy to adapt).
5. Export as PDF with bleed included.
