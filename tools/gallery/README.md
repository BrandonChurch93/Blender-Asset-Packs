# Overnight options gallery

The page built on December 2 so Brandon can scroll through every kept picture of rounds 5 and 6 (1,001 sheets), star the ones he wants and copy their codes back into the chat.
It is published in the project chat. This folder keeps its source so the page can be changed later.

## What is here

| Path | What it is |
|---|---|
| `site/index.html`, `site/style.css`, `site/base.css`, `site/app.js` | The page |
| `site/data.js` | The list of sheets: code, name, set, kind, round, caption and known flaw of each, plus the shortlist, the newest line-ups and the 14 open decisions |
| `build/thumbs.py` | Makes the small pictures, `site/t/CODE.webp` (800 px wide, 520 px for tall sheets) |
| `build/full.py` | Makes the large pictures, `site/f/CODE.webp` (1920 px on the long edge) |
| `build/build_data.py` | Writes `site/data.js` |

The pictures are not in this folder. The published page carries 1,001 small and 1,001 large pictures, about 153 MB together, made from the drafts.

## What the page does

- Five views: Start here, Decisions, Sweetheart, Bardic, Trickster.
- Start here shows how to use the page, SWFX41 and the sheets closest to it, the newest line-ups (6A and 6B) and a shortlist of 24 sheets per set.
- Each set view holds every kept sheet of that set, grouped by kind, newest first or oldest first.
- Decisions lists the 14 choices that are still open, each with the sheets that bear on it.
- Selecting a picture opens it large with its caption, its weapons and any known flaw. It can be zoomed to the full-size original, which is loaded from this repo.
- Any picture can be starred. "My picks" lists the starred codes by set and copies them as text for the chat.
- The search box finds sheets by code, weapon, effect or any word of a caption.

Picks are not saved anywhere. They are kept in the page address while the page is open, so a copied address carries them.

The shortlist, the line-ups and the wording of the decisions are the assistant's judging, not Brandon's choices.

## To rebuild

The three scripts are kept as a record of how the page was made. They read the working folder of the session that made them (the lossless pictures and one small file per sheet), so their paths at the top of each file have to be pointed at this repo first:

1. Pictures: the kept sheets are in `references/drafts/round-5/clean/` and `references/drafts/round-6/`.
2. Sheet facts: `references/drafts/round-5/looks.json` and `prompts.json` hold the name, caption, kind and set of each sheet.
3. Run `thumbs.py`, then `full.py`, then `build_data.py`. The first two need Pillow.
4. Serve `site/` with any static file server.

If `site/f/` is missing, the large view loads each picture from this repo instead. If `site/t/` is missing, the small pictures do not show.

## What was tested, and what was not

Tested on December 2 in Chromium, on a local copy of the page:

- Desktop size, 1600 by 900: the five views, the counts, search, the three tile sizes, the large view (keys, zoom, pan, links), starring, the picks panel and copying, the page address, and the back-to-top button.
- Phone size, 390 by 844, with touch: the same, plus swiping between pictures, tapping to zoom, and control sizes (44 px or more).
- No sideways scrolling of the page at 320, 375, 390 and 768 px wide.
- No errors in the browser console in any of these.

Checked on the published copy, in Chromium at 1440 by 900: the page loads, the large view opens, and a sample of 201 small and 201 large pictures (every fifth sheet) all load.

Not tested: a real phone, Safari, Firefox, and a screen reader.
