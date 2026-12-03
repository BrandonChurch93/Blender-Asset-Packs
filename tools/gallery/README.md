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
| `build/stamp.py` | Marks the four files that `index.html` loads with a short hash of their content (`app.js?v=...`), so that a browser never pairs a new page with older files it has kept. `--check` only reports |
| `build/pubcheck.py` | Check: requests every small and large picture from a served copy and compares each with the local file |
| `build/webkit_check.js` | Check: runs the page in Playwright's WebKit build, as a page of its own, with iPhone settings and inside a frame |

The pictures are not in this folder. The published page carries 1,982 small and 1,982 large pictures, about 288 MB together, made from the drafts.

## What the page does

- 9 views: Start here, Decisions, Sweetheart, Pearl Tide, Faewing, Bardic, Trickster, Alchemist and Other first looks. The packs are in the order of the two projects Brandon described: the three girly packs, then Bardic, Trickster and the pack picked to go with them.
- Start here has seven parts. "How to use this page". "Three new packs": for each pack its first look, line-ups 6A, 6B and 6C, and the sheet of the four set reveals rated highest. "Two projects": line-up 6A of all six packs, three to a project. "Shortlist for the new packs": 24 sheets per pack. "The 7 other first looks". "Sweetheart, Bardic and Trickster", unchanged from December 2: SWFX41 and the sheets closest to it, line-ups 6A and 6B, and a shortlist of 24 sheets per set. "Everything else": a way into each view.
- Each pack view holds every kept sheet of that pack, grouped by kind, newest first or oldest first.
- Decisions lists the 25 choices that are still open, in two groups, each choice with the sheets that bear on it.
- Selecting a picture opens it large with its caption, its weapons and any known flaw. It can be zoomed to the full-size original, which is loaded from this repo. If the original does not load, the page tries once more after 1.2 seconds, and if that fails too it keeps showing the 1920 px picture.
- Any picture can be starred. "My picks" lists the starred codes by set and copies them as text for the chat. Copying tries the browser's older copy command first, which needs no permission and also works inside a frame, then the newer clipboard interface. If both fail, the text is selected so that it can be copied by hand.
- The search box finds sheets by code, weapon, effect or any word of a caption.

Picks are not saved anywhere. They are kept in the page address while the page is open, so a copied address carries them.

The choice of the three new packs, the shortlists, the line-ups, the ratings and the wording of the decisions are the assistant's judging, not Brandon's choices. Nothing in the gallery is approved.

## To rebuild

The scripts are kept as a record of how the page was made. They read the working folders of the session that made them (the lossless pictures and one small file per sheet), so the paths at the top of each file have to be pointed at this repo first:

1. Pictures: the kept sheets are in `references/drafts/round-5/clean/`, `references/drafts/round-6/clean/` and `references/drafts/round-7/clean/`.
2. Sheet facts: `looks.json` and `prompts.json` in each of the three round folders hold the name, caption, kind and set of each sheet.
3. Rounds 5 and 6: run `thumbs.py`, then `full.py`. Round 7: run `media7.py`. All three need Pillow.
4. Run `build_data7.py --sha COMMIT`, where COMMIT is the commit of this repo that the full-size links should point at. It stops if a round-7 picture is missing from that commit.
5. Run `stamp.py` after any change to `base.css`, `style.css`, `data.js` or `app.js`. The host of the published page lets browsers keep those four files for four hours and fetches `index.html` anew every time, so each of the four is loaded by an address that changes when its content does.
6. Serve `site/` with any static file server.

If `site/f/` is missing, the large view loads each picture from this repo instead. If `site/t/` is missing, the small pictures do not show.
The full-size links in `site/data.js` point at commit `c9fe9d2`, the one that added the last round-7 pictures. They keep working after later commits.

## What was tested, and what was not

Tested on December 2 in Chromium, on a local copy of the page with rounds 5 and 6:

- Desktop size, 1600 by 900: the five views, the counts, search, the three tile sizes, the large view (keys, zoom, pan, links), starring, the picks panel and copying, the page address, and the back-to-top button.
- Phone size, 390 by 844, with touch: the same, plus swiping between pictures, tapping to zoom, and control sizes (44 px or more).
- No sideways scrolling of the page at 320, 375, 390 and 768 px wide.
- No errors in the browser console in any of these.

