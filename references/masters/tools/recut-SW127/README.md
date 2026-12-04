# Recut of the Prism scimitar blade: working scripts, as run

Not a tool to run again as it stands: these are the scripts and settings the Building chat used on December 3, 2026 to make recut blade A and B of S4 SW127 Prism scimitar, kept so the result can be checked. The paths inside them are the chat's own work folders. The picture work itself used the recipe in `../masters.py`; the picture model was `nano_banana_pro` only.

- `blademask.py`, `blade_mask.png`, `xb.json`: the mask of the blade crystal (737,496 px). Everything outside it is the delivered picture's own pixels.
- `guide.py`: draws the facet plan on the blade (42 cells for A, 170 for B, lightness only) that the model was asked to carry out in design take 3.
- `design_crop.json`, `fit.py`, `compose.py`: the 9:16 crop given to the model, fitting its answer back on the frame, cutting it in through the mask.
- `prompts.json`: the wording of all three design takes for A and B. `fidelity_wording.json`: the wording of the closer sections, old and new.
- `mendB.py`: the two hand mends inside B's blade named in the notes.
- `measure.py`, `measures.json`: the figures in the notes. `outputs.py`, `notes.py`, `grid.py`: the delivered files and sheets.

Notes with everything measured and every fault left: `../../Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar recut blade A and B - notes.md`.
