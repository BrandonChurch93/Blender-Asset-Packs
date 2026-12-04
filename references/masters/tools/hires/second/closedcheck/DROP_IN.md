# How closed.py drops into hires.py (proposal for hires_front_worker; I did not edit hires.py)

It replaces the block that starts at the comment "extra: the outline closed for tracing" (lines 746 to 777 when I read hires.py, file time 09:58 UTC Dec 4).

```python
    # extra: the outline closed for tracing = the plain hi-res mask, raised to 255 where a 2 px closing at half cover adds a pixel
    from closed import closed_from_plain                      # mw/hires/tools/closed.py
    plain_h = back(r["mask8"])                                # the plain mask EXACTLY as written to the file (after its own "raised from 0 to 1" step)
    ground_h = (H8 == G.astype(np.uint8)).all(axis=2)         # file orientation, like plain_h
    closed_h, cf = closed_from_plain(plain_h, ground=ground_h)   # gap=2, value=255, guard='cuts'; asserts the rule
    r["m"]["mask_rule"].update(closed_mask_px_raised_from_0_to_1=0,   # the closed mask has no such step of its own: it is the plain mask plus raised pixels
                               closed_mask_0_but_not_ground_px=cf["closed_0_but_not_ground_px"])
    p_closed = os.path.join(od, f"{stem} front view outline mask closed for tracing{tag} - {W_}x{H_}.png")
    wr(p_closed, closed_h)
    r["m"]["closed_mask"] = dict(file=os.path.basename(p_closed), **cf)
```

- The function must get the mask in the orientation and with the values of the PNG (BD201 is 6400x3600). It reads no file.
- `closed_0_but_not_ground_px` is the same number as the plain mask's (closed is 0 only where plain is 0); MEASURED 0 on all 19.
- The old keys `pinholes_before_after`, `specks_before_after`, `frame_px_added_at_half_level`, `frame_px_removed`, `iou_with_approved_outline` are counts at frame size and no longer describe this file. The notes line "The approved cut-out's edge is not clean ... (MEASURED on the approved outline)" uses the first two; if it stays, keep that small frame-size count under another key (for example `approved_outline_edge = dict(pinholes_6_or_under=..., specks_6_or_under=...)`), not inside `closed_mask`.

## The keys of facts (= measures.json "closed_mask", plus "file")

made_by, gap_px, raised_to, guard, size, level, deep_px,
px_lower_than_plain, px_raised, raised_values, raised_px_that_were_at_half_cover_already, raised_px_where_plain_was_0,
px_added_at_half_cover, px_removed_at_half_cover, nothing_removed (true only when the two counts before are 0),
places_raised, largest_places [{box, px}] (five), raised_px_in_clumps_wider_than_2, raised_clump_widest_px,
farthest_raised_from_plain_half_cover_px, real_openings_rule_holds,
holes {before, after,
  real_openings_before, real_openings_after, real_openings_lost, real_openings_split, real_openings_with_a_piece_cut_off_the_rim,
  real_openings_deep_px_raised, real_openings_px_before, real_openings_px_after, real_openings_not_touched, real_openings_smallest_share_kept,
  thin_holes_kept_by_the_rule [{box, px_before, px_after, deepest_px, holes_after}],
  slits_before, slits_after, slits_shut, slits_shut_in_part, slits_not_touched,
  slits_over_200_before, slits_over_200_shut_or_now_200_or_under, slits_over_200_list [{box, px_before, px_left, deepest_px, state}],
  small_slits_before, small_slits_shut, small_slits_shut_px, small_slits_shut_in_part, small_slits_shut_in_part_px_raised, small_slits_not_touched,
  pinholes_6_or_under_before, pinholes_6_or_under_after,
  new_from_bays_whose_mouth_was_shut, new_px_in_sum, new_largest_px, new_deeper_than_2, new_deeper_than_2_list [{box, px, deepest_px}], new_five_largest,
  real_openings_breaking_the_rule []},
pieces {before, after, joined, specks_6_or_under_before, specks_6_or_under_after, under_200_px_before, under_200_px_after, largest_px_before, largest_px_after},
raised_px_on_exact_ground, closed_0_but_not_ground_px, plain_0_but_not_ground_px,
px_the_plain_closing_would_raise, deep_px_put_back, real_openings_guarded, real_openings_guarded_px_put_back,
real_openings_guarded_list [{box, px, deepest_px, holes_it_would_have_become, px_put_back}],
bridges_put_back, bridges_put_back_px, largest_bridge_put_back_px, guard_rounds

Boxes are [x0, y0, x1, y1] in the file's pixels, x1 and y1 one past the last pixel.

## The sentence for the notes (cm = m["closed_mask"], h = cm["holes"], q = cm["pieces"])

```python
slits = "; ".join(f"box {s['box'][0]},{s['box'][1]}-{s['box'][2]},{s['box'][3]}: {s['px_before']} px, {s['px_left']} left" for s in h["slits_over_200_list"] if s["px_left"] <= 200) or "none"
thin = "; ".join(f"box {s['box'][0]},{s['box'][1]}-{s['box'][2]},{s['box'][3]}: {s['px_before']} px, {s['px_after']} after, deepest point {s['deepest_px']} px" for s in h["thin_holes_kept_by_the_rule"]) or "none"
newd = "; ".join(f"box {s['box'][0]},{s['box'][1]}-{s['box'][2]},{s['box'][3]}: {s['px']} px" for s in h["new_deeper_than_2_list"]) or "none"
f"- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: one-pixel gaps between parts of the same piece and thin slits just inside an edge, "
f"{h['slits_over_200_shut_or_now_200_or_under']} of them over 200 px ({slits}). No real opening is touched beyond its rim. "
f"MEASURED on the file: {cm['px_raised']:,} pixels raised in {cm['places_raised']:,} places, none lowered, none farther than {cm['farthest_raised_from_plain_half_cover_px']} px from the plain mask at half cover; "
f"real openings (holes deeper than 2.0 px) {h['real_openings_before']} before, {h['real_openings_after']} after, each still one hole ({cm['bridges_put_back']} bridges, {cm['bridges_put_back_px']} px, left open to keep them whole); "
f"slits {h['slits_before']:,} before, {h['slits_after']} after; new holes where the mouth of a bay was shut {h['new_from_bays_whose_mouth_was_shut']} ({h['new_px_in_sum']:,} px in sum; deeper than 2.0 px: {newd}); "
f"pieces {q['before']:,} before, {q['after']} after, {q['specks_6_or_under_after']} of them 6 px or under: drop pieces under 200 px when tracing ({q['under_200_px_after']} here), or use the outline curves. "
f"Thin holes kept by the rule: {thin}. "
f"{cm['raised_px_in_clumps_wider_than_2']} raised pixels lie in clumps wider than 2 px (widest {cm['raised_clump_widest_px']} px) where single mask pixels lie scattered on a soft edge. "
f"{cm['raised_px_on_exact_ground']} raised pixels lie on exact ground in the picture, so \"mask over 0 means weapon\" is not a rule of this file. The picture itself is not changed by it."
```

No "nothing removed" sentence is needed: `px_lower_than_plain` and `px_removed_at_half_cover` are 0 on all 19 (MEASURED on the files read back), and the sentence above says "none lowered" from the count.
