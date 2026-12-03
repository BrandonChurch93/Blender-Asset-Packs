# Overnight options gallery

The page Brandon scrolls through to look at every kept picture, star the ones he wants and copy their codes back into the chat.
It was built on December 2 for rounds 5 and 6 (1,001 sheets). On December 3 the 981 sheets of round 7 were added, so it now holds 1,982 sheets: Sweetheart, Bardic and Trickster as before, the three new packs (Pearl Tide, Faewing and Alchemist) and the 7 first looks that were not taken further.
It is published in the project chat and has not been published publicly. This folder keeps its source so the page can be changed later.

## What is here

| Path | What it is |
|---|---|
| `site/index.html`, `site/style.css`, `site/base.css`, `site/app.js` | The page |
| `site/data.js` | The list of sheets: code, name, set, kind, round, caption, weapons and known flaw of each. It also holds the two projects, the shortlists, the newest line-ups, the ten first looks and the 25 open decisions (11 for the new packs, 14 for the first three sets) |
| `build/thumbs.py` | Rounds 5 and 6: makes the small pictures, `site/t/CODE.webp` (800 px wide, 520 px for tall sheets) |
| `build/full.py` | Rounds 5 and 6: makes the large pictures, `site/f/CODE.webp` (1920 px on the long edge) |
| `build/build_data.py` | Rounds 5 and 6: wrote the first `site/data.js`, on December 2 |
| `build/media7.py` | Round 7: makes the small and the large picture of every round-7 sheet, at the same sizes |
| `build/build_data7.py` | Writes `site/data.js` for rounds 5 to 7. Rounds 5 and 6 are read from `data_r56.json` and kept as they were. The captions, known flaws, shortlists and decisions of round 7 are written out in this script |
| `build/data_r56.json` | The rounds 5 and 6 part of `data.js`, as `build_data.py` wrote it |

The pictures are not in this folder. The published page carries 1,982 small and 1,982 large pictures, about 288 MB together, made from the drafts.

## What the page does

- 9 views: Start here, Decisions, Sweetheart, Pearl Tide, Faewing, Bardic, Trickster, Alchemist and Other first looks. The packs are in the order of the two projects Brandon described: the three girly packs, then Bardic, Trickster and the pack picked to go with them.
- Start here has seven parts. "How to use this page". "Three new packs": for each pack its first look, line-ups 6A, 6B and 6C, and the sheet of the four set reveals rated highest. "Two projects": line-up 6A of all six packs, three to a project. "Shortlist for the new packs": 24 sheets per pack. "The 7 other first looks". "Sweetheart, Bardic and Trickster", unchanged from December 2: SWFX41 and the sheets closest to it, line-ups 6A and 6B, and a shortlist of 24 sheets per set. "Everything else": a way into each view.
- Each pack view holds every kept sheet of that pack, grouped by kind, newest first or oldest first.
- Decisions lists the 25 choices that are still open, in two groups, each choice with the sheets that bear on it.
- Selecting a picture opens it large with its caption, its weapons and any known flaw. It can be zoomed to the full-size original, which is loaded from this repo. If the original does not load, the page tries once more after 1.2 seconds, and if that fails too it keeps showing the 1920 px picture.
- Any picture can be starred. "My picks" lists the starred codes by set and copies them as text for the chat.
- The search box finds sheets by code, weapon, effect or any word of a caption.

Picks are not saved anywhere. They are kept in the page address while the page is open, so a copied address carries them.

The choice of the three new packs, the shortlists, the line-ups, the ratings and the wording of the decisions are the assistant's judging, not Brandon's choices. Nothing in the gallery is approved.

## To rebuild

The scripts are kept as a record of how the page was made. They read the working folders of the session that made them (the lossless pictures and one small file per sheet), so the paths at the top of each file have to be pointed at this repo first:

