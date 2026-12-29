"""Draw the Part 5 figures of how Impute Gaps fills a well's record.

    python3 imputation.py

Uses the saved model and the readings of the Utah Sample Data in the aquiferx repo beside this one (../aquiferx).
Writes editable SVGs to docs/static/images/aquiferx/diagrams/ and 2x PNGs next to the pages' other images, with the
helpers of diagrams.py.

  impute-steps.png     MC+LNN's four steps, on a made-up well with a gap and three neighbors
  impute-gap.png       (C-36-16) 3ddc- 1 around its 1961-1971 gap: readings, the saved series (PCHIP and MC+LNN), the
                       PCHIP curve across the gap; below, the readings of its 15 neighbors, standardized
"""
import csv
import json
from datetime import date, datetime
from pathlib import Path

import numpy as np

from diagrams import C, FONT, OUT, line, path, save, svg_doc, text

HERE = Path(__file__).resolve().parent
UTAH = HERE.parents[2] / 'aquiferx' / 'public' / 'data' / 'utah'
MODEL = UTAH / 'escalante_valley_beryl_enterprise' / 'model_wte_mc_lnn.json'
WELL = '374041113373501'                       # (C-36-16) 3ddc- 1, in Escalante Valley-Beryl-Enterprise
AQUIFER = '17'
GAP_DAYS = 183                                 # gaps this long or longer are MC+LNN's


def arrow(x1, y1, x2, y2, col='gray'):
    ang = np.arctan2(y2 - y1, x2 - x1)
    a = [(x2 - 10 * np.cos(ang) + 5 * np.sin(ang), y2 - 10 * np.sin(ang) - 5 * np.cos(ang)),
         (x2 - 10 * np.cos(ang) - 5 * np.sin(ang), y2 - 10 * np.sin(ang) + 5 * np.cos(ang))]
    return [line(x1, y1, x2 - 8 * np.cos(ang), y2 - 8 * np.sin(ang), col=col, w=1.8),
            path(f'M{x2:.1f},{y2:.1f} L{a[0][0]:.1f},{a[0][1]:.1f} L{a[1][0]:.1f},{a[1][1]:.1f} Z', stroke=col, w=1, fill=col)]


def steps():
    """MC+LNN in four small pictures of a made-up well with a gap and its three neighbors."""
    W, H, pw, ph, top = 940, 240, 205, 170, 40
    xs = [15 + k * (pw + 30) for k in range(4)]
    t = np.linspace(0, 1, 121)
    level = -.55 * t - .3 * np.exp(-((t - .52) / .13) ** 2) + .035 * np.sin(2 * np.pi * 9 * t)
    gap = (.34, .72)                                  # the well's gap
    blanks = [(.05, .2), (.55, .68), (.82, .95)]      # one in each neighbor
    inside = lambda g: (t > g[0]) & (t < g[1])
    lanes = [118, 136, 154]                           # the neighbors' lanes in the panel
    X = lambda x0, v: x0 + 10 + v * (pw - 20)
    well = lambda v: top + 22 + -v * 70
    nb = lambda k, v: top + lanes[k] - 22 - (v + .3) * 26
    def curve(x0, y, keep, col, w, dash=None):
        out, seg = [], []
        for ok, a, b in list(zip(keep, X(x0, t), y)) + [(False, 0, 0)]:
            if ok:
                seg.append(f'{a:.1f},{b:.1f}')
            elif seg:
                out.append(path('M' + ' L'.join(seg), stroke=col, w=w, dash=dash)); seg = []
        return out
    every = np.ones_like(t, bool)
    body = []
    for n, (x0, title) in enumerate(zip(xs, ('1. Find the neighbors', '2. Fill their gaps', '3. Learn from the readings', "4. Fill the well's gap"))):
        body.append(text(x0 + pw / 2, top - 16, title, size=15, anchor='middle', weight='bold', fill='navy'))
        body.append(f'<rect x="{x0}" y="{top}" width="{pw}" height="{ph}" rx="6" fill="{C["sky"]}" stroke="{C["lightgray"]}" stroke-width="1.2"/>')
        for k, g in enumerate(blanks):
            y = nb(k, level)
            body += curve(x0, y, ~inside(g), 'teal', 2)
            if n:
                body += curve(x0, y, inside(g), 'teal', 2, '3 4')
        if n >= 2:
            body += curve(x0, well(level), ~inside(gap), 'blue', 2.6)
        if n == 3:
            body += curve(x0, well(level), inside(gap) | (np.abs(t - gap[0]) < .01) | (np.abs(t - gap[1]) < .01), 'blue', 2.6)
        for v in np.arange(.02, 1, .055):
            if not gap[0] < v < gap[1]:
                body.append(f'<circle cx="{X(x0, v):.1f}" cy="{well(np.interp(v, t, level)):.1f}" r="3.6" fill="{C["navy"]}" stroke="white" stroke-width="1"/>')
        if n < 3:
            body += arrow(x0 + pw + 5, top + ph / 2, x0 + pw + 26, top + ph / 2)
    # Legend
    lx, ly = 250, H - 10
    body += [f'<circle cx="{lx}" cy="{ly - 4}" r="4.5" fill="{C["navy"]}"/>', text(lx + 11, ly, "The well's readings", size=13),
             line(lx + 160, ly - 4, lx + 188, ly - 4, 'teal', 2.4), text(lx + 196, ly, 'Neighbors', size=13),
             line(lx + 290, ly - 4, lx + 318, ly - 4, 'blue', 2.8), text(lx + 326, ly, 'MC+LNN estimate', size=13)]
    save('impute-steps', svg_doc(W, H, '\n'.join(body), 'MC+LNN in four steps: find the neighbors, fill their gaps, learn from the readings, fill the gap of the well'))


