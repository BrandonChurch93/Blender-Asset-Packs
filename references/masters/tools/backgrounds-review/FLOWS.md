# Main flows (Backgrounds review, Fantasy RPG Weapon Pack 2)

## Page opens on Bardic (since December 4, 2026; before that on Sweetheart)
- Start: index.html
- Steps: load the page
- Expect: heading "Backgrounds review"; tabs Sweetheart 183, Bardic 268, Trickster 247; Bardic selected; "My picks" shows 6 when the address holds no picks (Brandon's picks of December 4); the box "Picked on December 4:" under "How to pick"; group "Start here" first; no console errors

## Set tabs
- Start: index.html
- Steps: click "Bardic", then "Trickster"
- Expect: the cards change to that set; the chip counts change

## Filter chips
- Start: index.html
- Steps: click "Start here", "Whole set", "One weapon", "Storyboards", "Shortlist", "Effects off", "All"
- Expect: only that kind is shown; the count on the chip matches the number of cards

## Search
- Start: index.html
- Steps: type "halo" in "Search: halo, TR232"; then a code such as "SW207"
- Expect: only matching cards; one card for a code

## Order and size
- Start: index.html
- Steps: press "Oldest", "Newest"; press S, M, L
- Expect: card order flips inside each group; picture size changes

## Large view
- Start: index.html
- Steps: click a card picture; press Next and Previous; press Close
- Expect: large picture loads; position "n of m · <Set>"; "Open the full-size original" points at the picture file; closes

## Pick a set background
- Start: index.html
- Steps: press "Set background" on a card
- Expect: button pressed; "My picks" count rises; card shows a flag

## Pick a special weapon
- Start: index.html
- Steps: press "Special weapon" on a card; choose a weapon in "Which weapon is this background for?"
- Expect: pick added with that weapon; count rises

## My picks
- Start: index.html
- Steps: press "My picks"
- Expect: picks by set; text box "This is what gets copied"; "Copy my picks"; remove works; "Clear all" asks first

## Picks survive a reload
- Start: index.html with picks made
- Steps: reload the page
- Expect: the same picks (kept in the page address)

## Clear all stays cleared
- Start: index.html
- Steps: "My picks", "Clear all", "Yes, clear all", reload
- Expect: 0 picks after the reload (the address reads #p=~|~|~); a page opened with no address shows the six picks of December 4 again

# Requested change, December 4, 2026, 10:30 AM (checks)
- Bardic tab: 16 new pictures BDBG1 to BDBG8 (Whole set) and BDBG11 to BDBG18 (One weapon); first in "Start here"; tag "New, December 4"; small and large pictures load; "Open the full-size original" opens the file in the main repo.
- Bardic "Start here" note says why the new ones are there.
- Brandon's picks of December 4, 10:30 AM are marked "Your pick": SWFX41 (scythe), SW207 (Sweetheart set), TR274 (Trickster set), TRFX74 (Harvest moon sabre, top right panel); "My picks" opens with these four when the address holds no picks.
- Total count reads 696; "What is on this page" names the new round.
- Old flows above all still work; no console errors.

# Checked after the 10:30 AM edit, December 4, 2026 (local, Chromium, 1440 and 375 wide)
- Every flow above passed; no console errors; no sideways scroll at 375.

# Requested change, December 4, 2026, 12:53 PM (checks)
- Bardic picks marked "Your pick": BDBG4 (behind the whole set) and BDBG15 (behind B1 BD195 Eclipse staff, the main weapon); "My picks" opens with six when the address holds no picks (SW207, SWFX41, BDBG4, BDBG15, TR274, TRFX74).
- Two new pictures BDBG4A and BDBG4B (Whole set), tag "New, December 4, 1 PM"; Bardic "Start here" opens BDBG4, BDBG4A, BDBG4B, BDBG15, then the rest; small and large pictures load; "Open the full-size original" opens the file in references/masters/backgrounds/bardic-round-2/ of the main repo.
- The box under "How to pick" names the Bardic picks and the open aurora choice; the Bardic "Start here" note says why BDBG4A and BDBG4B are there.
- Total count reads 698; Bardic 268; chips: All 268, Start here 30, Whole set 81, One weapon 138, Storyboards 32, Picked 2, Shortlist 15, Effects off 17.
- Old flows above all still work; no console errors.

# Checked after the 12:53 PM edit, December 4, 2026 (local, Chromium, 1440 and 375 wide)
- Every flow above passed with real clicks; no console errors; no sideways scroll at 375 (page width 375, first card 343 wide).
- Measured: order Newest starts BDBG4B, BDBG4A; Oldest starts BD23; card width S 259, M 328, L 672; large view BDBG4A 1600x893, Next gives BDBG4B, Previous gives BDBG4 with the pick note; picking BDBG4B as a set background makes 7 and it is listed as "Choice 2"; a special weapon pick through the chooser makes 8; remove takes it back to 7; reload keeps 7; "Clear all" asks, then 0 and the address reads #p=~|~|~, still 0 after a reload; a page opened with no address shows 6.

# Requested change, December 4, 2026, 1:41 PM and 1:42 PM (checks)
- BDBG4B carries the mark "Your pick" (behind the whole Bardic set); its large view shows the note "Your pick, December 4, 1:41 PM MT ... It replaces BDBG4, your pick of 12:53 PM."
- BDBG4 no longer carries the mark; its caption starts "Your pick at 12:53 PM on December 4, replaced by BDBG4B at 1:41 PM."; its large view shows no pick note.
- BDBG15 still carries the mark; its caption reads "Behind B1 BD195 Eclipse staff (approved with shaft version B, December 4, 1:42 PM)."; nowhere on the page is the staff called not approved or its shaft open.
- The box under "How to pick" names BDBG4B behind the Bardic set and, where it said "Open:", states the aurora pick; the Bardic "Start here" note says the same.
- "My picks" opens with six when the address holds no picks: SW207, SWFX41, BDBG4B, BDBG15, TR274, TRFX74 (seed SW207~SWFX41-SW184|BDBG4B~BDBG15-BD195|TR274~TRFX74-TR251); on the Bardic tab BDBG4B and BDBG15 show the pick flag and BDBG4 does not.
- Nothing else changed: 698 pictures; Bardic 268; chips All 268, Start here 30, Whole set 81, One weapon 138, Storyboards 32, Picked 2, Shortlist 15, Effects off 17; Bardic "Start here" still opens BDBG4, BDBG4A, BDBG4B, BDBG15; Sweetheart and Trickster as they were.
- Old flows above all still work; no console errors.

# Checked after the 1:41 PM edit, December 4, 2026 (local, Chromium, 1440 and 375 wide; after 1:59 PM and before 2:08 PM Mountain Time, clock readings taken before and after)
- Every flow above passed with real clicks on the built site served from this machine; no console errors and no failed requests; no sideways scroll at 375 (page width 375, first card 343 wide, large view and "My picks" 375).
- Measured: opens on Bardic 268 (Sweetheart 183, Trickster 247, total 698) with 6 in "My picks"; chips 268, 30, 81, 138, 32, 2, 15, 17 each show that many different pictures, "Picked" shows BDBG4B and BDBG15; order Newest starts BDBG4B, BDBG4A, BDBG8, Oldest starts BD23; card width S 259, M 328, L 672.
- Measured: large view BDBG4A "2 of 298 · Bardic" at 1600x893, Next gives BDBG4B with the note of 1:41 PM, Previous twice gives BDBG4 with no pick note and no "Your pick"; BDBG15 keeps its note; the full-size link of each points at its file in references/masters/backgrounds/.
- Measured: "Set background" on BDBG1 makes 7 ("Set background, choice 2"); "Special weapon" on BDBG12 opens "Which weapon is this background for?" with the six Bardic weapons, choosing Harp great bow makes 8; "My picks" lists them by set, "Copy my picks" puts the text of the box on the clipboard; remove takes 8 to 7 to 6; a reload keeps 7; "Clear all" asks "Remove every pick in all three sets?", then 0 and the address #p=~|~|~, still 0 after a reload; a page opened with no address shows six: SW207, SWFX41, BDBG4B, BDBG15, TR274, TRFX74.
- Measured: search "halo" on Sweetheart 11 pictures, all holding the word in name or caption; "SW207", "BDBG15", "TR274" one picture each; "aurora" BDBG4, BDBG4A, BDBG4B, BDBG14. Changed by this edit: "BDBG4B" now finds two pictures, BDBG4B and BDBG4, because BDBG4's caption now names BDBG4B (before it found one).
- Sweetheart and Trickster marks as before: SW207, SWFX41, TR274, TRFX74.
- Looked at by eye in screenshots: the top of the page and the first card row at 1440, the large view of BDBG4B, the top of the page and the first two cards at 375.
- Not done here: the uploaded page. This check is of the local copy only.
