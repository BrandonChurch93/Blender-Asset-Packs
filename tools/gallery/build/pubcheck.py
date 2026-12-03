#!/usr/bin/env python3
"""Request every small and large picture of the gallery from a served copy and compare it, byte for byte (MD5),
with the file in fwp2/gallery. The address of the copy is read from the file named as the first argument,
so that a temporary preview address never ends up in this script.

  python3 pubcheck.py /tmp/pub_url.txt
"""
import os, sys, json, time, hashlib, threading
from concurrent.futures import ThreadPoolExecutor
import requests

GAL = "/home/user/workspace/fwp2/gallery"
base = open(sys.argv[1]).read().strip()
src = open(f"{GAL}/data.js", encoding="utf-8").read()
d = json.loads(src[len("window.GALLERY = "):].rstrip().rstrip(";"))
codes = [s["c"] for s in d["sheets"]]
jobs = [(k, c) for c in codes for k in ("t", "f")]
tl = threading.local()


def one(job):
    k, c = job
    if not hasattr(tl, "s"):
        tl.s = requests.Session()
    path = f"{k}/{c}.webp"
    t0 = time.time()
    try:
        r = tl.s.get(base + path, timeout=60)
        body = r.content
        local = open(f"{GAL}/{path}", "rb").read()
        return (path, r.status_code, r.headers.get("content-type", ""), len(body), len(local),
                hashlib.md5(body).hexdigest() == hashlib.md5(local).hexdigest(), round(time.time() - t0, 3), "")
    except Exception as e:  # noqa
        return (path, 0, "", 0, 0, False, round(time.time() - t0, 3), repr(e)[:160])


t0 = time.time()
with ThreadPoolExecutor(16) as ex:
    res = list(ex.map(one, jobs))
ok = [r for r in res if r[1] == 200 and r[2].startswith("image/webp") and r[5]]
bad = [r for r in res if r not in ok]
print(f"requested {len(res)} pictures ({sum(1 for r in res if r[0][0] == 't')} small, {sum(1 for r in res if r[0][0] == 'f')} large) in {time.time() - t0:.0f} s")
print(f"200 image/webp and identical to the local file: {len(ok)}")
print(f"bytes received: {sum(r[3] for r in res):,}; bytes in the local files: {sum(r[4] for r in res):,}")
print(f"slowest: {max(r[6] for r in res)} s; not ok: {len(bad)}")
for r in bad[:40]:
    print("  NOT OK", r)
