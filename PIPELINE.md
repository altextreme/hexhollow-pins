# Hex & Hollow daily pin pipeline

One hand-designed Pinterest pin a day, built from a real Etsy listing photo, linking to that listing.
No fixed template. Everything a run needs is in this repo; nothing lives anywhere else.

## Standing rules (Anthony's words, Nov 19 2026)

- "I don't want the same layout every time." / "I need variety. Lists like tonite, infographics, illustrations, etc."
- "make sure that the color palette is always inspired by the image so it vibes well."
  Sample the field, headline and accent hues from the actual photo every time. Never a house palette.
- "Straight to queue": queue each pin in Buffer with `addToQueue`. No draft step.
- No em dashes anywhere (pin, title, description, alt text).

## Why it's shaped like this

Claude's sandbox can't reach i.etsystatic.com (Etsy photos). It can reach api.github.com and raw.githubusercontent.com.
So a GitHub Action downloads the listing photos into this repo, and raw.githubusercontent.com hosts the finished pin
for Buffer. No image bytes ever go through the GitHub connector (a pin as base64 is ~150K characters, too big for
one run). Instead each day's pin is a hand-written PIL script committed to `render/`, and the **Render pins** action
runs it on GitHub and commits the JPEG.

## Repo layout

| Path | What |
|---|---|
| `queue/photos.txt` | One `listing_id url` per line. Only `https://i.etsystatic.com/...` URLs are fetched. `#` lines are comments. |
| `photos/<listing_id>-<n>.jpg` | Written by the **Fetch listing photos** action. `n` counts that listing's lines in the file, top to bottom. |
| `render/<YYYY-MM-DD>-<slug>.py` | The day's pin as a PIL script. A push runs **Render pins**: Python 3.12 + Pillow + numpy, from the repo root, with env `PIN_OUT=pins/<same name>.jpg`. The script must save a 1000x1500 JPEG to `PIN_OUT`. Scripts whose pin already exists are skipped, so a pin is never overwritten. |
| `pins/<YYYY-MM-DD>-<slug>.jpg` | Finished pins, committed by Render pins. Served at `https://raw.githubusercontent.com/altextreme/hexhollow-pins/main/pins/<name>.jpg` |
| `assets/` | Logos: `hh-monogram-white-140.png` (monogram, tint it), `hh-logo-monogram-white.png`, `hh-logo-full-white.png`, `hh-logo-full-dark.png`. |
| `assets/fonts/` | 26 OFL families as `.woff` (PIL reads them): serifs, condensed, sans, mono, two blackletters, one handwriting. `FONTS.md` says when to use each; `specimen.png` shows them all. |
| `scripts/` | Reference pins as runnable PIL scripts (same `PIN_OUT` contract). Copy the approach, never the layout. |
| `icons/` | Icon bank: 1,512 Phosphor icons in 6 weights (MIT) and 4,180 game-icons.net icons (CC BY 3.0, a few CC0), as recolorable SVGs. `index.json` has one entry per icon (id, source, path, license, author, tags, `hh` categories); `by-category.json` lists ids per Hex and Hollow category; `LICENSES.md` has the licenses and artists; `contact-sheet.png` shows a sample. See **Icons** below. |
| `render/lib/icons.py` | Helper for pin scripts: `from lib.icons import icon, find, credit`. Not a pin; Render pins only runs `render/*.py`. |
| `TASTE_LOG.md` | What Anthony approved and rejected, in his words, with the pin files. Read it before designing and give it to the reviewer. |

Actions trigger on push to their paths and on workflow_dispatch, share one concurrency group, and their commits
don't retrigger workflows. **Fetch listing photos** logs a bad or non-Etsy URL as a warning and skips it rather than
failing. **Render pins** fails loudly if a script errors or doesn't produce a 1000x1500 JPEG; GitHub emails the
person who pushed (Anthony's account) when a run fails. (**Decode pins** for `pins/*.b64` still exists but isn't
used.)

## Daily steps

1. **Read the run log** at the bottom of this file. Don't repeat a listing pinned in the last 14 days, and don't
   repeat the previous run's format.
