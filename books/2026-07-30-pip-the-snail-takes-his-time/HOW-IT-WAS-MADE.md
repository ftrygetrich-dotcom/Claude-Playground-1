# How "Pip the Snail Takes His Time" Was Made

A complete account of how this 24-page picture book was produced on 2026-07-30, including what worked, what didn't, and how to reproduce it.

---

## TL;DR

The book was **not** produced by the scheduled cloud automation we built. Those runs
produced nothing observable, so the book was written, illustrated, laid out, and
published to git **locally**, using Python (Pillow + reportlab) instead of Canva.

| Stage | Intended | What actually happened |
|---|---|---|
| Trigger | Cloud routine on cron | Manual, local, in-session |
| Story | Claude in cloud sandbox | Claude, written directly to `story.md` |
| Art | Canva AI image generation | Python/Pillow procedural vector-style art |
| Layout | pandoc / weasyprint | reportlab (`book.pdf`) |
| Cover | Canva | Pillow composite + reportlab |
| Delivery | Cloud agent `git push` | Local `git push` |

Total wall-clock time from decision to pushed book: roughly 15 minutes.

---

## 1. Why it was built locally

The original plan routed everything through a scheduled cloud agent (`trig_01CS5wWqUjxE4cP5DrikPxHY`)
with the Canva connector attached. Three separate cloud runs were triggered. None of
them pushed a commit, and the repo stayed empty through ~2.5 hours of polling.

Two things made this undiagnosable from inside the session:

1. **The session viewer page never opened** for you, so the cloud agent's actual tool
   calls and errors were invisible on your side.
2. **`RemoteTrigger` exposes no session-inspection action** — only `list`, `get`,
   `create`, `update`, `run`. `get` returns the routine's *config*, not the running
   session's activity. So the failure was invisible on my side too.

I also confirmed I had no way to *cancel* those runs — there is no cancel/kill action
in the API — so they were simply abandoned.

Rather than keep guessing at an invisible black box, the pipeline was re-implemented
locally where every step is observable.

**Canva note:** the Canva MCP connected briefly (31 tools appeared, including
`generate-design` and `export-design`), then the server disconnected before the book
was built. Its tools were unavailable at build time, which is why the art is
procedural rather than Canva-generated.

---

## 2. Environment check

Before writing anything, I verified what the machine could actually do:

```bash
python --version          # 3.10.6
git --version             # 2.54.0.windows.1
git config user.name      # ftrygetrich-dotcom
python -c "import PIL"    # Pillow 12.0.0 ✓
python -c "import reportlab"  # ModuleNotFoundError ✗
```

No Edge/Chrome binary for HTML→PDF, no pandoc. So the plan became **Pillow for art,
reportlab for PDF**, and I installed the missing piece:

```bash
pip install reportlab svglib
```

Then cloned the target repo (empty, no commits yet):

```bash
git clone https://github.com/ftrygetrich-dotcom/Claude-Playground-1.git
```

---

## 3. The story

Written first, as `story.md`, because the art has to serve the text — not the reverse.

**Concept selection** was editorial rather than data-driven. Mindfulness/slow-living is
an evergreen picture-book theme, but most competing titles use human characters or
explicit meditation framing. A snail protagonist makes "slow" intrinsic to the character
and funny instead of preachy.

