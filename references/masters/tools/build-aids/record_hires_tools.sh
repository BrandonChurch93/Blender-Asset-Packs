#!/bin/bash
# Lead: copy the record of the high-resolution fronts (tools, settings, looks; no pictures over 400 KB) into the main repo clone.
# Run from anywhere; commits nothing.
set -e
S=/home/user/workspace/mw/hires
D=/home/user/workspace/wap2/references/masters/tools/hires
mkdir -p "$D" "$D/second/tools" "$D/second/looks" "$D/proof" "$D/level2-pilot" "$D/notes"
cp $S/tools/*.py $S/tools/README.md "$D/"
cp $S/why_largest.json "$D/"
cp $S/second/LOOK.md "$D/second/"
cp $S/second/tools/*.py "$D/second/tools/"
for c in $(ls $S/second | grep -E '^[A-Z]{2}[0-9]+[AB]?$'); do [ -f "$S/second/$c/look.md" ] && cp "$S/second/$c/look.md" "$D/second/looks/$c look.md"; done
cp $S/proof/*.py $S/proof/picks.json "$D/proof/"
[ -f $S/proof/edges.md ] && cp $S/proof/edges.md $S/proof/edges.json "$D/proof/"
for f in notes.md calls.log estimate.json plates.json; do [ -f "$S/level2-pilot/$f" ] && cp "$S/level2-pilot/$f" "$D/level2-pilot/"; done
# per weapon: the notes and measures (small); the pictures themselves are in the build repo
for c in $(ls $S | grep -E '^[A-Z]{2}[0-9]+[AB]?$'); do
  for f in "$S/$c/out/"*notes.md; do [ -f "$f" ] && cp "$f" "$D/notes/"; done
  [ -f "$S/$c/out/measures.json" ] && cp "$S/$c/out/measures.json" "$D/notes/$c measures.json"
done
# the edge mend and the closed masks: the maker's records, the lead's own trials and counts, the two independent checks (scripts and tables, no pictures)
mkdir -p "$D/mend" "$D/lead" "$D/second/closedcheck" "$D/second/mendcheck"
for f in mend.json finish_dry.json finish_dry.log finish_written.json mask_mend_written.json ab_counts.json ab_counts.log ab_counts_table.md ab_counts_before_mend.json third_places.json sha_before_closed.json sha_after_closed.json sha_after_notes.json means_test.json means_written.json ab_counts_first_run.json final_prove.json closed_trial.log closed_written.log closed_report.txt measures_written.log notes_written.log; do [ -f "$S/$f" ] && cp "$S/$f" "$D/mend/"; done
cp $S/lead_try/*.py "$D/lead/"
for f in $S/lead_try/*_f.json $S/lead_try/mend_numbers.json $S/lead_try/pair_count.json $S/lead_try/hard_low.json $S/lead_try/*.txt $S/lead_try/*.log; do [ -f "$f" ] && cp "$f" "$D/lead/"; done
cp $S/second/closedcheck/*.md $S/second/closedcheck/*.py "$D/second/closedcheck/"
cp $S/second/mendcheck/*.py "$D/second/mendcheck/"; [ -f $S/second/mendcheck/README.md ] && cp $S/second/mendcheck/README.md "$D/second/mendcheck/"
for f in $S/second/mendcheck/results/*.json $S/second/mendcheck/results/*.md $S/second/mendcheck/results/*.txt; do [ -f "$f" ] && [ $(stat -c %s "$f") -lt 400000 ] && cp "$f" "$D/second/mendcheck/"; done
find "$D" -name __pycache__ -prune -exec rm -rf {} \; 2>/dev/null || true
du -sh "$D"; find "$D" -type f | wc -l; find "$D" -type f -size +400k
