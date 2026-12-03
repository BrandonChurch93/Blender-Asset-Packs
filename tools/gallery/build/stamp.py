#!/usr/bin/env python3
"""Mark the four files that index.html loads with a short hash of their content.

  python3 stamp.py            # rewrites index.html next to the four files
  python3 stamp.py --check    # changes nothing; exits 1 if a mark is missing or out of date

The host that serves the published page tells browsers to keep style sheets and scripts for four hours, and to
fetch index.html anew every time. Without a mark, a browser that looked at the page less than four hours before
a new version went up would pair the new index.html with the older scripts and data it had kept. With a mark,
a changed file has a new address and is fetched again, and an unchanged file is still taken from the browser's
store. Run this after changing base.css, style.css, data.js or app.js, and before publishing.
"""
import os, re, sys, hashlib

GAL = os.environ.get("GALLERY_DIR", "/home/user/workspace/fwp2/gallery")
FILES = [("href", "base.css"), ("href", "style.css"), ("src", "data.js"), ("src", "app.js")]


def main():
    check = "--check" in sys.argv[1:]
    path = f"{GAL}/index.html"
    html = open(path, encoding="utf-8").read()
    out = html
    stale = []
    for attr, name in FILES:
        mark = hashlib.md5(open(f"{GAL}/{name}", "rb").read()).hexdigest()[:10]
        pat = re.compile(attr + r'="' + re.escape(name) + r'(\?v=[0-9a-f]+)?"')
        found = pat.findall(out)
        if len(found) != 1:
            print(f"PROBLEM: {name} is referenced {len(found)} times in index.html, expected once")
            sys.exit(1)
        want = f'{attr}="{name}?v={mark}"'
        if found[0] != f"?v={mark}":
            stale.append(name)
        out = pat.sub(want, out)
        print(f"{name}: {mark}")
    if check:
        print("marks up to date" if not stale else "PROBLEM: marks missing or out of date for " + ", ".join(stale))
        sys.exit(1 if stale else 0)
    if out != html:
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
        print("index.html rewritten for " + ", ".join(stale))
    else:
        print("index.html already up to date")


if __name__ == "__main__":
    main()