2. **Pick a listing.** Etsy connector `etsy_list_listings` (shop 66807773). Prefer listings with a lifestyle photo.
3. **Queue its photos.** `etsy_list_listing_images` → `url_fullxfull` for 2 to 4 lifestyle shots. Append
   `listing_id url` lines to `queue/photos.txt` and commit (GitHub connector `create_or_update_file`; it needs the
   file's current sha). Re-fetching old lines is harmless; trim the file now and then.
4. **Wait for the run.** Poll `GET https://api.github.com/repos/altextreme/hexhollow-pins/actions/runs?per_page=1`
   until `status: completed`, `conclusion: success` (about 15 s). Then download
   `https://raw.githubusercontent.com/altextreme/hexhollow-pins/main/photos/<id>-<n>.jpg` into the sandbox.
   Also download what you need from `assets/` and `assets/fonts/` the same way, to try the design locally first.
5. **Pick the format.** Rotate so consecutive days differ: list (setlist, playlist, checklist), big-number
   infographic, field guide or labelled diagram, how-to steps, illustration-led quote, comparison or "this or that".
   It must be adjacent value content people save even without buying, with the product as the photo.
   His best pins look like "5 Things to Put in a Pen-Pal Letter".
   Infographics, lists and diagrams can use the icon bank in `icons/` (see **Icons**). A photo-free icon
   infographic, palette still sampled from the product's photo, is also allowed (Anthony asked for one on Nov 19;
   see the twelve-moons row). Plan its drawn visual first: a grid or list of icons fails review.
6. **Write the script** to `render/<YYYY-MM-DD>-<slug>.py`: Python/PIL at 1000x1500 (follow the design-taste skill
   if available). It reads `photos/`, `assets/` and `assets/fonts/` by relative path and saves to
   `os.environ['PIN_OUT']`. Render it locally first if you can, then commit it with the GitHub connector.
   - Palette: take medians over small regions of the photo (see `scripts/`). Field = the photo's dominant deep hue,
     darkened but still clearly a color (not gray, not near-black). Headline = one saturated hue from the photo.
     One more accent at most. Everything else neutrals pulled from the photo's lights.
   - Image first, full bleed, under half the page height. Flush left, 64 px margins, strict grid.
   - Type: pick the face for the concept from `assets/fonts/FONTS.md`. Never reuse the previous run's display face
     (log it in the run log). For others, `npm pack @fontsource/<family>` if the registry is reachable.
   - Curly quotes and apostrophes. No widows, shadows, gradients, ornaments or em dashes.
   - Logo: `assets/hh-monogram-white-140.png` tinted to the light neutral, wordmark "Hex & Hollow" beside it.
   - Leave a clear pause above the footer; nothing near-touching anything.
   - Downscale to 180 px wide and check the headline and the main element still read.
   - Every fact must be true. Check anything you state. (The "opossums eat 5,000 ticks" claim was debunked; skip
     myths like it.)
   - Save JPEG quality ~80, aim 100 to 190 KB.
7. **Wait for Render pins and review the result.** Poll the Actions runs as in step 4. If it failed, read the run's
   log (`GET .../actions/runs/<id>/jobs`), fix the script and push it under a new slug. When it succeeds, download
   `https://raw.githubusercontent.com/altextreme/hexhollow-pins/main/pins/<name>.jpg` and look at it at full size
   and downscaled to 180 px wide. If anything is off (collision, near-tangent, unreadable at feed size, wrong
   crop), push a revised script under a new name (`-v2`, `-v3`) and review again. Never overwrite a file.
8. **Queue in Buffer.** Org `68ce2bdb4573424f589bb15a`, Pinterest channel `6a616171e2638b94d7b9e986`.
   `create_post` with `mode: addToQueue`, `schedulingType: automatic`, `assets[0].image.url` = the raw URL plus
   `altText`, `metadata.pinterest.boardServiceId`, `title`, `url` = `https://www.etsy.com/listing/<listing_id>`,
   and `text` = description. Voice: elder emo, goth, wry, "It was never a phase." End the description with 3 to 4
   plain search phrases.
   Boards: apparel `1111967032937184648` (Gothic Graphic Tees & Dark Aesthetic Clothing);
   mugs, tumblers, gifts `1111967032937184649` (Witchy & Gothic Mugs, Tumblers & Gifts);
   wall art `1111967032937184691` (Printable Wall Art); Witchy Vibes `1111967032937184729`.
