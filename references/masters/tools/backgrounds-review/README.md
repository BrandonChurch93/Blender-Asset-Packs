# Backgrounds review page

A picking tool for the film's backgrounds. Brandon asked for it on December 3, 2026, 10:56 PM Mountain Time, in the Building chat (voice-typed, as written):

> "Next, we're gonna need to figure out the backgrounds what we were calling particle effects earlier, but really their backgrounds that are gonna be part of the cinematic video. [...] I'm not sure if you can put together like a review page where I can see all the ones that we've generated so far cause we've already made some really cool ones I could actually just pick out the ones from the list. Would you recommend one per pack or could I do like one per pack and then like one or two for the special weapons of each pack that would only play when that weapons on screen?"

Nothing on the page is a decision until Brandon sends his list. The film is not planned here; that is Stage 4, in the build repo.

## Changed on December 4, 2026, after Brandon's words of 1:41 PM and 1:42 PM

STATED, Brandon in the Building chat: 1:41 PM Mountain Time, "Here is the background effect I like for the bar set BDBG4B"; 1:42 PM, "Go with version B for the eclipse staff". This section was written at 2:09 PM Mountain Time. The files here hold the change; the upload to the page's address is the Building chat's step and is not recorded in this section.

- BDBG4B carries the mark "Your pick" for the Bardic set. BDBG4 no longer carries it; its caption starts "Your pick at 12:53 PM on December 4, replaced by BDBG4B at 1:41 PM." BDBG15 keeps its mark.
- The box under "How to pick" names BDBG4B behind the Bardic set and, where it said "Open:", states the pick. The Bardic "Start here" note says the same.
- "My picks" opens with these six when the page address holds no picks: SW207, SWFX41, BDBG4B, BDBG15, TR274, TRFX74 (`SW207~SWFX41-SW184|BDBG4B~BDBG15-BD195|TR274~TRFX74-TR251`). A page address that still holds earlier picks after `#p=` keeps showing those, not the new six.
- BDBG15's caption says the Eclipse staff is approved with shaft version B (it said "not approved").
- TRFX74, top right panel, behind the Harvest moon sabre is still the Building chat's reading of Brandon's words, not confirmed by him. The page says "read as TRFX74 (top right panel)", as before.
- Nothing else changed: 698 pictures, the same order, the same counts. The changes are in `build/add_dec4_round2.py` (which writes them into `site/data.js`), `site/app.js` and `site/index.html`. Only that last build step was run again, on the data the first two steps had made; the two first steps were not run again.
- MEASURED on the local copy only, after 1:59 PM and before 2:08 PM Mountain Time, with real clicks (Chromium, 1440 wide, and 375 wide for the overflow point): every flow in `FLOWS.md` passed, with no console errors and no failed requests; the measured values are at the end of `FLOWS.md`.
- One side effect, MEASURED: searching "BDBG4B" now finds two pictures, BDBG4B and BDBG4, because BDBG4's caption names BDBG4B. Before it found one.
- UNKNOWN from here: the uploaded page after this change, and how it looks inside Brandon's signed-in view.

## Changed on December 4, 2026, after Brandon's word of 12:53 PM

