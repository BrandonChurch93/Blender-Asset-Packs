#!/bin/bash
# Lead: copy the record of the build-aid package (collector, README maker, the independent check with its reports and logs;
# no pictures) into the main repo clone. Run from anywhere; commits nothing.
set -e
S=/home/user/workspace/mw/build_aids
D=/home/user/workspace/wap2/references/masters/tools/build-aids
mkdir -p "$D/check"
cp $S/TOOLS_README.md "$D/README.md"
cp $S/collect.py $S/readme_aids.py $S/readme_extra.json $S/masters_readme.py $S/looks_closed_line.py $S/looks_means_line.py $S/record_hires_tools.sh $S/record_aids_tools.sh "$D/"
cp $S/check/*.py $S/check/*.md "$D/check/"
for f in $S/check/log*.txt $S/check/res_*.json; do [ -f "$f" ] && cp "$f" "$D/check/"; done
find "$D" -name __pycache__ -prune -exec rm -rf {} \; 2>/dev/null || true
du -sh "$D"; find "$D" -type f | wc -l; find "$D" -type f -size +400k