1. Pictures: the kept sheets are in `references/drafts/round-5/clean/`, `references/drafts/round-6/clean/` and `references/drafts/round-7/clean/`.
2. Sheet facts: `looks.json` and `prompts.json` in each of the three round folders hold the name, caption, kind and set of each sheet.
3. Rounds 5 and 6: run `thumbs.py`, then `full.py`. Round 7: run `media7.py`. All three need Pillow.
4. Run `build_data7.py --sha COMMIT`, where COMMIT is the commit of this repo that the full-size links should point at. It stops if a round-7 picture is missing from that commit.
5. Serve `site/` with any static file server.

If `site/f/` is missing, the large view loads each picture from this repo instead. If `site/t/` is missing, the small pictures do not show.
The full-size links in `site/data.js` point at commit `c9fe9d2`, the one that added the last round-7 pictures. They keep working after later commits.

## What was tested, and what was not

Tested on December 2 in Chromium, on a local copy of the page with rounds 5 and 6:

- Desktop size, 1600 by 900: the five views, the counts, search, the three tile sizes, the large view (keys, zoom, pan, links), starring, the picks panel and copying, the page address, and the back-to-top button.
- Phone size, 390 by 844, with touch: the same, plus swiping between pictures, tapping to zoom, and control sizes (44 px or more).
- No sideways scrolling of the page at 320, 375, 390 and 768 px wide.
- No errors in the browser console in any of these.

Checked on the published copy on December 2, in Chromium at 1440 by 900: the page loads, the large view opens, and a sample of 201 small and 201 large pictures (every fifth sheet) all load.

Tested on December 3 in Chromium, on a local copy of the page with round 7 added:

- Desktop size, 1600 by 900: the 9 views and their counts, the 25 decisions in their two groups, search (by code, by weapon, by words of a caption and by a word that matches nothing), the three tile sizes, the order switch, the large view (caption, weapons, position, keys, zoom, pan, the known-flaw note and the code link in it, the full-size link and copying it), starring, the picks panel with copying and clearing, the page address carrying the picks through a reload, addresses that open a view or a single sheet, and the back-to-top button, which goes to the title of the view.
- Each of the 9 views was scrolled from top to bottom, and every small picture in it showed.
- Phone size, 390 by 844, with touch: the 9 views by tap, one column of pictures, the large view, swiping between pictures, starring, tapping to zoom and back, closing, the picks panel and "Clear all", which asks first.
- Control sizes at phone size, in all 9 views, the large view and the picks panel, with and without the "Clear all" question: two text links in one decision were 16 px tall and were made 51 px tall. Every button, link and field then measured 44 px or more each way, with one exception. A sheet code inside a known-flaw sentence stays the size of the text around it (41 by 23 px), and the area that answers a tap on it was extended to 46 by 46 px.
- No sideways scrolling in any of the 9 views at 320, 375, 390, 768 and 1600 px wide, nor in the large view or the picks panel at the four narrower widths.
- Zooming to the full-size original, which the page loads from this repo. In one run 12 wide round-7 sheets each switched to the original at the first request, in about 0.2 seconds. So did one tall sheet, and four more sheets that were each opened in a fresh browser window. In other runs GitHub answered the first request of a zoom with an error (502) and the same request correctly when it was asked again. Four such errors were noted during the night, and their cause is not known. That is why the page tries a second time, 1.2 seconds after the first. The second try was also tested with made-up failures: one failure followed by a success shows the original, and two failures leave the 1920 px picture in place.
- 40 originals of round 7 (every 24th sheet) were requested directly from this repo, and all 40 came back as JPEG pictures at the first request.
- All 1,982 small and 1,982 large pictures were requested from the local copy, and every one came back as a WebP picture with the same number of bytes as its file.
- No errors in the browser console in any of these, apart from the GitHub errors and the made-up failures described above.

The local file server used for these tests (the `serve` package) stopped three times with "too many open files", each time after several thousand requests, and was started again each time. The last zoom checks used Python's built-in file server instead. The published copy is served by neither.

The copy published on December 3 had not been checked when this was written.

Not tested: a real phone, Safari, Firefox, and a screen reader.
