"""Draw the diagrams of the steps and the tests in How MC+LNN Works.

    python3 method.py

Reads method-data.json, which method-data.ts writes from the Utah Sample Data with the app's own code.

  mclnn-neighbors.png   a well, a neighbor 26 km away with the same rise, and a well 1.4 km away without it
  mclnn-table.png       the table of the neighbors before and after matrix completion
  mclnn-learn.png       step 3: the neighbors and the well, with the months when the well was read marked
  mclnn-fill.png        step 4: the same with the gap marked, and filled
  mclnn-network.png     from the neighbors' records through the reservoirs to the rule, fitted to the well's readings
  mclnn-beyond.png      the well before its first reading: the estimate, its average with the reading, and the repeated level
  mclnn-sixths.png      the first test: a sixth of the readings left out in each of six rounds
  mclnn-hidden.png      the second test: five years of a well's readings hidden, with the estimate and the PCHIP curve
"""
import json
import math
from datetime import date
from pathlib import Path

import numpy as np
from shapely.geometry import shape

from diagrams import C, FONT, Projection, line, path, save, svg_doc, text
from imputation import BAND, arrow

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / 'method-data.json').read_text())
UTAH = HERE.parents[2] / 'aquiferx' / 'public' / 'data' / 'utah'
MONTHS = np.array([int(m[:4]) + (int(m[5:]) - 1) / 12 for m in D['months']])


def year(day):
    d = date.fromisoformat(day)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


def dot(x, y, col, r=4.5, hollow=False):
    c = C.get(col, col)
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"white" if hollow else c}" stroke="{c if hollow else "white"}" '
            f'stroke-width="{1.8 if hollow else 1.1 if r > 3 else .4}"/>')


def km(a, b):
    return math.hypot((a['lat'] - b['lat']) * 111.2, (a['lng'] - b['lng']) * 111.2 * math.cos(math.radians(a['lat'])))


