#!/usr/bin/env python3
"""Lead: a weapon's notes were written again (notes.py) and nothing else changed: copy only the notes into the repo clone and add the second look again.
  python3 renotes.py CODE [CODE ...]     (no commit; the lead commits)"""
import sys, os, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import leadlib
for c in sys.argv[1:]:
    src = glob.glob(f'{leadlib.V}/{c}/out/*and back views - notes.md'); assert len(src) == 1, (c, src)
    for old in glob.glob(f'{leadlib.R}/{c}/*and back views - notes.md'): os.remove(old)
    shutil.copy2(src[0], f'{leadlib.R}/{c}/' + os.path.basename(src[0]))
    print(c, 'notes copied | second look added:', leadlib.append_notes(c))
