# Bardic backgrounds, round 1: BDBG1 to BDBG8 and BDBG11 to BDBG18

December 4, 2026, 10:57 AM Mountain Time. Made by the Building chat on Brandon's word of December 4, 2026, 10:30 AM Mountain Time (in `../README.md`): the Bardic backgrounds so far are all built on music notes, and he asked for new options with more atmosphere.

These are options to pick from. They are not final pictures and none is approved. The code family BDBG is new, so that it cannot collide with the Generations chat's codes (its Bardic pictures run to BD235 and BDFX167).

## What is here

- 16 pictures at 2752x1536 (JPEG copies; the PNGs are on the Building chat's disk under `mw/bdbg/raw/`).
- Four sheets, two ideas on each: left the idea behind the whole set, right the same idea behind one weapon. Labels are drawn in code.
- `tools/`: `bases.py` (the starting pictures, made in code from the approved pictures), `prompts.py` and `prompts.json` (every prompt as sent), `make_sheets.py` (the sheets), and the line-up starting picture, reduced.

| Code | Idea | Behind | What is in the picture |
|---|---|---|---|
| BDBG1 | Cathedral light | The whole set | Three stained-glass windows in a dark nave. Shafts of gold light fall through incense haze onto the stage. |
| BDBG11 | Cathedral light | B3 BD197 Cathedral bell flail | The same nave. One broad shaft of light crosses behind the bell from the upper right; the windows are soft. |
| BDBG2 | Grand stage | The whole set | Crimson curtains, five warm spotlights, gold haze, drifting gold leaf and a row of footlights. |
| BDBG12 | Grand stage | B4 BD201 Lion's fanfare hand cannon | The same stage. The hand cannon floats level where the five spotlights meet. |
| BDBG3 | Sound rings | The whole set | Soft rings of gold light spread through mist from behind the bell, with fine sparks. The floor mirrors them. |
| BDBG13 | Sound rings | B2 BD191 Pride of lions hammer | Came back harder than the set version: bright, sharp hoops of light around the hammer, ripples in the floor. |
| BDBG4 | Aurora of song | The whole set | Five ribbons of light sweep across a starry sky with a faint aurora. Small notes and a treble clef ride the ribbons. |
| BDBG14 | Aurora of song | B6 BD140 Treble-clef great sword | The same ribbons, finer and wider, with small notes. Aurora and low mist behind the sword. |
| BDBG5 | Eclipse | The whole set | A black disc with a gold corona and rays hangs left of centre in a night sky. A large reflection lies in the floor. |
| BDBG15 | Eclipse | B1 BD195 Eclipse staff (not approved; shaft version B) | The staff's head sits inside the black disc. Long fine rays; the corona is mirrored in the floor. |
| BDBG6 | Great organ | The whole set | A wall of silver organ pipes between dark wood cases, lit warm from below, with haze above. |
| BDBG16 | Great organ | B2 BD191 Pride of lions hammer | Closer on the pipes: gold and silver ranks in wood casework, lit from below. |
| BDBG7 | Strings of light | The whole set | Vertical golden strings on a dark teal ground. Some are plucked and throw glints and sparks. |
| BDBG17 | Strings of light | B5 BD77 Harp great bow | The same strings behind the bow, which has strings of its own. |
| BDBG8 | Hall of candles | The whole set | Hundreds of candle flames float in warm dark, near and far, and mirror in the floor. |
| BDBG18 | Hall of candles | B3 BD197 Cathedral bell flail | A denser cloud of small flames behind the bell, a few candles close to the lens. |

## How they were made

- Picture model `nano_banana_pro`, 16:9, one take each. One call failed (BDBG14, a transport error) and was sent again once; that is the only repeat.
- Each picture starts from a picture made in code: the six Bardic weapons in slot order B1 to B6 on a dark stage for the set pictures, one weapon for the others. The prompt asks the model to keep the weapons and replace only the stage around them.
- B1 BD195 Eclipse staff was not approved when this round was made, and the table above says so. It has been approved since, with shaft version B (Brandon, December 4, 2026, 1:42 PM Mountain Time). It stands in the line-up, and alone in BDBG15, in shaft version B.
- The one-weapon pictures use different weapons because Brandon has not named the Bardic stand-out. BDBG13 and BDBG16 both use the hammer, BDBG11 and BDBG18 both the bell flail.
- BDBG13 came back with hard bright hoops where soft rings were asked for. It was kept as it came (one take). The set picture BDBG3 was made after it with the softer wording that is in `prompts.py`.

## Checked

MEASURED means looked at in this chat, at full size or in an enlarged crop.

- MEASURED: in all eight set pictures the six weapons are there, in slot order, and whole. In the eight one-weapon pictures the weapon is whole.
- MEASURED: the weapons are redrawn by the picture model. They are stand-ins, not the designs. At sheet size they match the starting pictures; the hammer's drum ornament and the hand cannon's clef, valves and lion were compared in crops and are the approved ones. In BDBG12 the hand cannon sits lower and is a little smaller than in its starting picture.
- MEASURED: the staff's shaft marks are redrawn differently in every picture and none is version B's. In BDBG2 the lowest mark reads as a capital A. In BDBG15 they are a curled mark, a crescent, three arcs under a dot and a plain diamond without legs.
- MEASURED: BDBG4 and BDBG14 carry music notes on the ribbons, BDBG4 also a treble clef at the lower left. The prompt asked for them. No other background has notes.
- MEASURED: the windows in BDBG1 are plain coloured panes under a rosette; one repeated pane reads as a goblet. No figure and no letter. In BDBG11 the windows are soft and nothing in them can be read.
- MEASURED: nothing is written on the curtains (BDBG2, BDBG12) or on the organ cases (BDBG6, BDBG16). In BDBG4 the ribbons pass behind the weapons. In BDBG8 no candle stands in front of a weapon.
- MEASURED: in BDBG5 the eclipse sits left of centre, above the hammer and the bell, with a large reflection in the floor.
- UNKNOWN: how any of these looks in motion, and how it would be made for the film. That is film planning, which is not open.
- STATED: music notes can be laid over any of these as a light layer if he wants them back.
