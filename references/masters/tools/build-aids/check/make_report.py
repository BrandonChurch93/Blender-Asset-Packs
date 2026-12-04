import json, subprocess
def J(n, d=''): return json.load(open(d + 'res_%s.json' % n))
man = J('manifest')['results']; byt = J('bytes')['results']; fmt = J('format')['results']; mp = J('maskpic')['results']; mapp = J('mapping')['results']; ol = J('outline')['results']; ix = J('index')['results']
nar = J('narrow')['results']; clo = J('closed')['results']; cf = json.load(open('res_closed_frame.json')); ca = json.load(open('res_closed_vs_approved.json')); sc = json.load(open('res_scores.json')); bd = J('bd195')['results']
now = subprocess.run("TZ=America/Boise date '+%-I:%M %p'", shell=True, capture_output=True, text=True).stdout.strip()
T = []
T.append('| Weapon | Files (in manifest, sha right) | Copied files = source bytes | PNGs, format faults | Fronts: px breaking "mask 0 = exact ground" (approved / hi-res / closed) | Side, top, strict front: px more than 12 off where mask is 0; farthest from the mask; largest cluster | Hi-res mask reduced against approved mask: mean / largest / within 8 levels | Same rows and columns | Hi-res picture reduced against approved, mean inside mask | Axis: front, others (front minus other) | axis_hires = axis / 0.6 | Outline area minus mask px, per view | Index faults |')
T.append('|' + '---|' * 13)
for c in mapp:
    f = mp[c]; v2 = []
    for vk in ('strict_front', 'side', 'top'):
        if vk in f:
            lc = f[vk].get('largest_cluster', {}); v2.append('%s %s px; %.1f px; %s px' % (vk.replace('_', ' '), format(f[vk]['more_than_12_levels_off_where_mask_is_0'], ','), nar[c][vk]['farthest_px'], format(lc.get('px', lc.get('pixels', 0)), ',')))
    m = mapp[c]; ax = m['axis']; others = '; '.join('%s %s (%+.1f)' % (k.replace('_', ' '), ax[k], m['axis_front_minus_others'][k]) for k in ax if k != 'front')
    o = '; '.join('%s %+.1f px (%+.4f %%)' % (k.replace('_', ' '), x['area_minus_mask_px'], x['area_off_pct']) for k, x in ol[c].items())
    T.append('| %s | %d (yes, yes) | %d of %d | %d, %d | %d / %d / %d | %s | %.4f / %.1f / %.4f %% | %s | %.3f | %s, %s | %s | %s | %d |' % (
        c, man['per_weapon_files'][c], byt[c]['copied_same_bytes'], byt[c]['source_files'], len(fmt[c]), sum(len(x['bad']) for x in fmt[c].values()),
        f['front']['not_exact_ground_where_mask_is_0'], f['front_hires']['not_exact_ground_where_mask_is_0'], f['front_hires_closed']['not_exact_ground_where_closed_is_0'], '<br>'.join(v2),
        m['mask']['mean_abs_diff'], m['mask']['largest_diff'], m['mask']['share_within_8_levels_pct'], 'yes' if m['rows_cols_same'] else 'NO', m['picture']['mean_abs_diff_inside_mask'], ax['front'], others,
        'yes' if m['axis_hires_is_axis_over_0.6'] and m['axis_edge_rule_holds'] else 'NO', o, len(ix[c]['bad'])))
C = ['| Weapon | Closed mask lower than the hi-res mask beside it, hi-res px | of them: open at half cover, closed below | open above 0, closed 0 | Reduced 5 to 3 against the approved mask at half cover: removed frame px / added frame px / farthest added px | The notes say |', '|---|---|---|---|---|---|']
for c in clo:
    C.append('| %s | %s | %s | %d | %d / %s / %.2f | %s |' % (c, format(clo[c]['closed_lower_px'], ','), format(clo[c]['open_at_128_closed_below_128_px'], ','), clo[c]['open_above_0_closed_0_px'], ca[c]['removed_frame_px'], format(ca[c]['added_frame_px'], ','), ca[c]['added_farthest_px'], cf[c]['notes_say'].split(';')[0]))
S = ['| Weapon | Pair | As it is | Mirrored left-right | Mirrored top-bottom | Turned half | Best of moved 4 px |', '|---|---|---|---|---|---|---|']
for c in sc:
    for k, r in sc[c].items():
        S.append('| %s | %s | %.4f | %.4f | %.4f | %.4f | %.4f |' % (c, k.replace('_', ' '), r['as_it_is'], r['mirrored_left_right'], r['mirrored_top_bottom'], r['turned_half'], max(r[x] for x in r if x.startswith('moved'))))
body = open('report_body.md').read()
open('report.md', 'w').write(body.replace('{{TABLE}}', '\n'.join(T)).replace('{{CLOSED}}', '\n'.join(C)).replace('{{SCORES}}', '\n'.join(S)).replace('{{NOW}}', now))
print('written', now, len(T) - 2, 'rows')
