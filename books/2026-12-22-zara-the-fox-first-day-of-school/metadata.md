# KDP Metadata Package — Zara the Fox's First Day of School

## ⚠️ Nothing has been submitted anywhere
This is a draft production package only. No files have been uploaded to KDP, Canva's publish/share
features, or any other external platform. A human must review everything in this folder and publish
manually via KDP.

## ⚠️ Image generation was unavailable this run
Canva's AI image generation tool (`mcp__Canva__generate-image`) returned **"Your team admin has
disabled this tool"** on both the initial attempt and the retry — a persistent account-level policy
block, not a transient failure. As a result:
- **0 of 26** interior illustrations were generated.
- **0 of 1** cover illustrations were generated.
- `book.pdf` was still assembled and is print-ready in layout, but each page shows a clearly labeled
  dashed-border **illustration placeholder box** containing the exact illustration prompt text
  instead of finished art, plus the full story text correctly placed in a high-contrast band.
- `cover-brief.md` documents the full wraparound-cover math and a step-by-step brief a human can
  execute in Canva (or hand to an illustrator) in a few minutes once image generation is available.
- **This book is not ready to publish as-is.** A human (or a future run, once the Canva tool is
  re-enabled) must generate/insert the 26 interior illustrations and the cover art before upload.

## Title / Subtitle
- **Title:** Zara the Fox's First Day of School
- **Subtitle:** A Jumpy-Jelly-Feeling Story About Big First Days

## Age range
3-8 years (preschool through early elementary)

## Amazon description (draft, under 4,000 characters)
Zara the fennec fox kit wakes up excited — today is her very first day of school! But the closer
she gets, the jumpier her tummy feels. Jumpy. Jiggly. Like jelly on a spoon.

With her mama's help, Zara learns a simple trick: shake it, wiggle it, and breathe it away. She
packs her teal backpack with a lucky acorn-shaped pebble, walks the sunny path to the little
round-windowed schoolhouse, and takes a deep breath before stepping through the bright red door.

Inside, a kind owl teacher welcomes her, a floppy-eared rabbit named Pip invites her to build the
tallest block tower in the room, and a shy little hedgehog whispers a secret that makes Zara feel
less alone: everyone gets the jumpy-jelly feeling sometimes.

By the end of the day, Zara has two new friends, one very tall block tower, and a tummy that feels
just fine. A warm, read-aloud story for any child facing a big first day — school, daycare, or
anything new — "Zara the Fox's First Day of School" gives little ones a gentle, concrete way to name
first-day nerves and the reassurance that those feelings pass, and that new things can turn into
something wonderful.

Perfect for:
- Children starting preschool, daycare, kindergarten, or a new classroom
- Bedtime or back-to-school reading
- Parents and caregivers looking for a social-emotional-learning story about first-day nerves,
  making friends, and self-soothing strategies kids can actually use (deep breaths, wiggling it out)

Ages 3-8. 26 full-color pages. A sweet, satisfying ending with no scary moments — just a big, happy
first day.

*(Current draft length: well under the 4,000-character KDP limit.)*

## 7 KDP keywords
1. first day of school book for kids
2. back to school picture book
3. starting school anxiety for kids
4. social emotional learning picture book
5. fox picture book for children
6. new friends story for toddlers
7. feelings and emotions book ages 3-8

## 2 category suggestions
1. Children's Books > Growing Up & Facts of Life > School & Learning
2. Children's Books > Social Situations > Friendship / New Experiences

## Suggested list price
$9.99 USD (comparable 24-30 page full-color 8.5x8.5 KDP paperback picture books in the
first-day-of-school / SEL niche typically list between $8.99 and $12.99; $9.99 sits mid-range and
leaves reasonable KDP paperback royalty margin at this page count and trim size).

## Trim size, page count, spine width
- Trim size: 8.5 in x 8.5 in (square, full bleed)
- Interior page count: 26 (includes title page and closing page)
- Spine width: 0.0586 in (26 pages x 0.002252 in/page, color interior) — full math in `cover-brief.md`

## Image status
- Interior illustrations: 0 / 26 generated (Canva AI image tool disabled by team admin this run;
  `book.pdf` uses labeled placeholder boxes with the exact illustration prompts instead)
- Cover illustration: 0 / 1 generated (full brief with prompts and math in `cover-brief.md`)

## AI-content disclosure
Both the **text** and the **images** in this book's final published form are intended to be
AI-generated (story text was fully AI-generated this run; images were not generated this run due to
a tool outage but are intended to be AI-generated once produced). **The human publisher must tick
the AI-generated content disclosure box when uploading this title to KDP**, per Amazon's AI content
policies, and should update that disclosure if a human illustrator is used instead for the artwork.

## Tooling used
- Text/story: written directly by the automation agent.
- Layout/PDF: Python + WeasyPrint (HTML/CSS rendered to PDF), installed this run (`pip install
  weasyprint`). Script preserved conceptually in `book.html` (the exact HTML source that was
  rendered to `book.pdf`).
- Cover: not generated; see `cover-brief.md`.
- Images: Canva AI image generation (`mcp__Canva__generate-image`) — attempted, blocked by team
  admin policy, not used.

## Next steps for the human reviewer
1. Re-enable Canva's AI image generation tool (or supply illustrations another way).
2. Generate the 26 interior illustrations using the exact prompts in `story.md` (each page's
   `illustration:` line + the fixed character/style description at the top of that file).
3. Generate the cover using `cover-brief.md`.
4. Re-run the layout step (or manually composite) to replace the placeholder boxes in `book.pdf`
   with final art.
5. Proofread text, confirm KDP keyword/category choices, finalize price, and publish manually via
   the KDP dashboard — this agent will not do that step.
