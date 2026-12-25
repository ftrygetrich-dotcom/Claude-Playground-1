# KDP Metadata Package — Momo the Koala Tries One Bite

## ⚠️ Nothing has been submitted anywhere
This is a draft production package only. No files have been uploaded to KDP, Canva's publish/share
features, or any other external platform. A human must review everything in this folder and publish
manually via KDP.

## ⚠️ Image generation was unavailable this run
Canva's AI image generation tool (`mcp__Canva__generate-image`) returned **"Your team admin has
disabled this tool"** on both the initial attempt and the retry — the same persistent,
account-level policy block seen on the 2026-12-22 and 2026-12-24 runs, not a transient failure.
As a result:
- **0 of 26** interior illustrations were generated.
- **0 of 1** cover illustrations were generated.
- `book.pdf` was still assembled and is print-ready in layout, but each page shows a clearly
  labeled dashed-border **illustration placeholder box** containing the exact illustration prompt
  text instead of finished art, plus the full story text correctly placed in a high-contrast band.
- `cover-brief.md` documents the full wraparound-cover math and a step-by-step brief a human (or a
  future run, once the Canva tool is re-enabled) can execute in a few minutes.
- **This book is not ready to publish as-is.** A human must generate/insert the 26 interior
  illustrations and the cover art before upload.

## Title / Subtitle
- **Title:** Momo the Koala Tries One Bite
- **Subtitle:** A Sweet Forest Story About Trying New Things

## Age range
3-8 years (preschool through early elementary)

## Amazon description (draft, under 4,000 characters)
Momo the koala only ever eats one thing: eucalyptus leaves. Crunchy ones, soft ones, green ones —
Momo doesn't want anything else, thank you very much.

But when Mama Koala spreads a big checkered blanket under the old fig tree for a forest picnic
full of mangoes, blueberries, and crunchy carrots, Momo isn't so sure. His friends Zizi the parrot
and Bruno the bear cub dig right in and love every bite — but to Momo, that juicy orange mango
looks a little bit... suspicious.

With Mama's gentle encouragement ("You don't have to eat it all — how about just one tiny bite?"),
Momo scrunches his eyes shut and takes the tiniest, bravest bite of his life. Sweet! Juicy! It
tastes like sunshine! One brave bite turns into a whole afternoon of giggly discoveries — tart
blueberries, crunchy carrots, and a brand-new game called the One Bite Club, where everyone tries
something new together.

By nightfall, Momo still loves his eucalyptus leaves best of all — but now he tries one new bite
of something else every single day, because trying new things turned out to be an adventure, not
something scary.

A warm, giggle-filled read-aloud for picky eaters (and the grown-ups who love them), "Momo the
Koala Tries One Bite" turns mealtime worries into a gentle, encouraging game — no pressure, no
lectures, just one tiny brave bite at a time.

Perfect for:
- Picky eaters and kids nervous about trying new foods
- Family mealtime routines and read-aloud time
- Parents and caregivers looking for a gentle, non-preachy story about curiosity and courage at
  the table

Ages 3-8. 26 full-color pages. A warm, silly, reassuring story with a happy ending and zero
pressure to "clean your plate."

*(Current draft length: well under the 4,000-character KDP limit.)*

## 7 KDP keywords
1. picky eater book for kids
2. trying new foods picture book
3. koala picture book for toddlers
4. mealtime courage children's book
5. social emotional learning picture book
6. kids book about trying new things
7. picture book about curiosity and courage

## 2 category suggestions
1. Children's Books > Growing Up & Facts of Life > Manners & Etiquette
2. Children's Books > Animals > Bears (or: Children's Books > Social Situations > Values &
   Virtues, depending on final KDP category availability at upload time)

## Suggested list price
$9.99 USD (comparable 24-30 page full-color 8.5x8.5 KDP paperback picture books in the
mealtime/SEL niche typically list between $8.99 and $12.99; $9.99 sits mid-range and leaves
reasonable KDP paperback royalty margin at this page count and trim size).

## Trim size, page count, spine width
- Trim size: 8.5 in x 8.5 in (square, full bleed)
- Interior page count: 26 (includes title page and closing page)
- Spine width: 0.0586 in (26 pages x 0.002252 in/page, color interior) — full math in
  `cover-brief.md`

## Image status
- Interior illustrations: 0 / 26 generated (Canva AI image tool disabled by team admin this run;
  `book.pdf` uses labeled placeholder boxes with the exact illustration prompts instead)
- Cover illustration: 0 / 1 generated (full brief with prompts and math in `cover-brief.md`)

## AI-content disclosure
Both the **text** and the **images** in this book's final published form are intended to be
AI-generated (story text was fully AI-generated this run; images were not generated this run due
to a tool outage but are intended to be AI-generated once produced). **The human publisher must
tick the AI-generated content disclosure box when uploading this title to KDP**, per Amazon's AI
content policies, and should update that disclosure if a human illustrator is used instead for
the artwork.

## Tooling used
- Text/story: written directly by the automation agent.
- Layout/PDF: Python + WeasyPrint (HTML/CSS rendered to PDF; `pip install weasyprint` this run).
  The exact HTML source rendered to `book.pdf` is saved as `book.html`.
- Cover: not generated; see `cover-brief.md`.
- Images: Canva AI image generation (`mcp__Canva__generate-image`) — attempted, blocked by team
  admin policy, not used.