Checked on the published copy on December 2, in Chromium at 1440 by 900: the page loads, the large view opens, and a sample of 201 small and 201 large pictures (every fifth sheet) all load.

Tested on December 3 in Chromium 159 without a window, on a local copy of the page with round 7 added:

- Desktop size, 1600 by 900: the 9 views and their counts, the 25 decisions in their two groups, search (by code, by weapon, by words of a caption and by a word that matches nothing), the three tile sizes, the order switch, the large view (caption, weapons, position, keys, zoom, pan, the known-flaw note and the code link in it, the full-size link and copying it), starring, the picks panel with copying and clearing, the page address carrying the picks through a reload, addresses that open a view or a single sheet, and the back-to-top button, which goes to the title of the view.
- Each of the 9 views was scrolled from top to bottom, and every small picture in it showed.
- Phone size, 390 by 844, with touch: the 9 views by tap, one column of pictures, the large view, swiping between pictures, starring, tapping to zoom and back, closing, the picks panel and "Clear all", which asks first.
- Control sizes at phone size, in all 9 views, the large view and the picks panel, with and without the "Clear all" question: two text links in one decision were 16 px tall and were made 51 px tall. Every button, link and field then measured 44 px or more each way, with one exception. A sheet code inside a known-flaw sentence stays the size of the text around it (41 by 23 px), and the area that answers a tap on it was extended to 46 by 46 px.
- No sideways scrolling in any of the 9 views at 320, 375, 390, 768 and 1600 px wide, nor in the large view or the picks panel at the four narrower widths.
- Zooming to the full-size original, which the page loads from this repo. In one run 12 wide round-7 sheets each switched to the original at the first request, in about 0.2 seconds. So did one tall sheet, and four more sheets that were each opened in a fresh browser window. The page tries a second time, 1.2 seconds after the first, if the original does not load. That was tested with made-up failures: one failure followed by a success shows the original, and two failures leave the 1920 px picture in place.
- 40 originals of round 7 (every 24th sheet) were requested directly from this repo, and all 40 came back as JPEG pictures at the first request. This was done again at 7:23 AM Mountain Time, and each of the 40 was also the same file as in the commit the links point at.
- All 1,982 small and 1,982 large pictures were requested from the local copy, and every one came back as a WebP picture with the same number of bytes as its file.
- No errors in the browser console in any of these, apart from the made-up failures and the 502 errors described below.

Everything in this list was measured before 6:57 AM Mountain Time. After that the page was changed three times: a comment in `app.js`, then the way the Close buttons get the focus and the order of the two ways of copying (both described under "Inside a frame, and in WebKit"), then the marks on the four file names in `index.html`. The desktop run and the phone run were repeated on the local copy after the first two changes, the last time at 7:30 AM, with the same results. The other checks were not repeated on the local copy. All of them were repeated on the published copy, which carries the three changes.

The local file server used for these tests (the `serve` package) stopped three times with "too many open files", each time after several thousand requests, and was started again each time. The last zoom checks used Python's built-in file server instead. The published copy is served by neither.

### The 502 errors

Thirteen times on December 3 a request from a test browser was answered with a 502 error, and the same request, made again straight away, was answered correctly. Ten were requests for a full-size original from GitHub, at a zoom. Three were requests for the published page itself from its host. Three of the thirteen are known only from notes made before 6:45 AM.

About the other ten:

- For seven of them the idle time is known, and each came at the first request of a browser window that had not talked to that host for some minutes. By the log of GitHub replies, the gaps were about 8.5, 9, 13 and 15 minutes. The last two were provoked on purpose, by leaving two windows idle. By the notes of the session, the gaps before the three errors from the page's host were about 6, 20 and 20 minutes. For the other three, at about 6:50, 7:03 and 7:07 AM, the idle time was not recorded.
- Six of the replies were logged with their headers. They carried a `date` header and nothing else, none of the headers that GitHub's servers add.
- An idle gap did not always bring an error. By the log of the two windows that were open on the published copy, neither had asked GitHub for anything for 21 and 30 minutes when each got a correct reply at 7:44 AM.
- Figures from the notes of the session, not measured again: the two provoked replies arrived 9 and 16 ms after the request, and no correct reply from GitHub in the session took less than 69 ms. It did not happen in a fresh window, on first loads after short gaps (0 of 24) or with curl (5 of 5). One window that had been idle for 7.5 minutes got a correct reply.

