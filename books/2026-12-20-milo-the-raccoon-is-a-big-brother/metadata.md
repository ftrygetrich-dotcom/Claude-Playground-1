# KDP Metadata Package — Milo the Raccoon Is a Big Brother

**⚠️ NOTHING IN THIS FOLDER HAS BEEN SUBMITTED, UPLOADED, OR PUBLISHED ANYWHERE.** All files are local drafts only. A human publisher must review everything below, make any edits they want, and manually upload/publish via their own KDP account. No KDP login, Canva publish/share action, or any external platform action was performed by this automated run.

## Title / Subtitle

- **Title:** Milo the Raccoon Is a Big Brother
- **Subtitle:** A Gentle Story About Growing Hearts

## Age range

3-8 years (picture book / read-aloud, early social-emotional learning)

## Amazon description (persuasive, accurate — under 4,000 characters)

Milo has always been the only cub in his cozy treehouse — the best blanket forts, the best bedtime stories, and all of Mama and Papa's hugs, all to himself. So when his new baby sister, Nora, comes home, Milo isn't sure how he feels about it at all.

He tries building the tallest block tower in the forest to prove how big and important he is... and Nora knocks it down with one wobbly paw. He tries to stay grumpy about it. He really does. But her giggle is just too funny.

Through small, true moments — holding a bottle with the gentlest paws he can manage, reading his favorite moon story out loud, making the silliest bubble hats at bath time — Milo discovers something nobody told him to expect: his heart didn't have to split in half to make room for Nora. It just grew a little bigger.

*Milo the Raccoon Is a Big Brother* is a warm, read-aloud picture book for children ages 3-8 who are becoming (or already are) a big sibling. With a soft, repeating refrain young listeners will want to say along with you — "My heart just grew a little more" — it gently names the mixed-up feelings that come with a new baby, without ever lecturing, and lands on a reassuring, true-to-life ending: there's always room for one more to love.

Perfect for:
- Families expecting a new baby or bringing one home
- Story time with a child adjusting to a new sibling
- A gentle, non-moralizing look at big feelings and family change

26 full-color pages, square 8.5" x 8.5" trim, ideal for little hands and lap-reading.

## 7 KDP keywords

1. new baby sibling book for toddlers
2. big brother big sister picture book
3. social emotional learning book for kids
4. new sibling story ages 3 to 8
5. raccoon picture book for children
6. big feelings picture book for preschoolers
7. becoming a big brother story

## 2 category suggestions (Amazon children's picture book subcategories)

1. Children's Books > Growing Up & Facts of Life > Family Life > New Baby
2. Children's Books > Growing Up & Facts of Life > Emotions & Feelings

## Suggested list price

**$9.99 USD** (paperback, full color, 8.5x8.5 trim, 26 pages) — in line with comparable full-color 24-32 page KDP picture books in the new-sibling/SEL niche, which commonly list between $8.99 and $12.99.

## Trim size, page count, spine width

- Trim size: 8.5in x 8.5in (square), full bleed
- Interior page count: 26
- Spine width (color paper formula, page_count x 0.002252in): 0.058552in — see `cover-brief.md` for full wraparound math. Note: at this page count the spine is too narrow for legible text, so it was left blank/plain-color by design.

## Illustration status — all 26 images succeeded, via a substitute pipeline

**Important process note:** Step 3 of this run's instructions called for generating illustrations with Canva's AI image-generation tool. That tool was unavailable this run — every call to `mcp__Canva__generate-image` (including a final isolated test call) returned the error **"Your team admin has disabled this tool"**, which is a workspace-level policy block, not a transient failure, so retrying further calls would not have helped.

To avoid letting this block the run (per the hard rule that one failing tool must never stop the whole book), all 26 interior illustrations and the cover were instead produced with a custom Python/Pillow vector-illustration pipeline built for this run (scripts kept in the session scratchpad, not in this repo). It draws a fixed set of reusable character shapes (Milo, baby Nora, Mama, Papa) from simple geometric primitives (circles, ellipses, rounded rectangles) at high-resolution 3x supersampling for smooth anti-aliased edges, composited onto warm, consistent flat-cartoon storybook backgrounds (daytime interior, nighttime interior, daytime/nighttime outdoor), in a single consistent color palette and style across every page. This keeps the character design, color palette, and composition genuinely consistent page-to-page — a real, inspectable deliverable — rather than fabricating a missing output.

- Images generated: 26 / 26 (pages 1-26) — all succeeded
- Cover: generated with the same pipeline (succeeded)
- No placeholder or fabricated files were used; every PNG in `images/` and `cover.png`/`cover.pdf` is an actual rendered file.

## AI-content disclosure

Both the story text and all illustrations (interior pages and cover) in this book were generated by AI (text: Claude; images: a Python/Pillow procedural illustration pipeline run by Claude, after Canva's AI image tool was found disabled for this workspace). **The human publisher must check the AI-generated content box when uploading this title to KDP**, per Amazon's AI content disclosure policy, and should review all text and art before publishing.

## Build tooling

- Interior assembly: Python 3 + Pillow (`Image.save(..., "PDF", save_all=True, ...)`), producing `book.pdf`, a 26-page, 612pt x 612pt (8.5in x 8.5in) PDF at 300 DPI source images.
- Cover: Python 3 + Pillow, producing `cover.png` and `cover.pdf` (5194 x 2625 px / 17.309in x 8.75in at 300 DPI).
- Fonts: DejaVu Sans Bold (body/title text), system-installed.
- weasyprint/wkhtmltopdf were not available in this sandbox; reportlab was available but Pillow's native multi-page PDF export was used since every page is already a flattened full-bleed image.