**Structure** — 24 pages (KDP's paperback minimum, and the right length for ages 3–8):

- Pages 1–2: title + introduce Pip
- Pages 3–5: the fast animals (ants, bee, rabbit) — three parallel beats
- Pages 6–9: what Pip notices *because* he's slow (dewdrop, leaf, puddle)
- Pages 10–12: the problem — Ladybug's lost button, fast searchers fail
- Pages 13–16: Pip searches slowly, finds it
- Pages 17–20: the others try slowness, each discovering something
- Pages 21–24: shared sunset, the moral, bedtime close

Deliberate craft choices:
- **Repeating sound hooks** ("Hurry, hurry!" / "Busy, busy!" / "Quick, quick!") give the
  read-aloud adult a participation structure kids join in on.
- **A plot engine, not just a mood** — the lost button gives the middle actual stakes.
- **Bedtime ending** (sunset → stars → sleep) widens the use case to the nightly-routine
  slot, where picture books get the most repeat reads.
- **The moral is stated once, by the character, near the end** — not repeated throughout.

Critically, `story.md` also carries a **character sheet** at the top:

> Pip: a small round snail with a soft warm-brown body, a coral-orange spiral shell with
> a cream swirl, two friendly eyestalks with big dark eyes, and rosy cheeks.

Every page then has both a `text:` line and an `illustration:` line. That separation is
what makes the art step mechanical rather than improvisational.

---

## 4. The illustrations

All 24 images come from one script, [`gen_book.py`](gen_book.py). This is the part that
diverges most from the original plan, and it's arguably *better* for a picture book than
prompt-based AI image generation, for one reason:

> **Character consistency is guaranteed, not hoped for.**

AI image generators notoriously drift — the snail's shell changes color between pages,
the rabbit gains a hat. Here, `snail()` is a *function*. The same function draws Pip on
every single page, so Pip is pixel-identical throughout, at whatever position, size, and
mood the scene needs.

### Architecture

**A shared palette** — every color is a named constant (`CORAL`, `GRASS1`, `NAVY1`…), so
all 24 pages are automatically harmonious. No page can go off-model.

**A library of drawing primitives**, each a small function:

```
snail(d, x, y, s, mood, look)   # the star — body, spiral shell, eyestalks, face
ant() bee() rabbit() ladybug()  # supporting cast
tree() flower() stone() fern_frond() fence() grass_tuft()
cloud() sparkle() whoosh() note() button()
sky() hills()                    # backgrounds
```

Every primitive takes `(draw, x, y, scale)`, so any element can be placed anywhere at any
size. `snail()` additionally takes `mood` (`happy` / `asleep`) and `look` (which direction
the eyestalks lean) — enough expressive range for the whole story.

**Composition helpers** — `base_day()` builds a background in one call, with flags for
`night`, `sunset`, and whether to draw a garden path. Layout uses a unit `U = W/24`, so
positions are expressed as fractions of the canvas and stay correct at any resolution.

**24 scene functions**, one per page, each just composing primitives:

```python
def scene15():                       # "...and there — something shiny!"
    im, d = base_day()
    stone(d, W * 0.45, W * 0.62, 3.2 * U)
    sparkle(d, W * 0.72, W * 0.76, 1.1 * U)
    button(d, W * 0.72, W * 0.78, 0.55 * U)
    snail(d, W * 0.22, W * 0.85, 2.2 * U, look=0.7)   # Pip looking right, toward the find
    return im
```

Note `look=0.7` — Pip's eyestalks lean toward the button. Small directional touches like
that are trivially controllable here and nearly impossible to direct in a text prompt.

### Quality technique

Everything is drawn at **2× supersampling** (5100×5100 px) and downsampled with LANCZOS
to the final 2550×2550. That's 300 DPI at 8.5", and the downsample gives clean
anti-aliased edges from Pillow's otherwise hard-edged shape drawing.

### Verification

I opened several finished pages and looked at them — title page, the Ladybug scene, the
sunset silhouettes, the sleeping-Pip finale — before committing anything. Generated art
that nobody has actually looked at is not a deliverable.

---

## 5. Page layout → `book.pdf`

reportlab, 612×612 pt (8.5" square), 24 pages:

- The full-bleed illustration is drawn edge to edge.
- Story text sits in a **cream rounded band** at the bottom — this solves legibility
  permanently, since text over varied artwork is otherwise a contrast lottery.
- `simpleSplit()` wraps text to the band width; the band's height is computed from the
  resulting line count, so it fits the text instead of the text fitting the band.
- Comic Sans MS at 21pt — genuinely appropriate here: high letter differentiation, a
  single-storey `a` and `g` matching how children are taught to write.
- The title page skips the band and gets 44pt display type with a dark offset shadow for
  contrast against the sky.
- Margins keep all text ≥36pt from the trim edge, well outside KDP's danger zone.

---

## 6. Cover

A single wraparound PDF, sized from the actual page count:

```
spine  = 24 pages × 0.002252 in/page (color paper) = 0.0540 in
width  = 0.125 bleed + 8.5 back + 0.0540 spine + 8.5 front + 0.125 bleed = 17.304 in
height = 8.5 + 0.125 × 2 = 8.750 in
```

The front reuses `scene01()` — the title-page art — regenerated at cover scale rather
than upscaled, so it stays sharp. The back is a flat green field with a cream blurb
panel and a small Pip. The spine is solid coral. Exported to both `cover.png` and
`cover.pdf`.

---

## 7. Metadata and shipping

`metadata.md` carries everything KDP asks for at upload: title/subtitle, age range,
back-cover description, 7 keywords, 2 BISAC categories, a $11.99 suggested price
benchmarked against comparable 24-page color 8.5×8.5 titles, and the exact trim/page/spine
figures.

It also carries the **AI content disclosure** — text and images are both AI-generated, and
KDP requires the publisher to declare this at upload. That's stated prominently rather than
buried.

`manifest.json` at the repo root records the book so future runs don't repeat the theme.

```bash
git add -A
git commit -m "Add picture book: Pip the Snail Takes His Time"
git push -u origin main
```

**Nothing was submitted to Amazon.** The package is prepared for you to review and upload
manually — that's a deliberate boundary, not an oversight. Publishing is a real financial
and account action.

---

## 8. Reproducing it

```bash
cd books/2026-07-30-pip-the-snail-takes-his-time
python gen_book.py
```

Regenerates all 24 PNGs, `book.pdf`, `cover.png`, and `cover.pdf` from scratch.
Requires `pillow` and `reportlab`.

To make a **different** book with the same machinery: rewrite `story.md`, then rewrite the
`SCENES` list and `PAGE_TEXT` in `gen_book.py`. The primitive library (snail, ant, tree,
flower, sky…) is reusable as-is for any garden-animal story; a different setting would need
new primitives, which is the real cost of this approach versus prompt-based generation.

---

## 9. Honest assessment

**What this approach is better at:** absolute character consistency, exact art direction
(eyestalk direction, precise placement), zero per-image cost, instant regeneration, full
reproducibility, and a deterministic style that can't drift.

**What it's worse at:** visual richness. This is clean flat-vector art — appealing and
professional for the age range, but it is not painterly, textured, or detailed the way a
diffusion model or a human illustrator would be. A discerning buyer comparing it against
premium picture books will see the difference.

**The honest recommendation:** the story, structure, layout, cover math, and metadata are
genuinely submission-ready. The art is good-not-gorgeous. If you're publishing seriously
rather than testing the pipeline, consider having the illustrations redone — either through
Canva once its connector is stable, or by a human illustrator using `story.md`'s per-page
`illustration:` lines as the brief. They were written to serve exactly that purpose.
