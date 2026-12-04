#!/usr/bin/env python3
"""Lead: add each weapon's second look (and the lead's handling lines) to its published notes in the repo clone.
  python3 append_second.py all | CODE [CODE ...]     (no commit; the lead commits)"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import leadlib
codes = sys.argv[1:]
if codes == ['all']: codes = sorted(json.load(open(leadlib.V + '/lead/status.json')))
for c in codes: print(c, 'added' if leadlib.append_notes(c) else 'nothing to add')
