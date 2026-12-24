# KDP Metadata Package — Nina the Hedgehog and the Jar of Stars

## ⚠️ Nothing has been submitted anywhere
This is a draft production package only. No files have been uploaded to KDP, Canva's publish/share
features, or any other external platform. A human must review everything in this folder and publish
manually via KDP.

## ⚠️ Image generation was unavailable this run
Canva's AI image generation tool (`mcp__Canva__generate-image`) returned **"Your team admin has
disabled this tool"** on both the initial attempt and the retry — a persistent account-level policy
block, not a transient failure (same block seen on the 2026-12-22 run). As a result:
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
- **Title:** Nina the Hedgehog and the Jar of Stars
- **Subtitle:** A Gentle Bedtime Story About Being Brave in the Dark

## Age range
3-8 years (preschool through early elementary)

## Amazon description (draft, under 4,000 characters)
Nina the hedgehog loves sunny days — splashing in puddles, chasing bees, and playing in warm
meadow grass. But when the sun goes down and shadows creep across her bedroom wall, Nina doesn't
feel brave at all.

Every rustle and creak sounds scary... until Mama gently suggests they go outside and see what's
really making those nighttime sounds. Paw in paw, Nina and Mama discover that the "scary" curtain
noise is just a swaying tree, and the creaky sound is only a cricket tuning up his tiny song.

Together they catch glowing fireflies in a little glass jar — a cozy, homemade nightlight made of
real starlight. Even a swooping owl turns out to be a friendly neighbor saying goodnight. By the
time Nina tucks herself into bed with her glowing jar beside her, the shadows on her wall look like
silly shapes instead of scary ones, and she drifts off to sleep smiling, unafraid of the dark.

A warm, read-aloud bedtime story for any child who needs a gentle nudge toward nighttime courage,
"Nina the Hedgehog and the Jar of Stars" turns common fears (shadows, strange sounds, the dark
itself) into small, friendly discoveries — and leaves little ones with a comforting, concrete idea
they can try themselves: catching a little "starlight" of their own.

Perfect for:
- Children afraid of the dark, strange nighttime sounds, or sleeping without a nightlight
- Bedtime read-aloud routines
- Parents and caregivers looking for a gentle social-emotional-learning story about courage,
  curiosity, and turning fear into reassurance

Ages 3-8. 26 full-color pages. A sweet, calm ending with no scary moments — just a brave little
hedgehog, a caring mama, and a jar full of starlight.

*(Current draft length: well under the 4,000-character KDP limit.)*

## 7 KDP keywords
1. fear of the dark book for kids
2. bedtime courage picture book
3. nighttime anxiety children's book
4. hedgehog picture book for toddlers
5. social emotional learning picture book
6. calming bedtime story ages 3-8
7. nightlight story for kids

## 2 category suggestions
1. Children's Books > Growing Up & Facts of Life > Values & Virtues
2. Children's Books > Bedtime & Dreams

## Suggested list price
$9.99 USD (comparable 24-30 page full-color 8.5x8.5 KDP paperback picture books in the
bedtime/fear-of-the-dark SEL niche typically list between $8.99 and $12.99; $9.99 sits mid-range
and leaves reasonable KDP paperback royalty margin at this page count and trim size).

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
- Layout/PDF: Python + WeasyPrint (HTML/CSS rendered to PDF), re-installed this run (`pip install
  weasyprint`). The exact HTML source rendered to `book.pdf` is saved as `book.html`.
- Cover: not generated; see `cover-brief.md`.
- Images: Canva AI image generation (`mcp__Canva__generate-image`) — attempted, blocked by team
  admin policy, not used.