def spark(box, t, v, col, w=1.8, lim=None, t0=1950, t1=2026):
    """A small line without axes in box (x, y, w, h)."""
    x, y, bw, bh = box
    t, v = np.asarray(t, float), np.asarray(v, float)
    k = (t >= t0) & (t <= t1)
    lo, hi = lim or (np.nanmin(v[k]), np.nanmax(v[k]))
    X, Y = x + (t[k] - t0) / (t1 - t0) * bw, y + bh - (v[k] - lo) / (hi - lo) * bh
    return path('M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in zip(X, Y)), col, w)


def neighbors():
    W, H = 940, 500
    well, far, near = D['well'], D['far'], D['near']
    outline = shape(next(f for f in json.loads((UTAH / 'aquifers.geojson').read_text())['features']
                         if str(f['properties'].get('aquifer_id')) == '3')['geometry'])
    box = (14, 40, 330, 410)
    m = Projection(outline.bounds, box)
    b = [text(box[0] + box[2] / 2, 24, 'The wells of the aquifer', size=16, anchor='middle', weight='bold', fill='navy'),
         path(m.d(outline), 'gray', 1.4, fill='sky')]
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#a0aec0"/>' for x, y in (m(*p) for p in D['matrixWells'])]
    b += [dot(*m(*p), 'teal', 4.6) for p in D['neighbors']]
    for one, col in ((far, 'teal'), (near, 'orange'), (well, 'navy')):
        b.append(dot(*m(one['lng'], one['lat']), col, 5.2))
    for one, letter, dx, anchor in ((well, 'A', -12, 'end'), (far, 'B', 12, 'start'), (near, 'C', 12, 'start')):
        x, y = m(one['lng'], one['lat'])
        b.append(f'<text x="{x + dx:.1f}" y="{y + 5.5:.1f}" font-family="{FONT}" font-size="16" font-weight="bold" text-anchor="{anchor}" '
                 f'fill="black" stroke="white" stroke-width="3.5" paint-order="stroke">{letter}</text>')
    lx, ly = 40, H - 14
    b += [dot(lx, ly - 4, 'teal', 4.6), text(lx + 11, ly, "Neighbors of well A", size=13),
          f'<circle cx="{lx + 165}" cy="{ly - 4}" r="2.4" fill="#a0aec0"/>', text(lx + 175, ly, 'Other wells', size=13)]
    L, w, h, x0, x1 = 440, 480, 92, 1950, 2026
    for k, (one, col, name) in enumerate(((well, 'navy', 'Well A'), (far, 'teal', f'Well B, a neighbor, {km(well, far):.0f} km away'),
                                         (near, 'orange', f'Well C, not a neighbor, {km(well, near):.1f} km away'))):
        top = 40 + k * 148
        r = [(year(t), v) for t, v in one['readings']]
        r = [(t, v) for t, v in r if x0 <= t <= x1]
        v = [q for _, q in r]
        step = 20 if max(v) - min(v) > 30 else 10 if max(v) - min(v) > 12 else 4
        lo, hi = step * math.floor(min(v) / step), step * math.ceil(max(v) / step)
        X = lambda t: L + (t - x0) / (x1 - x0) * w
        Y = lambda q: top + h - (q - lo) / (hi - lo) * h
        b.append(text(L, top - 16, name, size=15, weight='bold', fill='navy'))
        for q in range(lo, hi + 1, step):
            b += [line(L, Y(q), L + w, Y(q), 'lightgray', 1), text(L - 8, Y(q) + 4, f'{q:,}', size=11.5, anchor='end', fill='gray')]
        b.append(line(L, top + h, L + w, top + h, 'gray', 1))
        for t in range(x0, x1, 10):
            b += [line(X(t), top + h, X(t), top + h + 4, 'gray', 1), text(X(t), top + h + 17, t, size=11.5, anchor='middle', fill='gray')]
        b += [dot(X(t), Y(q), col, 3.4) for t, q in r]
        print(name, one['name'], 'first', r[0], 'last', r[-1], 'range', min(v), max(v))
    b.append(f'<text transform="translate({L - 58} 234) rotate(-90)" font-family="{FONT}" font-size="12" text-anchor="middle" '
             f'fill="{C["gray"]}">Water table elevation (ft)</text>')
    save('mclnn-neighbors', svg_doc(W, H, '\n'.join(b), 'Well A rises about 50 ft from 1953 to 2020. Well B, 26 km away, rises too and is a neighbor. Well C, 1.4 km away, does not'))


LIGHT, DARK = np.array([207, 227, 245.]), np.array([23, 62, 117.])


def shade(v, lo, hi):
    return 'rgb(%d,%d,%d)' % tuple(np.round(LIGHT + (DARK - LIGHT) * np.clip((v - lo) / (hi - lo), 0, 1)))


def table():
    W, H, top, w, rh = 940, 372, 62, 400, 16
    y0, y1 = 1950, 2025
    first = int(D['months'][0][:4])
    b = []
    for x, key, name in ((44, 'before', 'Before'), (508, 'after', 'After matrix completion')):
        cw = w / (y1 - y0 + 1)
        b.append(text(x + w / 2, 24, name, size=16, anchor='middle', weight='bold', fill='navy'))
        for r, row in enumerate(D[key]):
            seen = [q for q in D['before'][r][y0 - first:y1 - first + 1] if q is not None]
            lo, hi = np.percentile(seen, [3, 97])
            for c, v in enumerate(row[y0 - first:y1 - first + 1]):
                if v is not None:
                    b.append(f'<rect x="{x + c * cw:.2f}" y="{top + r * rh}" width="{cw + .25:.2f}" height="{rh - 2}" fill="{shade(v, lo, hi)}"/>')
            b.append(f'<rect x="{x}" y="{top + r * rh}" width="{w}" height="{rh - 2}" fill="none" stroke="#cbd5e1" stroke-width="0.8"/>')
        for t in range(y0, y1, 10):
            b.append(text(x + (t - y0) * cw, top - 9, t, size=11.5, anchor='middle', fill='gray'))
    n = len(D['before'])
    mid = top + n * rh / 2
    b.append(f'<text transform="translate(28 {mid:.0f}) rotate(-90)" font-family="{FONT}" font-size="13" text-anchor="middle" fill="{C["gray"]}">One row for each neighbor</text>')
    b += arrow(456, mid, 494, mid)
    ly = H - 20
    b.append(f'<defs><linearGradient id="level"><stop offset="0" stop-color="{shade(0, 0, 1)}"/><stop offset="1" stop-color="{shade(1, 0, 1)}"/></linearGradient></defs>')
    b += [text(262, ly, 'Low for the well', size=13, anchor='end'), f'<rect x="272" y="{ly - 11}" width="150" height="13" fill="url(#level)"/>',
          text(432, ly, 'High for the well', size=13), f'<rect x="590" y="{ly - 11}" width="26" height="13" fill="white" stroke="#a0aec0" stroke-width="1"/>',
          text(624, ly, 'No level', size=13)]
    save('mclnn-table', svg_doc(W, H, '\n'.join(b), "The table of the 15 neighbors, one row each, with empty cells where they weren't read, and the same table with every cell filled"))


def network():
    W, H, top, bottom = 940, 372, 44, 356
    b = []
    cols = ((14, 240, 'What goes in'), (320, 270, 'The network'), (656, 270, 'The rule'))
    for x, w, name in cols:
        b.append(text(x + w / 2, 24, name, size=16, anchor='middle', weight='bold', fill='navy'))
    panel = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{C["sky"]}" stroke="{C["lightgray"]}" stroke-width="1.2"/>'
    mid = (top + bottom) / 2
    # In: three of the neighbors, the season, the trend
    x, w = cols[0][:2]
    b += [panel(x, top, w, bottom - top), text(x + 12, top + 22, "Neighbors' records", size=13)]
    for k, v in enumerate(D['inputs']):
        b.append(spark((x + 12, top + 32 + k * 46, w - 24, 36), MONTHS, v, 'teal', 1.6))
    b += [text(x + 12, top + 196, 'Season', size=13), text(x + 12, top + 256, 'Steady trend', size=13)]
    t = np.linspace(0, 8, 400)
    b.append(path('M' + ' L'.join(f'{x + 12 + q / 8 * (w - 24):.1f},{top + 216 - 10 * math.sin(2 * math.pi * q):.1f}' for q in t), 'gray', 1.6))
    b.append(line(x + 12, top + 292, x + w - 12, top + 268, 'gray', 1.8))
    # The reservoirs
    x, w = cols[1][:2]
    h = (bottom - top - 24) / 3
    for k, (v, name) in enumerate(zip(D['states'], ('Remembers a few months', 'Remembers about a year', 'Remembers several years'))):
        y = top + k * (h + 12)
        b += [panel(x, y, w, h), text(x + 12, y + 21, name, size=13), spark((x + 12, y + 32, w - 24, h - 44), MONTHS, v, 'purple', 1.5)]
        b += arrow(cols[0][0] + cols[0][1] + 6, y + h / 2, x - 6, y + h / 2) + arrow(x + w + 6, y + h / 2, cols[2][0] - 6, y + h / 2)
    # The rule, fitted to the readings: its line only in the years with readings
    r = [(year(t), v) for t, v in D['well']['readings']]
    lo, hi = min(v for _, v in r) - 2, max(v for _, v in r) + 2
    x, w = cols[2][:2]
    box = (x + 18, top + 88, w - 36, 160)
    sx = lambda t: box[0] + (t - 1950) / 76 * box[2]
    b += [panel(x, top, w, bottom - top), text(x + w / 2, top + 30, "Turns the network's output into", size=13, anchor='middle'),
          text(x + w / 2, top + 48, "levels that follow the well's readings", size=13, anchor='middle')]
    spans = ((r[0][0], GAP[0]), (GAP[1], r[-1][0]))
    b += [f'<rect x="{sx(s) - 4:.1f}" y="{box[1] - 14}" width="{sx(e) - sx(s) + 8:.1f}" height="{box[3] + 28}" rx="3" fill="{BAND}"/>' for s, e in spans]
    b += [spark((sx(s), box[1], sx(e) - sx(s), box[3]), MONTHS, D['estimate'], 'blue', 2, (lo, hi), s, e) for s, e in spans]
    b += [dot(sx(t), box[1] + box[3] - (v - lo) / (hi - lo) * box[3], 'navy', 2.4) for t, v in r]
    y = bottom - 16
    b += [dot(x + 34, y - 4, 'navy', 3.6), text(x + 44, y, 'Readings', size=12), line(x + 124, y - 4, x + 146, y - 4, 'blue', 2.4), text(x + 153, y, 'Level from the rule', size=12)]
    save('mclnn-network', svg_doc(W, H, '\n'.join(b), "The neighbors' records, the season and a steady trend go into reservoirs with short and long memories, and the rule turns their output into levels that follow the well's readings"))


def step(name, fill, title):
    """Steps 3 and 4 in the same layout: three neighbors above, the well below, and the months the step works with marked."""
    W, H, L, R, T, B = 940, 430, 78, 24, 218, 384
    x0, x1, lo, hi = 1950, 2026, 4180, 4240
    r = [(year(t), v) for t, v in D['well']['readings']]
    ga, gb = GAP
    X = lambda t: L + (t - x0) / (x1 - x0) * (W - L - R)
    Y = lambda v: B - (v - lo) / (hi - lo) * (B - T)
    b = []
    spans = ((ga, gb, ('Well A was not read:', 'use the rule')),) if fill else (
        (r[0][0] - .6, ga, ('Well A was read:', 'learn the rule')), (gb, r[-1][0] + .6, ('Well A was read:', 'learn the rule')))
    for s, e, label in spans:
        b.append(f'<rect x="{X(s):.1f}" y="44" width="{X(e) - X(s):.1f}" height="{B - 44}" fill="{BAND}"/>')
        b += [text((X(s) + X(e)) / 2, 18 + 17 * k, q, size=13, anchor='middle', weight='bold' if k else 'normal', fill='navy') for k, q in enumerate(label)]
        m = (X(s) + X(e)) / 2
        b += arrow(m, 176, m, 206, 'navy') + ([] if fill else arrow(m, 206, m, 176, 'navy'))
    for k, v in enumerate(D['inputs']):
        b.append(spark((L, 54 + k * 40, W - L - R, 30), MONTHS, v, 'teal', 1.8))
    b += [text(L - 8, 108, 'Neighbors', size=13, anchor='end', fill='teal'), text(L - 8, 124, '(3 of 15)', size=12, anchor='end', fill='gray'),
          text(L + 4, T - 6, 'Well A', size=13, weight='bold', fill='navy')]
    for v in range(lo, hi + 1, 20):
        b += [line(L, Y(v), W - R, Y(v), '#c3cfdd', .8), text(L - 8, Y(v) + 4, f'{v:,} ft', size=12, anchor='end', fill='gray')]
    b.append(line(L, B, W - R, B, 'gray', 1))
    for t in range(x0, x1, 10):
        b += [line(X(t), B, X(t), B + 5, 'gray', 1), text(X(t), B + 20, t, size=12, anchor='middle', fill='gray')]
    if fill:
        k = (MONTHS >= ga) & (MONTHS <= gb)
        b.append(path('M' + ' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in zip(MONTHS[k], np.array(D['estimate'])[k])), 'blue', 2.4))
    b += [dot(X(t), Y(v), 'navy', 4) for t, v in r]
    save(name, svg_doc(W, H, '\n'.join(b), title))


def beyond():
    W, H, L, R, T, B = 940, 400, 78, 24, 104, 350
    x0, x1, lo, hi = 1942, 1962, 4180, 4210
    m = json.loads((UTAH / 'east_shore_area' / 'model_wte_mc_lnn.json').read_text())['data']['410523112053301']
    y, mo = int(m['start'][:4]), int(m['start'][5:7])
    t = np.array([y + (mo - 1 + i) / 12 for i in range(len(m['values']))])
    r = [(year(d), v) for d, v in D['well']['readings'] if year(d) <= x1]
    t0, v0 = r[0]
    first = m['test'][0][0]
    est = [i for i in range(first) if m['source'][i] == 'm']
    held = [i for i in range(first) if m['source'][i] == 'h']
    assert held == list(range(len(held))) and est == list(range(len(held), first))
    X = lambda q: L + (q - x0) / (x1 - x0) * (W - L - R)
    Y = lambda v: B - (v - lo) / (hi - lo) * (B - T)
    a, b_, c = t[held[0]], t[est[0]], t0
    b = [f'<rect x="{X(b_):.1f}" y="{T}" width="{X(c) - X(b_):.1f}" height="{B - T}" fill="{BAND}"/>',
         f'<rect x="{X(a):.1f}" y="{T}" width="{X(b_) - X(a):.1f}" height="{B - T}" fill="#fbe3d0"/>',
         text((X(b_) + X(c)) / 2, T - 28, 'Enough neighbors have data:', size=13, anchor='middle', fill='navy'),
         text((X(b_) + X(c)) / 2, T - 11, 'use the average', size=13, anchor='middle', weight='bold', fill='navy'),
         text(X(b_) - 6, T - 28, 'Too few neighbors:', size=13, anchor='end', fill='navy'), text(X(b_) - 6, T - 11, 'repeat the level', size=13, anchor='end', weight='bold', fill='navy')]
    for v in range(lo, hi + 1, 10):
        b += [line(L, Y(v), W - R, Y(v), '#c3cfdd', .8), text(L - 8, Y(v) + 4, f'{v:,}', size=12, anchor='end', fill='gray')]
    b.append(line(L, B, W - R, B, 'gray', 1))
    for q in range(x0, x1 + 1, 2):
        b += [line(X(q), B, X(q), B + 5, 'gray', 1), text(X(q), B + 20, q, size=12, anchor='middle', fill='gray')]
    pts = lambda idx, v: 'M' + ' L'.join(f'{X(t[i]):.1f},{Y(v[i]):.1f}' for i in idx)
    b += [line(X(b_), Y(v0), X(c), Y(v0), 'darkgray', 1.6, '2 5'), path(pts(est, m['model']), 'blue', 1.6, dash='6 4'), path(pts(est, m['values']), 'blue', 3),
          path(pts(held, m['values']), 'orange', 3)]
    b += [dot(X(q), Y(v), 'navy', 4.2) for q, v in r]
    ly = 22
    b += [dot(L + 6, ly, 'navy', 4.5), text(L + 17, ly + 4, 'Readings', size=13), line(L + 98, ly, L + 128, ly, 'darkgray', 1.6, '2 5'), text(L + 136, ly + 4, 'First reading', size=13),
          line(L + 238, ly, L + 268, ly, 'blue', 1.6, '6 4'), text(L + 276, ly + 4, 'MC+LNN estimate', size=13), line(L + 406, ly, L + 436, ly, 'blue', 3.2),
          text(L + 444, ly + 4, 'Average of the two', size=13), line(L + 582, ly, L + 612, ly, 'orange', 3.2), text(L + 620, ly + 4, 'Repeated level', size=13)]
    b.append(f'<text transform="translate(20 {(T + B) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" text-anchor="middle" fill="{C["gray"]}">Water table elevation (ft)</text>')
    save('mclnn-beyond', svg_doc(W, H, '\n'.join(b), "Well A before its first reading in 1953: the average of the MC+LNN estimate and the first reading back to 1944, and one level repeated back to 1943"))
    print('first reading', round(t0, 2), v0, 'average from', round(b_, 2), 'held from', round(a, 2), 'at', m['values'][held[0]], 'estimate', round(min(m['model'][i] for i in est), 1), round(max(m['model'][i] for i in est), 1))


def slope():
    """How much well A rises when well B rises 1 ft, from the months when both were read."""
    mean = lambda one: {m: np.mean([v for t, v in one['readings'] if t[:7] == m]) for m in {t[:7] for t, _ in one['readings']}}
    a, f = mean(D['well']), mean(D['far'])
    both = sorted(set(a) & set(f))
    p, q = np.array([f[m] for m in both]), np.array([a[m] for m in both])
    print('months with both', len(both), 'well A per ft of well B', round(float(np.polyfit(p, q, 1)[0]), 2), 'r', round(float(np.corrcoef(p, q)[0, 1]), 3))


TIMES = [year(t) for t, _ in D['well']['readings']]
GAP = max(zip(TIMES, TIMES[1:]), key=lambda g: g[1] - g[0])     # the well's longest gap


def sixths():
    W, H, L, R, x0, x1 = 940, 268, 104, 24, 1960, 2027
    e = D['even']
    t = [year(d) for d, _ in e['readings']]
    X = lambda q: L + (q - x0) / (x1 - x0) * (W - L - R)
    b = [dot(L + 6, 18, 'navy', 4.8), text(L + 19, 23, 'Reading the app uses', size=13),
         dot(L + 200, 18, 'orange', 4.8, True), text(L + 213, 23, 'Reading left out, then estimated', size=13)]
    for k in range(6):
        y = 54 + k * 28
        b += [text(L - 14, y + 5, f'Round {k + 1}', size=13, anchor='end', weight='bold', fill='navy'), line(X(x0), y, X(x1), y, 'lightgray', 1)]
        b += [dot(X(q), y, 'orange' if g == k else 'navy', 4.4, g == k) for q, g in zip(t, e['block'])]
    y = 222
    b.append(line(X(x0), y, X(x1), y, 'gray', 1))
    for q in range(x0, x1, 10):
        b += [line(X(q), y, X(q), y + 5, 'gray', 1), text(X(q), y + 20, q, size=12, anchor='middle', fill='gray')]
    save('mclnn-sixths', svg_doc(W, H, '\n'.join(b), 'Six rounds on one well: in each round, a different sixth of its readings is left out and estimated from the rest'))
    print('sixths', e['name'], len(t), 'readings')


def hidden():
    W, H, L, R, T, B = 940, 400, 78, 24, 84, 350
    x0, x1, lo, hi = 2000, 2027, 5285, 5310
    c = D['checked']
    kept, hid, est, cur = ([(year(d), v) for d, v in c[k] if x0 <= year(d) <= x1] for k in ('kept', 'hidden', 'estimate', 'pchip'))
    X = lambda q: L + (q - x0) / (x1 - x0) * (W - L - R)
    Y = lambda v: B - (v - lo) / (hi - lo) * (B - T)
    a, z = max(q for q, _ in kept if q < hid[0][0]), min(q for q, _ in kept if q > hid[-1][0])     # the readings around the hidden ones
    b = [f'<rect x="{X(a):.1f}" y="{T}" width="{X(z) - X(a):.1f}" height="{B - T}" fill="{BAND}"/>',
         text((X(a) + X(z)) / 2, T - 10, '2011 to 2015 hidden', size=13, anchor='middle', weight='bold', fill='navy')]
    for v in range(lo, hi + 1, 5):
        b += [line(L, Y(v), W - R, Y(v), '#c3cfdd', .8), text(L - 8, Y(v) + 4, f'{v:,}', size=12, anchor='end', fill='gray')]
    b.append(line(L, B, W - R, B, 'gray', 1))
    for q in range(x0, x1 + 1, 5):
        b += [line(X(q), B, X(q), B + 5, 'gray', 1), text(X(q), B + 20, q, size=12, anchor='middle', fill='gray')]
    pts = lambda s: 'M' + ' L'.join(f'{X(q):.1f},{Y(v):.1f}' for q, v in s)
    for line_, col in ((cur, 'orange'), (est, 'blue')):      # dashed outside the hidden years
        inside = [p for p in line_ if a <= p[0] <= z]
        for part in ([p for p in line_ if p[0] <= inside[0][0]], [p for p in line_ if p[0] >= inside[-1][0]]):
            b.append(path(pts(part), col, 1.4, dash='5 4'))
    b += [path(pts([p for p in s if a <= p[0] <= z]), col, 2.8) for s, col in ((cur, 'orange'), (est, 'blue'))]
    b += [dot(X(q), Y(v), 'navy', 4.6, True) for q, v in hid] + [dot(X(q), Y(v), 'navy', 4.4) for q, v in kept]
    b += [dot(L + 6, 22, 'navy', 4.5), text(L + 18, 26, 'Readings', size=13), dot(L + 106, 22, 'navy', 4.8, True), text(L + 118, 26, 'Hidden readings', size=13),
          line(L + 252, 22, L + 282, 22, 'blue', 3), text(L + 290, 26, 'MC+LNN estimate', size=13), line(L + 428, 22, L + 458, 22, 'orange', 3), text(L + 466, 26, 'PCHIP curve', size=13)]
    b.append(f'<text transform="translate(20 {(T + B) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" text-anchor="middle" fill="{C["gray"]}">Water table elevation (ft)</text>')
    save('mclnn-hidden', svg_doc(W, H, '\n'.join(b), 'Five years of readings hidden at one well: the MC+LNN estimate rises and falls with them, and the PCHIP curve runs below them'))
    print('hidden', c['name'], c['rmse'])


if __name__ == '__main__':
    neighbors()
    table()
    step('mclnn-learn', False, 'Three neighbors above and well A below. The months when well A was read, before 1961 and after 1984, are marked: here the app learns the rule')
    step('mclnn-fill', True, 'The same wells with the gap from 1961 to 1984 marked: here the app uses the rule, and a blue line fills the gap in well A')
    network()
    slope()
    beyond()
    sixths()
    hidden()