The likeliest reading is that the errors come from the network gateway of the sandbox the tests ran in, answering in place of a connection that had gone stale while idle, and not from GitHub or from the gallery's host. That is not proven, and it is not known whether Brandon's connection can show the same. A zoom is tried a second time by the page. A failed load of the page itself is not, and loading the page again fixes it.

### Inside a frame, and in WebKit

Brandon opens the gallery inside a frame of the Perplexity app. That frame needs his login and could not be tested. Two stand-ins were tested on December 3 instead, on the local copy at about 7:33 AM and on the published copy between 7:45 and 7:50 AM:

- Chromium 159, with the page inside a frame on a page from another site and no clipboard permission given to the frame: the views and their counts, the large view and where the focus goes, Tab, zoom to the original, the arrow keys, the full-size link, which opens in a new tab, and both copy buttons. The copied text was pasted into a field outside the frame and was the same text. No errors in the console.
- WebKit 27.2, the engine of Safari, in the build that Playwright ships for Linux: as a page of its own at 1440 by 900, with the settings of an iPhone 15 (393 by 659, touch), and inside a frame on another origin. The 9 views and their counts, small pictures (13 of 13 in view loaded, in four columns at 1440 wide), the large view, zoom to the original, the full-size link, both copy buttons with the pasted text compared, the picks panel and "Clear all". No errors in the console. This build is not Safari, and the iPhone settings are not an iPhone.

The first run inside a frame, on the copy published at 7:12 AM, worked but logged four errors in the console. Two came when the page loaded, because the browser refuses `autofocus` attributes in a frame on another site. Two came from the copy buttons, because it refuses the newer clipboard interface there, and copying then went through the older command. The page was changed so that neither happens: the script gives the focus to the Close button when a large view or the picks panel opens, and the older copy command is tried first.

Checked on the published copy on December 3, between 7:42 and 7:51 AM Mountain Time. The page was published three times that morning, at 7:12, 7:38 and 7:42 AM, and these checks are of the last copy. They were made through the temporary preview address that the hosting gives the assistant, in Chromium 159 without a window, with the page as a page of its own:

- Files: `style.css`, `base.css`, `app.js` and `data.js`, each asked for by its marked address, are byte for byte the files in `site/`. `index.html` is the file in `site/` followed by 15,741 characters that the host adds after the body, a script that does nothing unless the page is inside a frame. The host serves the page with a sandbox policy that allows scripts, pop-ups, forms and downloads, so the page cannot use the browser's storage. That is why picks are kept in the page address.
- Pictures: all 1,982 small and 1,982 large pictures were requested, and every one came back as a WebP picture identical (MD5) to the local file, 288,365,270 bytes in 30 seconds.
- The desktop run at 1600 by 900 and the phone run at 390 by 844 gave the same results as on the local copy. The first try of each stopped at once, because the request for the page itself was answered with a 502 error of the kind described above. Each run passed when it was started again.
- Each of the 9 views was scrolled from top to bottom and every small picture in it showed: 1,982 different pictures, none broken, no failed requests.
- Control sizes at 390 by 844: every button, link and field in the 9 views (402 to 761 per view), in the large view and in the picks panel measured 44 px or more each way, except the sheet code in a known-flaw sentence (41 by 23 px, answering taps over 46 by 46 px).
- No sideways scrolling in 53 cases: the 9 views at 320, 375, 390, 768 and 1600 px wide, and the large view and the picks panel at the four narrower widths.
- Zooming: the original showed at the first request, 0.1 to 0.3 seconds after the zoom. With one made-up failure it showed after the second request, which followed the first by 1.25 seconds. With two made-up failures the 1920 px picture stayed and no third request was made.
- No errors in the browser console, apart from the made-up failures and the two 502 errors just mentioned.

The copy published at 7:12 AM had passed the same checks before it was replaced. It was replaced to remove the console errors found inside a frame and to add the marks to the file names.

Not tested: the page inside the frame of the Perplexity app, a real phone, Safari itself, Firefox, and a screen reader.