def parse(s):
    try:
        return date.fromisoformat(s[:10])
    except ValueError:
        return datetime.strptime(s, '%m/%d/%Y').date()


def year(d):
    start = date(d.year, 1, 1)
    return d.year + (d - start).days / (date(d.year + 1, 1, 1) - start).days


def monthly(rows):
    """Each well's readings averaged by calendar month: {well: {month index from 1940-01: level}}"""
    out = {}
    for r in rows:
        d = parse(r['date'])
        out.setdefault(r['well_id'], {}).setdefault((d.year - 1940) * 12 + d.month - 1, []).append(float(r['value']))
    return {w: {k: float(np.mean(v)) for k, v in mm.items()} for w, mm in out.items()}


def neighbors(raw, well, k=15):
    """The app's choice: the k wells of the matrix (10+ months) with the largest |r| over 8 or more shared months"""
    tgt, cand = raw[well], []
    for w, s in raw.items():
        shared = [t for t in tgt if t in s]
        if w == well or len(s) < 10 or len(shared) < 8:
            continue
        a, b = np.array([tgt[t] for t in shared]), np.array([s[t] for t in shared])
        if b.std() > 1e-9:
            cand.append((abs(np.corrcoef(a, b)[0, 1]), w))
    return [w for _, w in sorted(cand, reverse=True)[:k]]


