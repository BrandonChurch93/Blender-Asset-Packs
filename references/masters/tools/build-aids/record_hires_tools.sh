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
find "$D" -name __pycache__ -prune -exec rm -rf {} \; 2>/dev/null || true
du -sh "$D"; find "$D" -type f | wc -l; find "$D" -type f -size +400k
