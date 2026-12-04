"""SW127 Prism scimitar: the approved picture is the delivered picture with recut blade A.

Outside the blade mask every pixel is the delivered picture's (mw/SW127, its takes).
Inside it the blade comes from mw/SW127A's joined picture (its own, closer sections: 810x1080 frame px
rendered at 1792x2400), cut in by recut-SW127/compose.py. The outline is the delivered picture's.
Both sets of takes are offered to the build; the agreement test decides which one is in the approved picture where.
"""
import os
import hires


def alpha_path():
    return os.path.join(hires.MW, "SW127", "final_alpha.png")


def sources():
    out = []
    for code, tag in (("SW127", "hilt and picture as delivered"), ("SW127A", "recut blade A")):
        for s in hires.sources(code):
            s["label"] = f"{code} {s['label']} ({tag})"
            out.append(s)
    return out