def gap_figure():
    model = json.loads(MODEL.read_text())
    series = model['data'][WELL]
    rows = [r for r in csv.DictReader(open(UTAH / 'data_wte.csv')) if r['aquifer_id'] == AQUIFER]
    reads = sorted((parse(r['date']), float(r['value'])) for r in rows if r['well_id'] == WELL)
    raw = monthly(rows)
    nb = neighbors(raw, WELL)
    sy, sm = int(series['start'][:4]), int(series['start'][5:7])
    months = [(year(date(sy + (sm - 1 + i) // 12, (sm - 1 + i) % 12 + 1, 1)), v, c)
              for i, (v, c) in enumerate(zip(series['values'], series['source']))]
    x0, x1 = 1958, 1975
    rd = [(year(d), v) for d, v in reads if x0 <= year(d) <= x1]
    mo = [m for m in months if x0 <= m[0] <= x1]
    pairs = [(a, b) for a, b in zip(reads, reads[1:]) if (b[0] - a[0]).days > 3 * 365 and x0 <= year(a[0]) <= x1]
    (ga, _), (gb, _) = pairs[0]
    # The PCHIP curve across the gap: the chart's curve through the readings, from scipy
    from scipy.interpolate import PchipInterpolator
    tr = np.array([year(d) for d, _ in reads]); vr = np.array([v for _, v in reads])
    across = [(t, float(PchipInterpolator(tr, vr)(t))) for t in np.linspace(year(ga), year(gb), 120)]

    vals = [v for _, v in rd] + [v for _, v, _ in mo] + [v for _, v in across]
    y0, y1 = 5 * np.floor(min(vals) / 5) - 5, 5 * np.ceil(max(vals) / 5) + 5
    W, H = 900, 620
    L, R = 78, 24
    T1, B1 = 70, 330          # top panel: the well
    T2, B2 = 380, 570         # bottom panel: the neighbors
    X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - R)
    Y = lambda y: B1 - (y - y0) / (y1 - y0) * (B1 - T1)

    body = []
    for top, bot in ((T1, B1), (T2, B2)):
        body.append(f'<rect x="{X(year(ga)):.1f}" y="{top}" width="{X(year(gb)) - X(year(ga)):.1f}" height="{bot - top}" '
                    f'fill="{C["faint"]}"/>')
        body.append(line(L, bot, W - R, bot, col='gray', w=1))
        for xv in range(x0, x1 + 1):
            body.append(line(X(xv), bot, X(xv), bot + 5, col='gray', w=1))
            if xv % 2 == 0:
                body.append(text(X(xv), bot + 20, str(xv), size=12, anchor='middle', fill='gray'))
    for yv in np.arange(y0, y1 + 0.1, 10):
        body.append(line(L, Y(yv), W - R, Y(yv), col='lightgray', w=1))
        body.append(text(L - 8, Y(yv) + 4, f'{yv:,.0f}', size=12, anchor='end', fill='gray'))
    body.append(f'<text transform="translate(20 {(T1 + B1) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" '
                f'text-anchor="middle" fill="{C["gray"]}">Water table elevation (ft)</text>')

    # The PCHIP curve across the gap, dashed; the saved series by source; the readings
    body.append(path('M' + ' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in across), stroke='gray', w=1.6, dash='6 4'))
    seg, cur = [], None
    for k, (t, v, c) in enumerate(mo + [(None, None, None)]):
        if c != cur and seg:
            body.append(path('M' + ' L'.join(seg), stroke='orange' if cur == 'p' else 'blue', w=2.4))
            seg = seg[-1:] if c else []
        cur = c
        if t is not None:
            seg.append(f'{X(t):.1f},{Y(v):.1f}')
    for t, v in rd:
        body.append(f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="4" fill="{C["navy"]}" stroke="white" stroke-width="1.2"/>')
    mid = (X(year(ga)) + X(year(gb))) / 2
    body.append(text(mid, T1 + 18, f'no readings for {(gb - ga).days / 365.25:.0f} years', size=12, anchor='middle',
                     fill='darkgray', italic=True))

    # The neighbors, each standardized over its whole record, in the window
    z = []
    for w in nb:
        pts = [(1940 + (t // 12) + (t % 12) / 12, v) for t, v in sorted(raw[w].items()) if x0 <= 1940 + (t // 12) + (t % 12) / 12 <= x1]
        if len(pts) > 1:
            v = np.array([p for _, p in pts]); mu, sd = np.median(v), np.std(v) or 1
            z.append([(t, (p - mu) / sd) for t, p in pts])
        else:
            z.append([(t, 0.0) for t, _ in pts])
    za, zb = -3, 3
    Z = lambda v: B2 - (min(max(v, za), zb) - za) / (zb - za) * (B2 - T2)
    for pts in z:
        if len(pts) > 1:
            body.append(path('M' + ' L'.join(f'{X(t):.1f},{Z(v):.1f}' for t, v in pts), stroke='teal', w=1, fill='none')
                        .replace('<path ', '<path opacity="0.45" ', 1))
        for t, v in pts:
            body.append(f'<circle cx="{X(t):.1f}" cy="{Z(v):.1f}" r="2.4" fill="{C["teal"]}"/>')
    body.append(f'<text transform="translate(20 {(T2 + B2) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" '
                f'text-anchor="middle" fill="{C["gray"]}">Level, scaled</text>')
    read_in_gap = sum(any(year(ga) < t < year(gb) for t, _ in pts) for pts in z)
    body.append(text(L + 6, T2 - 12, f'Its 15 neighbors, each scaled over these years; {read_in_gap} of them were read during the gap',
                     size=13, fill='darkgray'))

    # Legend
    lx = L
    for name, col, w, dash in (('PCHIP', 'orange', 2.4, None), ('MC+LNN', 'blue', 2.4, None),
                               ('PCHIP across the gap', 'gray', 1.6, '6 4')):
        body.append(line(lx, 30, lx + 30, 30, col=col, w=w + 0.5, dash=dash))
        body.append(text(lx + 38, 34, name, size=13, fill='darkgray'))
        lx += 38 + 8 * len(name) + 30
    body.append(f'<circle cx="{lx + 6:.1f}" cy="30" r="4.5" fill="{C["navy"]}"/>')
    body.append(text(lx + 18, 34, 'Readings', size=13, fill='darkgray'))

    save('impute-gap', svg_doc(W, H, '\n'.join(body), f'MC+LNN filling a {(gb - ga).days / 365.25:.0f}-year gap in a '
                                                      "well record, from neighbors read during the gap"))
    print('gap', ga, gb, 'readings in window', len(rd), 'neighbors read in the gap', read_in_gap)


if __name__ == '__main__':
    steps()
    gap_figure()
