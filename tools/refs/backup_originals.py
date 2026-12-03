#!/usr/bin/env python3
"""Safety copy of the original pictures into the DRAFT release, one plain tar part at a time.

It publishes nothing and deletes no original. It stops by itself if an upload fails twice, if free disk
falls under 150 MB, or if the release is no longer a draft.

Parts are built in memory (/dev/shm), not on the nearly full disk, so free disk does not move.

usage:  backup.py plan        # only print the plan
        backup.py run         # do (or continue) the backup
        backup.py manifest    # write MANIFEST.csv and PARTS.csv from what is safe so far
"""
import os, sys, re, io, json, time, hashlib, tarfile, subprocess, shutil, csv, datetime
from zoneinfo import ZoneInfo

REPO = "BrandonChurch93/Weapon-Asset-Pack2-Blender-"
TAG = "originals-backup"
REL = 468205933
BASE = "/home/user/workspace/fwp2"
OUT = os.path.join(BASE, "originals-backup")
TMP = "/dev/shm/ob"
MAX_PART = 285_000_000            # bytes: under 300 MB
MIN_FREE = 150 * 1024 * 1024      # never go on with less than this free on the disk
MT = ZoneInfo("America/Boise")
PIC = (".png", ".webp", ".jpg", ".jpeg")

# order asked for: round 5 first, then rounds 1 to 4, round 8, round 7; pictures that were never shown go last
GROUPS = [
    ("round-5", ["round-5/rawz"], "original"),
    ("round-1", ["round-1/raw"], "original"),
    ("round-2", ["round-2/raw"], "original"),
    ("round-3", ["round-3/raw"], "original"),
    ("round-4", ["round-4/raw"], "original"),
    ("round-8", ["round-8/raw", "round-8/raw2", "round-8/raw3"], "original"),
    ("round-7", ["round-7/raw"], "original"),
    ("extras", ["round-5/gen", "round-5/discard", "round-4/discarded"], "never shown"),
]


class Stop(Exception):
    pass


def now():
    return datetime.datetime.now(MT).strftime("%I:%M:%S %p MT")


def log(*a):
    print(now(), *a, flush=True)


def free_root():
    return shutil.disk_usage("/").free


