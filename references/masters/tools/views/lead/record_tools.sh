#!/bin/bash
# Lead: copy the views tools, settings and records (no pictures but the small-piece sheets) into the main repo clone.
#   bash record_tools.sh        (no commit; the lead commits)
set -e
V=/home/user/workspace/mw/views; T=/home/user/workspace/wap2/references/masters/tools/views
mkdir -p $T/lead/named $T/lead/doccheck $T/profiles $T/outlines/slivers $T/second $T/sheets $T/landmarks $T/prompts $T/BD195
cp $V/tools/*.py $V/tools/*.md $V/tools/*.json $T/
cp $V/fronts_not_approved.json $V/prompts.json $T/
rsync -a --delete $V/landmarks/ $T/landmarks/
rsync -a --delete $V/prompts/ $T/prompts/
cp $V/lead/*.py $V/lead/*.json $V/lead/*.md $V/lead/*.sh $T/lead/
rsync -a --delete $V/lead/named/ $T/lead/named/
cp $V/lead/doccheck/doccheck.py $V/lead/doccheck/report.md $V/lead/doccheck/findings.json $V/lead/doccheck/hand_read.md $T/lead/doccheck/
cp $V/profiles/profiles.py $V/profiles/README.md $T/profiles/
cp $V/outlines/*.py $V/outlines/README.md $T/outlines/
cp $V/outlines/out/numbers.json $V/outlines/out/table.md $V/outlines/out/thin_parts.json $V/outlines/out/thin_parts.md $T/outlines/
rsync -a --delete $V/outlines/out/slivers/ $T/outlines/slivers/
mkdir -p $T/outlines/slits; rsync -a --delete $V/outlines/out/slits/ $T/outlines/slits/
for d in $V/second/*/; do c=$(basename $d); [ -f $d/second_look.md ] && { mkdir -p $T/second/$c; cp $d/second_look.md $T/second/$c/; }; done
cp $V/sheets/make_sheets.py $T/sheets/
cp $V/BD195/findings.md $V/BD195/make_guide.py $V/BD195/add_front_line.py $T/BD195/ 2>/dev/null || true
find $T -name __pycache__ -prune -exec rm -rf {} \; 2>/dev/null || true
cd /home/user/workspace/wap2 && git status --short references/masters/tools/views | wc -l
