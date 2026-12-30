"""Draw the Part 5 figures of how Impute Gaps fills a well's record.

    python3 imputation.py

Writes editable SVGs to docs/static/images/aquiferx/diagrams/ and 2x PNGs next to the pages' other images, with the
helpers of diagrams.py. gap-one-well.png and impute-hidden.png read hidden-check.json, which hidden-check.ts writes with the
app's own code.

  impute-steps.png     MC+LNN's four steps, on a made-up well with a gap and three neighbors
  gap-one-well.png     (D- 9- 1)26aab- 1 in Southern Utah Valley with 12 years of its readings hidden: the readings, the hidden
                       readings and the PCHIP curve
  impute-hidden.png    The same with MC+LNN's estimate
  impute-ends.png      Two Utah wells, one with the first 10 years of its readings hidden and one with the last 10: the reading
                       repeated, the levels of Impute Gaps and the hidden readings (ends-check.json, from ends-check.ts)
"""
import json
from datetime import date
from pathlib import Path

import numpy as np

from diagrams import C, FONT, line, path, save, svg_doc, text

HERE = Path(__file__).resolve().parent
BAND = '#d3e5f8'       # behind the months a step works with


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
    for n, (x0, title) in enumerate(zip(xs, ('1. Find the neighbors', "2. Fill the neighbors' gaps", '3. Learn from the readings', "4. Fill the well's gap"))):
        body.append(text(x0 + pw / 2, top - 16, title, size=15, anchor='middle', weight='bold', fill='navy'))
        body.append(f'<rect x="{x0}" y="{top}" width="{pw}" height="{ph}" rx="6" fill="{C["sky"]}" stroke="{C["lightgray"]}" stroke-width="1.2"/>')
        for a, z in ((), (), ((0, gap[0]), (gap[1], 1)), (gap,))[n]:      # the months the step works with
            body.append(f'<rect x="{X(x0, a) - (6 if a == 0 else 0):.1f}" y="{top + 8}" width="{X(x0, z) - X(x0, a) + (6 if n == 2 else 0):.1f}" height="{ph - 16}" rx="3" fill="{BAND}"/>')
        for k, g in enumerate(blanks):
            y = nb(k, level)
            body += curve(x0, y, ~inside(g), 'teal', 2)
            if n:
                body += curve(x0, y, inside(g), 'teal', 2, '3 4')
        if n == 3:
            body += curve(x0, well(level), inside(gap) | (np.abs(t - gap[0]) < .01) | (np.abs(t - gap[1]) < .01), 'blue', 2.6)
        for v in np.arange(.02, 1, .055):
            if not gap[0] < v < gap[1]:
                body.append(f'<circle cx="{X(x0, v):.1f}" cy="{well(np.interp(v, t, level)):.1f}" r="3.6" fill="{C["navy"]}" stroke="white" stroke-width="1"/>')
        if n < 3:
            body += arrow(x0 + pw + 5, top + ph / 2, x0 + pw + 26, top + ph / 2)
    # Legend
    ly = H - 10
    body += [f'<circle cx="24" cy="{ly - 4}" r="4.5" fill="{C["navy"]}"/>', text(35, ly, "The well's readings", size=13),
             line(178, ly - 4, 206, ly - 4, 'teal', 2.4), text(214, ly, 'Neighbors', size=13),
             line(302, ly - 4, 330, ly - 4, 'teal', 2.4, '3 4'), text(338, ly, "Neighbors' gaps, filled", size=13),
             f'<rect x="502" y="{ly - 12}" width="28" height="15" rx="2" fill="{BAND}"/>', text(538, ly, 'Months used in the step', size=13),
             line(710, ly - 4, 738, ly - 4, 'blue', 2.8), text(746, ly, "The well's gap, filled", size=13)]
    save('impute-steps', svg_doc(W, H, '\n'.join(body), 'MC+LNN in four steps: find the neighbors, fill their gaps, learn from the readings, fill the gap of the well'))


