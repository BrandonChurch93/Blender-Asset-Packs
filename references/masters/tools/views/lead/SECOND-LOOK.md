# Second look at the side views (and strict fronts)

For a worker who did NOT make the view. No picture calls. You change nothing: not the pictures, not the notes, not the tools, not git. You write one file per weapon and one message to the lead (`/root`, by `message_agent`).

## Why

The side views are build aids for the Blender build. The modeller will copy what they show. The worker who made a view named its faults in the notes; a second pair of eyes finds what the first missed. Brandon's rule for this pack: any mark that reads as real writing, a rune or a real emblem is named beside the picture. A made-up mark on a side view that reads as a real symbol must not slip into the build unnamed.

## Per weapon

Files, all read-only:
- approved front: `/home/user/workspace/wap2/references/approved/` (file name holds the code)
- the views: `/home/user/workspace/mw/views/<CODE>/out/` (side view PNG, for BD191 and TR94 also the strict front PNG, for BD201 a top view; the sheet JPG; the notes)
- the worker's own record: `/home/user/workspace/mw/views/<CODE>/findings.md`
- to look at full size: `python3 /home/user/workspace/mw/views/tools/look.py` (read its docstring first), or cut your own crops with a few lines of Python into `/home/user/workspace/mw/views/second/<CODE>/` and open them with `read`. Look at the whole side view in overlapping pieces at full size (100 %), top to bottom, each beside the same rows of the front.

Look for, in this order:
1. Marks. Anything in the side view or strict front that reads as real writing, letters, numbers, a rune, a religious, national, political or hate symbol, a company mark, or a real heraldic emblem (fleur-de-lis and the like). Say where (rows, columns), what it reads as, and whether the approved front has it too. If you are not sure what a mark is, say what it looks like and that you are not sure. Do not look things up on the web with a picture; words only.
2. Faults the notes do not name: a part added, lost, doubled, moved or changed in count or shape against the front; a flare, haze or speck on the ground; a hole in the weapon where ground shows and should not; a hard cut-out edge, a bitten part.
3. Statements in the notes that are wrong when you look (a count, a row, a "not shown" that is shown).
4. The do-not-mirror list: anything one-sided or wound that it leaves out.

Do not list again what the notes already say. Do not judge taste. Do not propose new takes.

## Write

`/home/user/workspace/mw/views/second/<CODE>/second_look.md`, at most about 25 lines, in this form:

```
# <CODE> <name>: second look
By <your agent name>, <date and time, Mountain Time, read from the clock: TZ=America/Boise date>.
Looked at: <which pictures, at what size, how many pieces>.

## Marks
- none found | <where, what it reads as, in the front too or only in the view>

## Not named in the notes
- none found | <fault, where (rows, columns), how you know (MEASURED or by eye)>

## Notes that are wrong
- none found | <the line, and what you see instead>

## Do-not-mirror list
- complete | <what is missing>

Verdict: notes complete | notes need the lines above
```

Labels as everywhere: MEASURED, by eye, UNKNOWN. Plain words.

## Report

One message to the lead when all your weapons are done: per weapon one line (verdict, and the marks if any), then the count of weapons and the minutes from the clock. If you find a mark that reads as a hate symbol or real writing, message the lead at once, before going on.