9. **Append a run log row** below and commit.

## Layout skeletons (Anthony, Nov 19 2026: "Fix the layout rule")

Every pin picks a format, a headline face AND a layout skeleton, each different from the last 4 run log rows.
Look at the last 4 pins' JPEGs in `pins/`, not just the log. Rotate at minimum between:

- **a.** Photo full-bleed across the top (edge to edge, hard bottom edge), text block below.
- **b.** Full-bleed photo as the whole background, headline over a sampled-color scrim or panel, minimal text.
- **c.** Side-by-side split: the photo fills one whole side, top to bottom and out to the edge, hard edge on the
  inside; or a full-width photo band through the middle, edge to edge, with text above and below.
- **d.** Type-led: a huge headline fills most of the pin; the photo is a full-width band at the top or bottom edge.
- **e.** Photo full-bleed across the bottom, text top.
- **f.** Big-number or single-statement layout; the photo is a full-width strip at one edge.

## Photo rules (Anthony, Nov 18 2026, on the coffee v2 pin: "Having a faded out image like this in the corner is not in
the design taste skill. It's poorly executed. The graph is fine but it looks gross.")

The photo is always one of two things, nothing else:
1. **Full bleed**: it reaches the pin's edges on every side it touches, and meets the color field in one straight,
   hard, grid-aligned edge.
2. **Full-bleed background**: it covers the whole pin, and text sits on a scrim or panel sampled from it.

Never: a photo inset that floats inside the field, a crop parked in a corner, a feathered or vignetted edge on a cropped
photo, a fade on two or more sides of a crop, rounded or framed photos, or a bleed on only one side (bleed symmetrically
or not at all). A soft fade is allowed in exactly one case: a full-bleed photo whose own background (wall, sky, fog)
already matches the field, fading along ONE straight full-width edge into a field sampled from that same background,
so it reads as one continuous space (the ornament pin, goth-up-the-tree-v2, is the reference). If in doubt, hard edge.
The photo stays under about half the pin's height unless it is the full background.

Never use the "FIELD NOTES /" eyebrow again. Any eyebrow must differ every day, or leave it out. Move the logo
around the grid (any corner, or centered at the foot), never over photo features. Log the skeleton letter in Notes.
Before queuing, put the new pin beside the previous one: if a stranger would think they share a template, redo it.

## Creative director review (Anthony, Nov 18 2026: "You should have some sort of creative director agent give it a look
as part of the workflow." Tightened Nov 18 after it passed coffee v2, which Anthony rejected.)

After Render pins, start a fresh subagent as creative director. Give it: the new pin (full size and 180 px wide), the 3
most recent earlier pins, the listing title, TASTE_LOG.md, and every pin that file names as rejected or approved
(download them from pins/). Not your intent, and nothing defending your choices.

It loads the design-taste skill and works in this order:
1. **Hard fails first.** Answer each yes or no, with a reason. Any yes is an automatic FAIL, whatever the scores:
   - Does the photo float, sit in a corner, or have a feathered, faded or vignetted edge, outside the one allowed case
     in Photo rules?
   - Does the photo bleed on only one side, or fail to reach the edges it touches?
   - Does anything sit a few pixels from something else (a near-tangent), or collide?
   - Is any text under 22 px at 1000 px wide, or unreadable at 180 px wide?
   - Would a stranger think it shares a template with any of the last 3 pins?
   - Does it repeat anything TASTE_LOG.md lists as rejected?
   - Is any fact unchecked or wrong?
2. **Scores**, in the skill's scored critique format: hierarchy, palette fit with the photo, type, photo treatment,
   phone legibility, facts and tone. PASS needs every score at 8 of 10 or better.
3. **Return PASS, or numbered must-fixes.** Default to FAIL when unsure, and say plainly what Anthony would hate.

Fix every must-fix under a new file name, re-render, re-review. Stop after 3 rounds; if it still fails, don't queue it
and report what it kept rejecting. Log the round count and the hard-fail answers in Notes.

## Icons

`icons/` holds two open icon sets for infographics. Pull from it only when an icon carries information.

- **Use icons for:** drawn infographics (a marker per data point, a symbol per bar or zone), list items shown as
  icons instead of bullets or numerals, and labelled diagrams or how-to steps. The icon must say something the
  text would otherwise have to.