def year(day):
    d = date.fromisoformat(day)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


def hidden_figure(name, title, with_estimate):
    from scipy.interpolate import PchipInterpolator
    d = json.loads((HERE / 'hidden-check.json').read_text())
    kept, hidden, est = ([(year(t), v) for t, v in d[k]] for k in ('kept', 'hidden', 'mclnn'))
    x0, x1, y0, y1 = 1965, 2000, 4642, 4688
    ga = max(t for t, _ in kept if t < hidden[0][0]); gb = min(t for t, _ in kept if t > hidden[-1][0])
    W, H, L, R, T, B = 900, 420, 78, 24, 84, 365
    X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - R)
    Y = lambda y: B - (y - y0) / (y1 - y0) * (B - T)
    body = [f'<rect x="{X(ga):.1f}" y="{T}" width="{X(gb) - X(ga):.1f}" height="{B - T}" fill="{C["faint"]}"/>']
    for yv in range(4650, y1, 10):
        body += [line(L, Y(yv), W - R, Y(yv), col='lightgray', w=1), text(L - 8, Y(yv) + 4, f'{yv:,}', size=12, anchor='end', fill='gray')]
    body.append(line(L, B, W - R, B, col='gray', w=1))
    for xv in range(x0, x1 + 1, 5):
        body += [line(X(xv), B, X(xv), B + 5, col='gray', w=1), text(X(xv), B + 20, str(xv), size=12, anchor='middle', fill='gray')]
    body.append(f'<text transform="translate(20 {(T + B) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" '
                f'text-anchor="middle" fill="{C["gray"]}">Water table elevation (ft)</text>')
    curve = PchipInterpolator(*zip(*kept))
    shown = [(t, v) for t, v in kept if x0 <= t <= x1]
    body.append(path('M' + ' L'.join(f'{X(t):.1f},{Y(float(curve(t))):.1f}' for t in np.arange(shown[0][0], shown[-1][0], 1 / 48)), stroke='orange', w=2.6))
    if with_estimate:
        body.append(path('M' + ' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in est), stroke='blue', w=2.8))
    dot = lambda x, y, hollow: (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 if hollow else 4.5}" fill="{"white" if hollow else C["navy"]}" '
                                f'stroke="{C["navy"] if hollow else "white"}" stroke-width="{2 if hollow else 1.2}"/>')
    body += [dot(X(t), Y(v), True) for t, v in hidden] + [dot(X(t), Y(v), False) for t, v in shown]
    body.append(text((X(ga) + X(gb)) / 2, T - 10, '12 years of readings hidden', size=13, anchor='middle', italic=True))
    body += [dot(L + 6, 30, False), text(L + 18, 34, 'Readings', size=13), dot(L + 116, 30, True), text(L + 128, 34, 'Hidden readings', size=13),
             line(L + 262, 30, L + 292, 30, col='orange', w=2.9), text(L + 300, 34, 'PCHIP curve', size=13)]
    if with_estimate:
        body += [line(L + 412, 30, L + 442, 30, col='blue', w=3.2), text(L + 450, 34, 'MC+LNN estimate', size=13)]
    save(name, svg_doc(W, H, '\n'.join(body), title))
    if with_estimate:
        at = lambda t: float(np.interp(t, *zip(*est)))
        print(d['well'], 'RMSE', d['rmse'], 'gap', round(ga, 2), round(gb, 2), 'ends', float(curve(ga)), float(curve(gb)))
        print('1984 and 1985, hidden, PCHIP, MC+LNN:', [(round(t, 2), v, round(float(curve(t)), 1), round(at(t), 1)) for t, v in hidden if 1984 <= t < 1986])


def ends_figure():
    from scipy.interpolate import PchipInterpolator
    tests = json.loads((HERE / 'ends-check.json').read_text())
    W, H, T, B, pw = 940, 430, 92, 370, 372
    dot = lambda x, y, hollow: (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.6 if hollow else 4.2}" fill="{"white" if hollow else C["navy"]}" '
                                f'stroke="{C["navy"] if hollow else "white"}" stroke-width="{1.9 if hollow else 1}"/>')
    body = [f'<text transform="translate(20 {(T + B) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" '
            f'text-anchor="middle" fill="{C["gray"]}">Water table elevation (ft)</text>']
    for side, label, L, x0, x1, y0, y1, step in (('before', 'before the first reading', 78, 1980, 2001.5, 5090, 5130, 10),
                                                 ('after', 'after the last reading', 540, 1989, 2010.5, 4250, 4275, 5)):
        d = tests[side]
        kept, hidden, est = ([(year(t), v) for t, v in d[k]] for k in ('kept', 'hidden', 'imputed'))
        X = lambda x: L + (x - x0) / (x1 - x0) * pw
        Y = lambda y: B - (y - y0) / (y1 - y0) * (B - T)
        t0, v0 = kept[0] if side == 'before' else kept[-1]
        lo, hi = (hidden[0][0], t0) if side == 'before' else (t0, hidden[-1][0])
        body += [f'<rect x="{X(lo):.1f}" y="{T}" width="{X(hi) - X(lo):.1f}" height="{B - T}" fill="{C["faint"]}"/>',
                 text((X(lo) + X(hi)) / 2, T - 10, label, size=13, anchor='middle', italic=True)]
        for yv in range(y0, y1 + 1, step):
            body += [line(L, Y(yv), L + pw, Y(yv), col='lightgray', w=1), text(L - 8, Y(yv) + 4, f'{yv:,}', size=12, anchor='end', fill='gray')]
        body.append(line(L, B, L + pw, B, col='gray', w=1))
        for xv in range(-(-x0 // 5) * 5, int(x1) + 1, 5):
            body += [line(X(xv), B, X(xv), B + 5, col='gray', w=1), text(X(xv), B + 20, str(xv), size=12, anchor='middle', fill='gray')]
        pts = lambda c: 'M' + ' L'.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in c)
        curve = PchipInterpolator(*zip(*kept))
        seen = [(t, v) for t, v in kept if x0 <= t <= x1]
        a, b = (seen[0][0], x1) if side == 'before' else (x0, seen[-1][0])
        body += [path(pts([(t, float(curve(t))) for t in np.linspace(a, b, 400)]), stroke='gray', w=1.6),
                 line(X(lo), Y(v0), X(hi), Y(v0), col='orange', w=2.8), path(pts(est), stroke='blue', w=2.8)]
        body += [dot(X(t), Y(v), False) for t, v in seen] + [dot(X(t), Y(v), True) for t, v in hidden]
        print(side, d['well'], 'RMSE', d['rmse'], 'over', d['n'], 'readings; repeated', v0)
    L = 84
    body += [dot(L, 30, False), text(L + 10, 34, 'Readings', size=13), dot(L + 98, 30, True), text(L + 108, 34, 'Hidden readings', size=13),
             line(L + 232, 30, L + 262, 30, col='orange', w=2.9), text(L + 270, 34, 'Without imputation', size=13),
             line(L + 412, 30, L + 442, 30, col='blue', w=3.2), text(L + 450, 34, 'With imputation', size=13)]
    save('impute-ends', svg_doc(W, H, '\n'.join(body), "Beyond a well's record, the level without imputation stays the same and the level with imputation follows the hidden readings"))


if __name__ == '__main__':
    steps()
    hidden_figure('gap-one-well', 'A well with 12 years of readings hidden: the PCHIP curve runs flat below a rise of about 30 ft', False)
    hidden_figure('impute-hidden', "MC+LNN's estimate rises and falls with the hidden readings, and the PCHIP curve runs flat below them", True)
    ends_figure()