def nat(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def gh(args, timeout=900):
    r = subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def release():
    rc, out, err = gh(["api", f"repos/{REPO}/releases/{REL}"])
    if rc != 0:
        raise Stop("cannot read the release: " + err.strip()[:200])
    return json.loads(out)


def assets():
    rc, out, err = gh(["api", "--paginate", f"repos/{REPO}/releases/{REL}/assets?per_page=100",
                       "--jq", ".[] | {id, name, size, state, digest}"])
    if rc != 0:
        raise Stop("cannot list the uploaded files: " + err.strip()[:200])
    return {a["name"]: a for a in (json.loads(l) for l in out.splitlines() if l.strip())}


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def plan():
    parts = []
    for group, dirs, kind in GROUPS:
        files = []
        for d in dirs:
            full = os.path.join(BASE, d)
            for n in sorted(os.listdir(full), key=nat):
                p = os.path.join(full, n)
                if os.path.isfile(p) and n.lower().endswith(PIC):
                    files.append((os.path.join(d, n), os.path.getsize(p)))
        cur, est, k = [], 1024, 0

        def close():
            nonlocal cur, est, k
            k += 1
            parts.append({"name": f"originals-{group}-part-{k:02d}.tar", "group": group, "kind": kind,
                          "files": cur, "est": est + 10240, "bytes": sum(s for _, s in cur)})
            cur, est = [], 1024

        for rel, size in files:
            e = 512 + ((size + 511) // 512) * 512
            if cur and est + e + 10240 > MAX_PART:
                close()
            cur.append((rel, size))
            est += e
        if cur:
            close()
    return parts


def build(part):
    path = os.path.join(TMP, part["name"])
    recs = []
    with tarfile.open(path, "w", format=tarfile.GNU_FORMAT) as tar:
        for rel, size in part["files"]:
            full = os.path.join(BASE, rel)
            with open(full, "rb") as f:
                data = f.read()
            if len(data) != size:
                raise Stop(rel + " changed size while it was being read")
            ti = tar.gettarinfo(full, arcname=rel)
            ti.uid = ti.gid = 0
            ti.uname = ti.gname = ""
            tar.addfile(ti, io.BytesIO(data))
            recs.append({"path": rel, "bytes": size, "sha256": hashlib.sha256(data).hexdigest()})
    # open the part again and check every picture inside it against what was read from the disk
    with tarfile.open(path, "r") as tar:
        members = tar.getmembers()
        if len(members) != len(recs):
            raise Stop(part["name"] + " does not hold every picture")
        for m, r in zip(members, recs):
            if m.name != r["path"] or hashlib.sha256(tar.extractfile(m).read()).hexdigest() != r["sha256"]:
                raise Stop(part["name"] + ": " + r["path"] + " does not match inside the part")
    return path, os.path.getsize(path), sha_file(path), recs


def roundtrip(asset_id, size, sha):
    """Download the uploaded part again and compare it byte for byte (by SHA-256)."""
    p = os.path.join(TMP, "roundtrip.bin")
    try:
        with open(p, "wb") as f:
            r = subprocess.run(["gh", "api", "-H", "Accept: application/octet-stream",
                                f"repos/{REPO}/releases/assets/{asset_id}"],
                               stdout=f, stderr=subprocess.PIPE, timeout=3600)
        return r.returncode == 0 and os.path.getsize(p) == size and sha_file(p) == sha
    finally:
        if os.path.exists(p):
            os.remove(p)


def send(path, name, size, sha, force_roundtrip):
    """Upload and check. Two tries at most."""
    for attempt in (1, 2):
        args = ["release", "upload", TAG, path, "--repo", REPO] + (["--clobber"] if attempt == 2 else [])
        t = time.time()
        try:
            rc, out, err = gh(args, timeout=3600)
        except subprocess.TimeoutExpired:
            rc, err = 1, "timed out after an hour"
        secs = time.time() - t
        why = None
        if rc != 0:
            why = "upload error: " + err.strip()[:300]
        else:
            a = assets().get(name)
            if not a or a["state"] != "uploaded":
                why = "the uploaded file is not listed as complete"
            elif a["size"] != size:
                why = f"uploaded size {a['size']} is not the local size {size}"
            elif a.get("digest") and a["digest"] != "sha256:" + sha:
                why = "the SHA-256 GitHub reports is not the local SHA-256"
            elif (force_roundtrip or not a.get("digest")) and not roundtrip(a["id"], size, sha):
                why = "the part downloaded again is not identical"
            else:
                return a, secs, attempt, bool(a.get("digest")), (force_roundtrip or not a.get("digest"))
        log(f"  try {attempt} failed: {why}")
        time.sleep(8)
    raise Stop("an upload failed twice: " + name)


def load_state():
    p = os.path.join(OUT, "state.json")
    return json.load(open(p)) if os.path.exists(p) else {"parts": {}}


def save_state(state):
    p = os.path.join(OUT, "state.json")
    with open(p + ".tmp", "w") as f:
        json.dump(state, f)
    os.replace(p + ".tmp", p)


def manifest(state=None, parts=None):
    state = state or load_state()
    parts = parts or plan()
    with open(os.path.join(OUT, "MANIFEST.csv"), "w", newline="") as f1, \
            open(os.path.join(OUT, "PARTS.csv"), "w", newline="") as f2:
        w1, w2 = csv.writer(f1, lineterminator="\n"), csv.writer(f2, lineterminator="\n")
        w1.writerow(["file", "bytes", "sha256", "part", "kind"])
        w2.writerow(["part", "bytes", "sha256", "pictures", "first", "last", "kind"])
        n = 0
        for part in parts:
            s = state["parts"].get(part["name"])
            if not s:
                continue
            for r in s["files"]:
                w1.writerow([r["path"], r["bytes"], r["sha256"], part["name"], part["kind"]])
                n += 1
            w2.writerow([part["name"], s["bytes"], s["sha256"], len(s["files"]),
                         os.path.basename(s["files"][0]["path"]), os.path.basename(s["files"][-1]["path"]),
                         part["kind"]])
    return n


def run():
    os.makedirs(TMP, exist_ok=True)
    state, parts = load_state(), plan()
    total = sum(p["bytes"] for p in parts)
    log(f"plan: {len(parts)} parts, {sum(len(p['files']) for p in parts)} pictures, {total / 1e6:.0f} MB; "
        f"free disk {free_root() >> 20} MB")
    have, sent, t0, first = assets(), 0, time.time(), True
    for i, part in enumerate(parts, 1):
        name = part["name"]
        if release().get("draft") is not True:
            raise Stop("the release is no longer a draft")
        s, a = state["parts"].get(name), have.get(name)
        if (s and a and a["state"] == "uploaded" and a["size"] == s["bytes"]
                and a.get("digest") in (None, "sha256:" + s["sha256"])
                and [f["path"] for f in s["files"]] == [r for r, _ in part["files"]]):
            log(f"[{i}/{len(parts)}] {name} already safe")
        else:
            if free_root() < MIN_FREE:
                raise Stop(f"free disk is {free_root() >> 20} MB, under 150 MB")
            if shutil.disk_usage(TMP).free < part["est"] + (64 << 20):
                raise Stop("not enough memory to build a part")
            path, size, sha, recs = build(part)
            try:
                a, secs, tries, digest, rt = send(path, name, size, sha, first)
            finally:
                if os.path.dirname(path) == TMP and os.path.basename(path).startswith("originals-"):
                    os.remove(path)          # only the temporary part
            first = False
            state["parts"][name] = {"bytes": size, "sha256": sha, "asset_id": a["id"], "files": recs,
                                    "at": now(), "tries": tries}
            save_state(state)
            sent += size
            log(f"[{i}/{len(parts)}] {name} safe: {len(recs)} pictures, {size / 1e6:.1f} MB, {size / 1e6 / secs:.1f} MB/s"
                f"{', second try' if tries == 2 else ''}; size ok, SHA-256 {'ok' if digest else 'not given by GitHub'}"
                f"{', downloaded again and identical' if rt else ''}; free disk {free_root() >> 20} MB; "
                f"{sent / 1e6:.0f} MB sent in {(time.time() - t0) / 60:.1f} min")
            if free_root() < MIN_FREE:
                raise Stop(f"free disk is {free_root() >> 20} MB, under 150 MB")
        group = [p for p in parts if p["group"] == part["group"]]
        if part is group[-1] and all(p["name"] in state["parts"] for p in group):
            log(f"MILESTONE {part['group']} safe: {sum(len(p['files']) for p in group)} pictures in {len(group)} "
                f"parts, {sum(state['parts'][p['name']]['bytes'] for p in group) / 1e6:.0f} MB; "
                f"free disk {free_root() >> 20} MB")
    n = manifest(state, parts)
    r = release()
    log(f"ALL DONE: {n} pictures in {len(parts)} parts listed in MANIFEST.csv; release draft={r.get('draft')}, "
        f"{len(r.get('assets', []))}+ files on it; free disk {free_root() >> 20} MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    try:
        if cmd == "plan":
            ps = plan()
            for p in ps:
                print(f"{p['name']:34s} {len(p['files']):4d} pictures {p['bytes'] / 1e6:7.1f} MB  "
                      f"{os.path.basename(p['files'][0][0])} .. {os.path.basename(p['files'][-1][0])}")
            print(f"{len(ps)} parts, {sum(len(p['files']) for p in ps)} pictures, "
                  f"{sum(p['bytes'] for p in ps) / 1e6:.0f} MB; biggest part {max(p['est'] for p in ps) / 1e6:.1f} MB")
        elif cmd == "manifest":
            print(manifest(), "pictures listed")
        elif cmd == "run":
            run()
    except Stop as e:
        log("STOPPED:", e)
        sys.exit(2)