Uploaded again from the Building chat to the same address between 1:16 and 1:18 PM Mountain Time (clock readings taken before and after, not the upload's own time). STATED by the upload tool: uploaded. It is not published. MEASURED: the uploaded folder held 1,419 files.

- Brandon's Bardic picks (`../../backgrounds/README.md` has his words) carry the mark "Your pick": BDBG4 behind the whole set, BDBG15 behind B1 BD195 Eclipse staff, the main weapon. "My picks" now opens with six when the page address holds no picks: SW207, SWFX41, BDBG4, BDBG15, TR274, TRFX74.
- Two new pictures, BDBG4A and BDBG4B (tag "New, December 4, 1 PM"), stand next to BDBG4: `../../backgrounds/bardic-round-2/`. They are BDBG4 with a stronger aurora, two strengths of that one change. The page now holds 698 pictures, 268 of them Bardic.
- The box under "How to pick" now starts "Picked on December 4:" and names the open choice: keep BDBG4 as it is, or pick BDBG4A or BDBG4B.
- `build/add_dec4_round2.py` makes these changes to `site/data.js` after `build/add_dec4.py`; the words on the page are in `site/app.js` and `site/index.html`.
- MEASURED on the uploaded copy between 1:16 and 1:19 PM Mountain Time, in a fresh browser through the upload's test address (Chromium, 1440 wide, and 375 wide for the overflow point): the page answers 200 and opens on Bardic (268) with 6 in "My picks"; Sweetheart 183 and Trickster 247, together 698; the first cards are BDBG4 (Your pick), BDBG4A, BDBG4B, BDBG15 (Your pick), BDBG1; their small pictures load at 720 x 402; the large view of BDBG4B opens at 1600 x 893 and Previous gives BDBG4A; each of the eight filters shows as many cards as its count (268, 30, 81, 138, 32, 2, 15, 17); searching "aurora" finds BDBG4, BDBG4A, BDBG4B and BDBG14; pressing "Set background" on BDBG4B makes 7 picks, a reload keeps 7, pressing it again gives 6; the copied list names the six picks; each set tab marks its two picks; no sideways scroll at 375; no failed requests and no console errors. A screenshot of the uploaded copy shows the box, the note and the four cards in that order.
- MEASURED from the Building chat's machine at 1:18 PM: the full-size links of BDBG4A and BDBG4B (raw GitHub addresses at commit `3ac847e`) answer 200 with 917,210 and 953,970 bytes.
- MEASURED on the local copy only, between 1:10 and 1:16 PM, with real clicks (`FLOWS.md` in this folder lists the flows): Oldest and Newest flip the order; S, M and L change the card width (259, 328, 672); the weapon chooser lists the six Bardic weapons and adds a special-weapon pick; remove in "My picks" works; "Clear all" asks first, then leaves 0 and the address `#p=~|~|~`, still 0 after a reload; a page opened with no address shows six.
- UNKNOWN from here: how the page looks inside Brandon's signed-in view.

## Changed on December 4, 2026, after Brandon's word of 10:30 AM

Uploaded again from the Building chat on December 4, 2026, to the same address: first between 11:03 and 11:05 AM Mountain Time, then once more between 11:07 and 11:12 AM with the same files, so that the uploaded copy could be tested through the upload's own test address. STATED by the upload tool at the second upload: uploaded, 1,415 files, not published. The times are clock readings taken before and after each step, not the upload's own time.

- 16 new Bardic background options (codes BDBG, tag "New, December 4") stand first in the Bardic "Start here": `../../backgrounds/bardic-round-1/`. The page now holds 696 pictures and opens on Bardic.
- Brandon's picks of December 4, 10:30 AM Mountain Time (`../../backgrounds/README.md`) carry the mark "Your pick" (SWFX41, SW207, TR274, and TRFX74 as read) and are in "My picks" when the page address holds no picks.
- `build/add_dec4.py` makes these changes to `site/data.js` after `build.py`; the changes to the page itself are in `site/app.js`, `site/index.html` and `site/style.css`.
- MEASURED on the uploaded copy, between 11:12 and 11:14 AM Mountain Time, in a fresh browser (Chromium, 1440 wide, and 375 wide for the last point): opens on Bardic (266) with 4 in "My picks" (SW207, SWFX41, TR274, TRFX74); Sweetheart 183 and Trickster 247, together 696; the first 16 cards are BDBG1, BDBG11 and so on to BDBG8, BDBG18, small pictures loaded; the large view opens at 1600 x 893, Next and Previous work, and the full-size link goes to the file in this repo; each filter shows as many cards as its count; search finds by word and by code; Oldest and Newest flip the order; S, M and L change the size; "Set background" and "Special weapon" (with the weapon chooser) add picks; removing one works; a reload keeps the picks in the page address; "Clear all" asks first and stays cleared after a reload; a page opened with no address shows the four picks again; no console errors; no sideways scroll at 375.
- The page's own address answers an automated browser with a bot check, so the test went through the upload's test address, which serves the same uploaded files. UNKNOWN from here: how the page looks inside Brandon's signed-in view. MEASURED: a screenshot of the uploaded copy taken through the test address shows the heading, the three set tabs with Bardic chosen, the "Picked on December 4" box and the new pictures first.
- Before the upload the same flows passed on the local copy (`site.FLOWS.md` in the work folder, screenshots of 11:02 to 11:03 AM).

## Where it is

- The page: https://www.perplexity.ai/computer/a/fantasy-rpg-weapon-pack-2-back-wVQa3U5lTBuQQlDlz9fRbw, uploaded from the Building chat on December 3, 2026, 11:37 PM Mountain Time as a private preview. STATED by the upload tool: only Brandon can open it until he shares or publishes it. It is not published.
- This folder holds the page's source: `site/` (the page) and `build/build.py` (makes the picture copies and `site/data.js`). The picture copies (`site/t`, `site/f`, `site/w`, about 89 MB) are not in git; the script makes them again.

## What it shows

Every effect, background and set-reveal sheet kept in `references/drafts/` for Sweetheart, Bardic and Trickster from rounds 4, 5 and 6, as listed in `references/drafts/README.md` (round 4) and `tools/gallery/build/data_r56.json` (rounds 5 and 6). Both are the Generations chat's files; the script reads them and writes nothing there. MEASURED by the script at commit `1f22792`:

| Set | Pictures | Whole set | One weapon | Storyboards | Effects off |
|---|---|---|---|---|---|
| Sweetheart | 183 | 84 | 60 | 25 | 14 |
| Bardic | 250 | 71 | 130 | 32 | 17 |
| Trickster | 247 | 141 | 56 | 36 | 14 |
| All | 680 | 296 | 246 | 93 | 45 |

- Not on it: round 7's effect pictures, which belong to Pearl Tide, Faewing and Alchemist.
- The pictures show ideas on earlier versions of the weapons. Brandon picks the look of the background, not the weapon standing in it.
- "Start here" (14, 12 and 14 pictures) holds what Brandon has said he likes (SWFX41, BDFX2, TR17, TR18; his words are in `references/drafts/README.md`), then the sheets the Generations chat put forward on December 2 as closest to those and as its finalists. "Shortlist" marks its shortlist. Both are its judging, not his choices. The Building chat ranked nothing.
- "Known flaw" notes are the Generations chat's, from the same data file.
- The 18 small weapon pictures in the chooser are cut from the reduced final pictures in `references/masters/`.

## How picks come back

- "Set background": one for each set, behind that set all through its part of the film. "Special weapon": a background that plays only while one named weapon is on screen. A second or third pick of the same kind is listed as "choice 2", "choice 3".
- "My picks" gives a plain list to copy and paste into the Building chat. That pasted list is the record.
- The picks are also kept in the page's address after `#p=`, so a reload keeps them: sets in the order SW, BD, TR separated by `|`; in each set the set backgrounds, then `~`, then the special-weapon backgrounds; codes separated by `.`; a special-weapon pick is `picture-weapon`, with nothing after the hyphen when the weapon is not said yet. Example: `#p=SWFX41.SWFX26~SWFX51-SW187|~|TR18~TR17-TR287`. Nothing is saved anywhere else.

## Make it again

    python3 build/build.py --repo /path/to/Blender-Asset-Packs --sha <commit the full-size links point at>
    python3 build/add_dec4.py --raw <folder of the 16 round 1 pictures> --sheets <folder of the round 1 sheets> --sha <commit>
    python3 build/add_dec4_round2.py --raw <folder holding BDBG4A.png and BDBG4B.png> --sha <commit>

Needs Python 3 with Pillow. The full-size links on the page point at raw GitHub addresses of this public repo at that commit. Then upload `site/`.

## Tested

MEASURED December 3, 2026, in a headless browser on the Building chat's machine:

- No sideways overflow at 1440, 1340, 1280, 1180, 1179, 1024, 768, 414, 375, 360 and 320 px wide (measured again on the final version); all eight filters show at 1024 px and wider, and below that the filter row scrolls sideways; no console errors.
- Set tabs, filters, search, order, size, both pick buttons, the weapon chooser, the viewer with arrow keys, the picks drawer (reorder, remove, change weapon, copy, clear) and the address round trip (seven picks out and back, the copied list equal).
- On the uploaded page: small and large pictures and the 18 weapon pictures load.
- UNKNOWN: how it behaves on Brandon's own devices; he has not opened it yet.
