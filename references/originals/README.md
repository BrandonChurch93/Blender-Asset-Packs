# Safety copy of the original pictures, rounds 1 to 8

This folder holds two lists and this note. It holds no pictures.

The lists say where the lossless original of every reference picture from rounds 1 to 8 is kept:
in a private draft release of this repo called "Originals backup, draft, not published".
Nothing in it is a deliverable. It is there so that the originals survive if the working machine is lost.

## Who asked for it

Brandon did not ask for this. The 3d Asset Manager chat suggested it on December 3, 2026 at 11:55 AM
Mountain Time, and the maker chat made it on its own judgment between 11:58 AM and 12:15 PM.
It deletes nothing and publishes nothing, and one command removes it (see "How to remove it").

## What is in the draft release

| Group | Parts | Pictures | MB | Format | Part names |
|---|---:|---:|---:|---|---|
| Round 5 (also holds round 6) | 15 | 1,005 | 3,996.7 | lossless WebP | `originals-round-5-part-NN.tar` |
| Round 1 | 1 | 9 | 45.7 | PNG | `originals-round-1-part-NN.tar` |
| Round 2 | 1 | 11 | 55.1 | PNG | `originals-round-2-part-NN.tar` |
| Round 3 | 1 | 11 | 55.9 | PNG | `originals-round-3-part-NN.tar` |
| Round 4 | 2 | 81 | 393.9 | PNG | `originals-round-4-part-NN.tar` |
| Round 8 | 1 | 24 | 127.7 | PNG | `originals-round-8-part-NN.tar` |
| Round 7 | 18 | 981 | 5,052.6 | PNG | `originals-round-7-part-NN.tar` |
| Never shown (extras) | 2 | 80 | 411.2 | PNG | `originals-extras-part-NN.tar` |
| Total | 41 | 2,202 | 10,138.7 | | |

- 2,202 pictures: 2,122 originals that were shown and 80 that were never shown; 1,197 PNG and 1,005 WebP.
- 41 plain tar parts with no compression, 10,138,716,160 bytes together, the largest 284.4 MB.
  The pictures inside add up to 10,136,749,277 bytes; the rest is tar headers.
- Inside each part the paths are the same as in the working folder, for example
  `round-5/rawz/SW184.webp` or `round-7/raw/NC1.png`.
- Round 5 is lossless WebP. Every WebP was checked pixel for pixel against its PNG before the PNG was
  removed, so it opens to exactly the same picture. All other rounds are the PNG files as generated.
- The 80 never-shown pictures come from `round-5/gen` (15), `round-5/discard` (63) and `round-4/discarded` (2).
- The release also holds one small text file, `READ-ME-FIRST.txt`, with the same instructions as below.
- Round 9 is not in it.

## The two lists

- [`PARTS.csv`](PARTS.csv): one row per part: name, size in bytes, SHA-256, number of pictures,
  first and last picture, and whether the pictures were shown.
- [`MANIFEST.csv`](MANIFEST.csv): one row per picture: path, size in bytes, SHA-256, the part it is in,
  and whether it was shown.

## Checks (measured)

- After each upload the part on GitHub was compared with the local part by size and by SHA-256: 41 of 41 matched.
- After the last upload every original was read again from the working folder and compared with
  `MANIFEST.csv`: 0 missing, 0 changed.
- Checked again on December 3, 2026, 1:23 PM Mountain Time: the release is still a draft with no publish date, it holds
  42 files (41 parts and the read-me), all marked "uploaded", and all 41 sizes match `PARTS.csv`.
  Without a login the release address answers 404, so it is visible only to people who can write to this repo.
  There is no git tag called `originals-backup`; the name exists only on the draft.

## How to get the pictures back

```
gh release download originals-backup -R BrandonChurch93/Weapon-Asset-Pack2-Blender- -p 'originals-round-5-part-*.tar'
sha256sum originals-round-5-part-01.tar      # compare with PARTS.csv
tar -xf originals-round-5-part-01.tar        # gives round-5/rawz/...
```

Leave out `-p ...` to download every part (about 10.1 GB).

## How to remove it

```
gh release delete originals-backup -R BrandonChurch93/Weapon-Asset-Pack2-Blender- --yes
```

This removes only the safety copy. It touches no file in the repo and no file in the working folder.
Removing it is Brandon's call.

## Four test pictures with odd names

`XB1` to `XB4` in `originals-round-5-part-15.tar` are round 5 tests of two other picture models, kept for the record:

| Code | What it is | Model | Size |
|---|---|---|---|
| XB1 | Seraph scythe close-up | gpt_image_2_6_sunburst | 1053x1493 |
| XB2 | Seraph scythe close-up | seedream_5 | 1584x2816 |
| XB3 | Valve hand cannon | gpt_image_2_6_sunburst | 1672x941 |
| XB4 | Valve hand cannon | seedream_5 | 2816x1584 |

## How it was made

[`tools/refs/backup_originals.py`](../../tools/refs/backup_originals.py) built each part in memory, uploaded it to the draft,
checked it, and wrote the two lists. It stops by itself if an upload fails twice, if free disk falls under
150 MB, or if the release is no longer a draft.
