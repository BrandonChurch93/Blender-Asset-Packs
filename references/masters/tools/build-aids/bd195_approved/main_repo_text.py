#!/usr/bin/env python3
"""trickster_a_worker, December 4, 2026, on the lead's order: the words in the main repo clone (references/masters/) and in the tool
sources under mw/ that still said the Eclipse staff was not approved or its shaft open. Exact replacements only; each must be found once.
No picture is made here. The views README is not written here: lead/readme.py (changed here) writes it.   python3 main_repo_text.py "2:20 PM" """
import sys, json
T = sys.argv[1]; W = '/home/user/workspace'; M = W + '/wap2/references/masters'; V = W + '/mw/views'
SAID = 'Brandon, December 4, 2026, 1:42 PM Mountain Time, in the Building chat: "Go with version B for the eclipse staff"'
def edit(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (p[-60:], a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w').write(s); print('edited', p.replace(W + '/', ''), len(pairs))

# 1. lead/readme.py (the lead's script that writes "Where it stands" in the views README)
edit(V + '/lead/readme.py', [
 ('| BD195 B1 Eclipse staff (NOT APPROVED, shaft not picked) |', '| BD195 B1 Eclipse staff (approved with shaft version B) |'),
 ('f"- All {len(done)} approved weapons have their second view here, each in its own folder with the sheet of the three views and the notes: 16 side views and, for BD201, a top view (it lies along the frame). 12 passed the measure against the front; 5 did not and are kept and named (BD201, BD77, BD140, TR284, SW216). The numbers are the worker\'s, made with `landmarks.py`; the lead looked at every sheet and measured each picture again (',
  'f"- All {len(done)+(\'BD195\' in st)} approved weapons have their second view here, each in its own folder with the sheet of the three views and the notes: 17 side views and, for BD201, a top view (it lies along the frame). 12 passed the measure against the front; 6 did not and are kept and named (BD201, BD77, BD140, TR284, SW216, BD195). The numbers are the worker\'s, made with `landmarks.py`; the lead looked at every sheet of the first 17 and measured each of those pictures again ('),
 ('("- B1 BD195 Eclipse staff is NOT APPROVED (Brandon has not chosen its shaft, version A or B). Its side view was made ahead of the pick, from version B with the shaft band made plain, and is in `BD195/` under that label; it did not pass and tells little (last row of the table). Nothing of BD195 is in `references/approved/`." if',
  '("- B1 BD195 Eclipse staff was approved last, with shaft version B (the four invented marks). ' + SAID.replace('"', '\\"') + ' (STATED by the lead). Its side view had been made before he chose, from version B with the shaft band made plain; it did not pass (1 gate line of 11) and tells little (last row of the table). After the approval, on December 4, 2:00 to 2:01 PM, trickster_a_worker ran the view tools again on the approved picture: the same rows, widths, gate, outline numbers and curves came out (MEASURED), and the sheet, the notes and the outline files in `BD195/` no longer carry the label \\"not approved\\". Version A, which he did not choose, is not approved; its picture stays in `../full/`." if'),
 ("print('README: ',len(done),'of 17,',now)", "print('README: ',len(done)+('BD195' in st),'of 18,',now)")])

# 2. lead/extra.json (the lead's lines for the same README)
p = V + '/lead/extra.json'; E_ = json.load(open(p)); L = E_['lines']
i = [k for k, l in enumerate(L) if l.startswith('  - Plain five-pointed stars:')]; assert len(i) == 1
L.insert(i[0] + 1, "  - BD195 Eclipse staff, approved with shaft version B (STATED from the final picture's notes and the weapon's notes; not looked at again for this line): its four shaft marks are invented (a sun over a wave, a crescent moon, sound spreading from a dot, an eclipse ring with a dot above and below); the third can read like today's signal icon upside down, and the fourth, a ring with a dot inside it, is close to the old sign for the sun. The left of the two small brass rivet rings on the foot spike has a short tail and can read as a capital Q; build both rings plain. Side view only: a tiny pale mark on the lower collar's brass band can look like a stamp or two or three small characters at 100 %, nothing readable, not in the front, do not copy. The 17 counted in the lines above are the weapons approved before it.")
j = [k for k, l in enumerate(L) if l.startswith('- Sheets for Brandon, at the top of this folder')]; assert len(j) == 1
old = 'The Bardic sheets show the Eclipse staff in version B under the label NOT APPROVED.'; assert L[j[0]].count(old) == 1
L[j[0]] = L[j[0]].replace(old, 'The two Bardic sheets were made again on December 4, %s Mountain Time, after the Eclipse staff was approved with shaft version B: they show it as an approved weapon, without the label NOT APPROVED (the set sheet is now 3051x2099). trickster_a_worker made them with the same tools and looked at the set sheet whole, reduced, and at the Eclipse staff\'s cell of the high-resolution sheet at 100 %%; in the high-resolution sheet no pixel outside that cell changed (MEASURED).' % T)
json.dump(E_, open(p, 'w'), indent=1, ensure_ascii=False); open(p, 'a').write('\n'); print('edited mw/views/lead/extra.json')

# 3. the masters README, Build aids
edit(M + '/README.md', [
 ('- **Side views** of all 17 approved weapons at 2160x3840', '- **Side views** of all 18 approved weapons at 2160x3840'),
 ('12 pass, 5 did not pass and are kept and named (SW216, BD201, BD77, BD140, TR284).', '12 pass, 6 did not pass and are kept and named (SW216, BD201, BD77, BD140, TR284, BD195).'),
 ('348 files, 266 MB (MEASURED).', '368 files in the 18 weapon folders, 279 MB (MEASURED December 4, %s, after the Eclipse staff\'s 20 files came in).' % T),
 ('except that 3 fail the limit "largest" and pass everything else (SW127 25.4, BD77 26.4, TR94 25.1). Those are the ones with a mended edge:',
  'except that 4 fail the limit "largest" and pass everything else (SW127 25.4, BD77 26.4, TR94 25.1, BD195 18.2). BD195 fails on 13 small glints inside the weapon, none at the cut-out line, and has no mend. The other three are the ones with a mended edge:'),
 ('- **B1 BD195 Eclipse staff** is not approved (the shaft is not chosen). Aids for both versions were made ahead of his pick and are kept apart under that label: `views/BD195/` here and `references/build-aids/not-approved/BD195/` in the build repo (31 files). Its side view did not pass and tells little.',
  '- **B1 BD195 Eclipse staff** is approved with shaft version B. ' + SAID + '. Its aids were made before he chose. After it, on December 4, 2:00 to %s, the view tools were run again on the approved picture (the same measures, the labels "not approved" gone) and its files were put under the plain names: `views/BD195/` here and `references/build-aids/BD195/` in the build repo (20 files, named like those of the other 17; build repo commit `75212c7`). Its side view did not pass (1 gate line of 11) and tells little. Version A, which he did not choose, is not approved: its picture stays in `full/`, and its high-resolution files are kept in `references/build-aids/not-approved/BD195/` of the build repo (11 files with their README), not to be built from. Nothing was deleted.' % T)])

# 4. the final picture's notes
edit(M + '/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - notes.md', [
 ('In the pack; the picture is not moved to `references/approved/` yet. Brandon on December 3, 2026, 10:56 PM Mountain Time: "Everything looks great as far as the finals go." He has not yet said which shaft he takes, A as picked or B with the invented marks (below), so both versions wait in `full/` for that word.',
  'Approved with shaft version B, the invented marks (item 1 below). ' + SAID + '. The version B picture is in `references/approved/` (moved there with `git mv`, commit `ba949fe`). Version A, the picture as picked, is the version he did not choose: it is not approved and stays in `full/`. Before that, Brandon on December 3, 2026, 10:56 PM Mountain Time: "Everything looks great as far as the finals go."; he had not then said which shaft he takes. (This paragraph was changed on December 4, 2026, %s Mountain Time; the rest of these notes is as written before he chose.)' % T),
 ('- Full size: `full/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - 2160x3840.png`', '- Full size, version A (not approved): `full/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture - 2160x3840.png`'),
 ('   - Second version, full size: `full/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png`',
  '   - Second version, version B (approved), full size: `../approved/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png`')])

# 5. PLAN.md
edit(M + '/PLAN.md', [('Brandon chooses; the picked one is not replaced.', 'Brandon chooses; the picked one is not replaced. (He chose the second version, B, on December 4, 2026, 1:42 PM Mountain Time: "Go with version B for the eclipse staff". It is the approved picture; the picked one stays in `full/`, not approved.)')])

# 6. backgrounds
edit(M + '/backgrounds/README.md', [('| Picked. The staff itself is not approved until he picks its shaft |', '| Picked. The staff itself was approved with shaft version B on December 4, 2026, 1:42 PM Mountain Time ("Go with version B for the eclipse staff"); when he picked this background it was not yet |')])
edit(M + '/backgrounds/bardic-round-1/notes.md', [('- B1 BD195 Eclipse staff is not approved. It stands in the line-up, and alone in BDBG15, in shaft version B.',
  '- B1 BD195 Eclipse staff was not approved when this round was made, and the table above says so. It has been approved since, with shaft version B (Brandon, December 4, 2026, 1:42 PM Mountain Time). It stands in the line-up, and alone in BDBG15, in shaft version B.')])

# 7. the view tools' README (trickster_a_worker's own)
edit(V + '/tools/README.md', [
 ('## Changes to the tools (newest first). Read these if you started before the time given.\n\n',
  '## Changes to the tools (newest first). Read these if you started before the time given.\n\n'
  '- %s Dec 4: no tool changed. BD195 Eclipse staff is approved with shaft version B (Brandon, 1:42 PM: "Go with version B for the eclipse staff"; STATED by the lead) and was taken out of `fronts_not_approved.json`, which is now empty (2:00 PM). `landmarks.py`, `sheet.py`, `notes.py`, `profiles.py` and `outlines.py` were run again for BD195 at 2:00 to 2:01 PM, on the lead\'s order: the same rows, widths and gate (NOT PASSED, 1 line of 11), the labels "not approved" gone. `BD195/add_front_line.py`, which put the not-approved sentence on its sheet, was not run and is not to be run again. `sheets/make_sheets.py`: the Bardic list\'s entry for BD195 no longer says it waits for a choice. **Nothing to re-run.**\n' % T),
 ('## A front that is not approved yet\n\n', '## A front that is not approved yet\n\n- No weapon is on this list now. BD195 was on it until December 4, 2:00 PM; see the change of %s above. What follows is how the list works, should it be needed again.\n' % T)])

# 8. outlines README (written by sweetheart_a_worker and sweetheart_b_worker)
NOTE = ('**Note of December 4, 2026, %s Mountain Time, by trickster_a_worker on the lead\'s order.** BD195 Eclipse staff is approved with shaft version B (Brandon, 1:42 PM: "Go with version B for the eclipse staff"; STATED by the lead). '
        'Its entry left `fronts_not_approved.json`, and `profiles.py BD195` and `outlines.py BD195` were run again at 2:01 PM: the front\'s files are now named `front view`, the keys `front_not_approved*` are gone, and every number for BD195 came out as before (MEASURED: pieces, slivers, holes, thin slits, points, overlaps; `numbers.json` and `table.md` beside this page are from that run). '
        'The rest of this page was written while BD195\'s front was not approved and is left as written: where it says `front view (not approved)` or NOT APPROVED for BD195, the view is the same one and it is approved now. '
        '`thin_parts.json`, `thin_parts.md`, `slits/` and `slivers/` were not made again and still carry the old view name.\n\n' % T)
edit(V + '/outlines/README.md', [
 ('# Outlines of the 17 weapons, and of BD195 (front NOT APPROVED), as curves (SVG and JSON), for the Blender build\n\n', '# Outlines of the 17 weapons, and of BD195 (approved since December 4, 1:42 PM; see the note), as curves (SVG and JSON), for the Blender build\n\n' + NOTE),
 ('  Of that, BD195 (NOT APPROVED front):', '  Of that, BD195 (front not approved at that run):'),
 ("Run of 2:15 AM. BD195's front is NOT APPROVED.", "Run of 2:15 AM. BD195's front was not approved then."),
 ('## BD195 Eclipse staff: the front is NOT APPROVED (added Dec 4, 2026, 2:08 AM Mountain Time, by sweetheart_b_worker)\n\n',
  '## BD195 Eclipse staff: how its front was handled while it was not approved (added Dec 4, 2026, 2:08 AM Mountain Time, by sweetheart_b_worker)\n\nNo longer so: approved with version B on December 4, 1:42 PM; see the note at the top of this page. Left as written:\n\n'),
 ("- BD195's front is NOT APPROVED and can change with Brandon's pick; its curves, counts and table rows are of version B.", "- BD195's front was not approved when this was written. Brandon has since approved version B (December 4, 1:42 PM), which its curves, counts and table rows are of.")])

# 9. profiles README (sweetheart_b_worker's section)
edit(V + '/profiles/README.md', [('File names do not change. Today this is BD195 Eclipse staff only (version B; side view side_t9, gate NOT PASSED, STATED from lead/status.json).',
  'File names do not change. When this was written it was BD195 Eclipse staff only (version B; side view side_t9, gate NOT PASSED, STATED from lead/status.json). Since December 4, 2:00 PM no weapon is handled this way: BD195 was approved with version B at 1:42 PM and taken off the list, and `profiles.py BD195` run again at 2:01 PM wrote the usual files, every number in the CSV the same (MEASURED by trickster_a_worker; note added %s).' % T)])

# 10. the hi-res tools' README
edit(W + '/mw/hires/tools/README.md', [("## BD195 Eclipse staff, both versions (made ahead of Brandon's pick, not approved)\n\n",
  "## BD195 Eclipse staff, both versions (made ahead of Brandon's pick; B approved since, A not)\n\n- Status, December 4, 2026, %s Mountain Time (added by trickster_a_worker on the lead's order): Brandon chose version B at 1:42 PM (\"Go with version B for the eclipse staff\", STATED by the lead). Nothing was made again. In the build repo the files of `BD195B` now stand under the plain names in `references/build-aids/BD195/` (renamed, byte for byte; the notes, `measures.json` and the second look with their file names and head changed, no number), and those of `BD195A` stay in `references/build-aids/not-approved/BD195/`, not to be built from. On this machine `mw/hires/BD195A/out/` and `mw/hires/BD195B/out/` are as they were. The rest of this section is as written before he chose.\n" % T)])

# 11. the two notes kept under tools/hires/notes/ (copies of the maker's notes, old names)
HN = M + '/tools/hires/notes/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view at rendered resolution (%s) - notes.md'
edit(HN % 'shaft with invented marks', [("\nMade ahead of Brandon's pick. Not approved.\n", "\nMade ahead of Brandon's pick; not approved when these notes were written. Approved since: Brandon chose this version, B, on December 4, 2026, 1:42 PM Mountain Time (\"Go with version B for the eclipse staff\", STATED by the lead). This copy keeps the notes as the maker's tool wrote them, with the file names of that time; in the build repo the files stand under the plain names in `references/build-aids/BD195/`, and the notes there have a changed head. (This paragraph changed December 4, 2026, %s, by trickster_a_worker.)\n" % T)])
edit(HN % 'shaft as picked', [("\nMade ahead of Brandon's pick. Not approved.\n", "\nMade ahead of Brandon's pick. Not approved. Brandon chose the other version, B, on December 4, 2026, 1:42 PM Mountain Time (\"Go with version B for the eclipse staff\", STATED by the lead); this version, A, stays not approved and is kept in `references/build-aids/not-approved/BD195/` of the build repo, not to be built from. (The sentences from \"Brandon chose\" on were added December 4, 2026, %s, by trickster_a_worker.)\n" % T)])

# 12. the package tools' README (the lead's)
edit(W + '/mw/build_aids/TOOLS_README.md', [
 ('and keeps the Eclipse staff (BD195, shaft not chosen) apart in `not-approved/BD195/`.', 'and keeps the Eclipse staff (BD195, shaft not chosen when this was written; approved since, see the last section of this page) apart in `not-approved/BD195/`.'),
 ('\n## Not done yet\n', '\n## Not done yet\n\n(Written December 4, 4:19 AM. What changed when the Eclipse staff was approved is in the last section of this page.)\n')])
open(W + '/mw/build_aids/TOOLS_README.md', 'a').write('''
## December 4, 2026, %s Mountain Time: the Eclipse staff approved with shaft version B (added by trickster_a_worker on the lead's order)

- %s (STATED by the lead). Main repo commit `ba949fe` moved the version B picture to `references/approved/` (18 lines in its `MANIFEST.sha256`).
- `bd195_approved/` holds what brought the package to 18, run once each in this order (MEASURED):
  - `move.py`: in the build repo, the version B picture to `references/approved/` (18 of 18 checksums OK) and version B's 20 aids from `not-approved/BD195/` to `BD195/` with `git mv`, under the names the other 17 use; the files of the views put in again from the view tools' run of 2:00 to 2:01 PM on the approved picture.
  - `text.py`: the head, the file names and the sentences that said "not approved" in the high-resolution notes, `measures.json` and the second look of version B. No number changed; `measures.json` still gives its `code` as `BD195B`.
  - `index.py`: `index.json` (BD195 under `weapons`, shaped like the others; `not_approved.BD195` is version A only) and `MANIFEST.sha256` from the files on disk; it checks that the lines of the other 17 weapons did not change.
  - `readme.py`: the package README from 17 to 18 by exact replacements. Counts measured over the 17 before this are left as measured and the page says so.
  - `main_repo_text.py`: the words in this repo and in the tool sources that still said the staff was not approved.
- After it (MEASURED): 18 weapon folders, 368 files, 279.0 MB; `not-approved/BD195/` 11 files (version A's 10 and a README that says it is the version not chosen, kept, not to be built from); 381 lines in `MANIFEST.sha256`, `sha256sum -c` 381 OK. Build repo commit `75212c7`. Nothing was deleted from the package but the four view files that the tools wrote again (sheet, front polygons, the two check pictures); their earlier state is in the build repo's history.
- Not made again: the high-resolution picture, its two masks and its details sheet are the `BD195B` files renamed, byte for byte. The details sheet's own title still says "(shaft with invented marks)" and "final picture".
- **Do not run `collect.py`, `readme_aids.py` or `masters_readme.py` as they are.** They and `readme_extra.json` are kept here as they were when BD195 was not approved and were neither changed nor run for this. STATED from reading the code, not tried: `collect.py` rebuilds the weapon folders of the 17 codes in its list and writes BD195, both versions, under `not-approved/BD195/` again; `readme_aids.py` writes "17" and the not-approved section. They need BD195 in their lists before the package is packed again.
- Not checked by a second worker: this change. The independent checks named above were of the package of the 17 and of `not-approved/BD195/` as it was.
''' % (T, SAID))
print('appended mw/build_aids/TOOLS_README.md')

# 13. doccheck.py (trickster_a_worker's own): 18 approved weapons
edit(V + '/lead/doccheck/doccheck.py', [('N_APPROVED = 17\n', 'N_APPROVED = 18      # 17 until BD195 was approved with shaft version B, December 4, 2026, 1:42 PM\n'),
 ("m = re.search(r'^- (?:(\\d+) of the|(All)) 17 approved weapons', RT, re.M)", "m = re.search(r'^- (?:(\\d+) of the|(All)) %d approved weapons' % N_APPROVED, RT, re.M)")])
