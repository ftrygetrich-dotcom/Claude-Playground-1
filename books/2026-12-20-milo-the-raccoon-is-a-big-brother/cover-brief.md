# Cover Brief — Milo the Raccoon Is a Big Brother

## Trim & wraparound math (KDP paperback, full color, 8.5 x 8.5 in square)

- Trim size: 8.5in x 8.5in per panel (front/back)
- Interior page count: 26
- Spine width formula (color paper): `page_count x 0.002252in` = `26 x 0.002252 = 0.058552in`
- Bleed: `0.125in` on every outer edge (top, bottom, outer edge of front, outer edge of back). No bleed is added at the spine fold lines.

**Full wraparound width** = back bleed + back trim + spine + front trim + front bleed
= `0.125 + 8.5 + 0.058552 + 8.5 + 0.125`
= **17.308552 in** (rounded up to 17.309in / 5194 px at 300 DPI in the exported files)

**Full wraparound height** = trim height + top bleed + bottom bleed
= `8.5 + 0.125 + 0.125`
= **8.75 in** (2625 px at 300 DPI)

Panel breakdown used when building `cover.png` / `cover.pdf`:
- Back cover panel (incl. bleed): 8.625in wide (2588 px)
- Spine: 0.058552in wide (18 px)
- Front cover panel (incl. bleed): 8.625in wide (2588 px)
- Height (all panels): 8.75in (2625 px)

## Spine text

At 26 pages, the spine is only ~0.06in wide — far too narrow for any legible text (KDP's own guidance is to omit spine text below roughly 100 pages on light paper, and this book is well under that). The spine is left as a plain solid color (matching the interior's warm wood tone) with no text or graphics, which is the correct, safe choice at this page count.

## Layout produced

- **Front cover**: full-bleed warm outdoor daytime scene (same flat watercolor-style illustration system as the interior), Milo and baby Nora prominent, title in a cream rounded plaque ("Milo the Raccoon Is a Big Brother") with subtitle "a gentle story about growing hearts."
- **Spine**: solid warm wood-tone color, no text (see above).
- **Back cover**: cream background, repeated title line, a short back-cover blurb, and a small decorative star motif. A clearly marked, empty 2.1in x 1.3in box is reserved in the bottom-right corner for KDP's auto-generated ISBN barcode — **this area must stay clear of text/art** when the human publisher uploads the final cover; KDP's cover calculator will place the barcode there automatically.

## Files produced

- `cover.png` — 5194 x 2625 px (300 DPI), full wraparound flat file
- `cover.pdf` — same artwork embedded as a single-page PDF at 300 DPI

## Note on illustration tooling

Canva's AI image-generation tool was disabled by the team/workspace admin for this session (confirmed via direct tool call: "Your team admin has disabled this tool"). The cover (and all interior illustrations) were produced instead with a custom Python/Pillow vector-illustration pipeline in a consistent flat-cartoon storybook style, matching the character design fixed in `story.md`. See `metadata.md` for full detail.