- **Never as decoration:** no clip-art sprinkled in corners, no icon next to a headline for vibes, no icon
  repeating the product photo. If removing it loses nothing, remove it. (Ornaments are already a hard fail.)
- **One family per pin:** all Phosphor in a single weight, or all game-icons. Never mix the two, and never mix
  Phosphor weights. Phosphor is the clean set for charts, arrows, time and data; game-icons is the gothic,
  witchy and animal motif set (raven, coffin, potion, moon, candle, skull, cat).
- **Color from the photo:** recolor every icon from the palette sampled for that pin (the light neutral, or the
  headline hue for the one icon that matters most). Phosphor `duotone` takes a second sampled hue as `accent`.
  No icon keeps a default color.
- **Size:** an icon that carries meaning is at least 96 px at full size so it reads at 180 px wide. `thin` and
  `light` Phosphor weights only above 200 px; below that use `regular`, `bold`, `fill` or `duotone`.
- **Find one:** `find('raven')`, `find('chart', source='phosphor')`, `find(hh='gothic')`, or read
  `icons/by-category.json` (categories: gothic, witchy, animals, nature, coffee, music, holiday, food, home,
  data-chart, arrows, weather, time, emotion). Categories come from name keywords, so look at the icon before
  using it. game-icons has no moth; `ph:butterfly` is the closest.
- **Draw it:** in a `render/` script,
  `from lib.icons import icon` then `ic = icon('gi:raven', 160, palette_light)` gives a transparent RGBA image
  (color as `#rrggbb` or an RGB tuple; `weight='bold'` and `accent=...` for Phosphor). Paste it with
  `im.paste(ic, (x, y), ic)`. To try it locally, `pip install resvg-py` and download `icons/index.json` plus the
  SVGs you need from raw.githubusercontent.com into the same paths.
- **Credit:** any pin that uses a game-icons icon credits it in the Buffer description, as the last line before
  the search phrases: `Icons: <artist> / game-icons.net (CC BY 3.0)`, for example
  `Icons: Lorc / game-icons.net (CC BY 3.0)`. `credit(['gi:raven', ...])` returns the exact line (artists
  joined with commas). game-icons asks for the artist's name, so don't drop it. Phosphor needs no credit. Log
  the icon ids in the run log Notes.

## Gotchas

- Buffer's plan caps the org at **10 scheduled posts**. Queue one a day; never batch.
- **Alt text must be 500 characters or fewer** (Pinterest's own limit; keep it under 450 to be safe). Buffer accepts a longer one
  but the post fails at publish time with "An unknown error has occurred". Found Nov 20 2026: every errored pin (wolf, twelve
  moons, moth, black cat) had 560 to 834 characters of alt text; every pin that posted had 494 or fewer. Title max 100,
  description max 800. Count them before create_post.
- **"Already pinned" means a pin exists, not a run log row.** A listing counts as pinned only if a pin linking it is live on
  Pinterest or sent or scheduled in Buffer. Run log rows marked "not queued" or "first tried" do not count. On Nov 22 2026 the
  runs wrongly treated three Cyber sale listings as pinned because failed rows named them: 4618209079 (In Bed by 9),
  4618215622 (Running on Nostalgia) and 4611545302 (Still Growing hoodie). Pinterest has no pin for any of them. Their photos
  failed review before (Nostalgia: no crop clears the slogan; hoodie: the mockup cuts the slogan), so a photo-free pin is fine.
- Buffer fetches the image when it publishes. Never delete or rename a queued pin's file here.
- raw.githubusercontent.com caches for about 5 minutes. Use a new filename for a changed pin; never overwrite.
- This repo is public: listing photos, pins, assets and scripts only. Nothing private, no tokens.
- If any step fails, stop, log it in the run log, and report what failed. Don't queue a half-finished pin.

## Run log

Run log rows now live in **runlog/**, one file per Central-time day: runlog/YYYY-MM-DD.md (for example runlog/2026-11-29.md), with the same columns as before. See runlog/README.md. Read today's file for the daily review budget, and the newest day files for the last 3 or 4 rows (format, font and topical mix). Append each new run's row at the end of today's file, creating it with the table header if it does not exist. Do not add run log rows to this file.
