"""Draw gap-one-well.png for Gaps in Well Records and gap-map.png for Running a Spatial Analysis.

    python3 gaps.py

gap-one-well.png reads the Utah sample data of the app repo next to this one; gap-map.png is made up. Writes editable SVGs to
docs/static/images/aquiferx/diagrams/ and 2x PNGs next to the pages' other images, with the helpers of diagrams.py.

  gap-one-well.png   one well with 12 years of readings hidden: a rise the PCHIP curve misses
  gap-map.png        a cross section of one map with a well's last reading held, and without it: a false rise
"""
import csv
from datetime import date
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

from diagrams import C, line, path, save, svg_doc, text

APP = Path(__file__).resolve().parents[3] / 'aquiferx'


def dot(x, y, r=5, col='navy'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{C[col]}" stroke="white" stroke-width="1.5"/>'


def rect(x, y, w, h, fill, opacity=1, stroke='none', dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{C.get(fill, fill)}" fill-opacity="{opacity}" '
            f'stroke="{C.get(stroke, stroke)}" stroke-width="1.5"{d}/>')


def poly(xs, ys):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))


def one_well():
    """A Sevier Desert well read at least once a year, (C-16- 4)30ddb- 1, with its readings of 1980 to 1991 hidden. The wells
    around it rose as much in the wet years of the mid-1980s."""
    r = []
    with open(APP / 'public/data/utah/data_wte.csv') as f:
        for row in csv.DictReader(f):
            if row['well_id'] == '392342112200201':
                m, d, y = map(int, row['date'].split('/'))
                r.append((y + (date(y, m, d).timetuple().tm_yday - 1) / 365.25, float(row['value'])))
    t, v = np.array(sorted(r)).T
    kept = (t < 1980) | (t >= 1992)
    curve, actual = PchipInterpolator(t[kept], v[kept]), PchipInterpolator(t, v)
    ga, gb = t[t < 1980][-1], t[t >= 1992][0]
    x0, x1, y0, y1 = 1965, 2000, 4735, 4795
    W, H, L, R, T, B = 900, 420, 78, 24, 84, 365
    X = lambda x: L + (np.asarray(x) - x0) / (x1 - x0) * (W - L - R)
    Y = lambda y: B - (np.asarray(y) - y0) / (y1 - y0) * (B - T)
    b = [rect(X(ga), T, X(gb) - X(ga), B - T, 'faint')]
    for yv in range(4740, y1, 10):
        b += [line(L, Y(yv), W - R, Y(yv), 'lightgray', 1), text(L - 8, Y(yv) + 4, f'{yv:,}', size=12, anchor='end', fill='gray')]
    b.append(line(L, B, W - R, B, 'gray', 1))
    for yr in range(x0, x1 + 1, 5):
        b += [line(X(yr), B, X(yr), B + 5, 'gray', 1), text(X(yr), B + 20, yr, size=12, anchor='middle', fill='gray')]
    b.append(f'<g transform="rotate(-90 20 {(T + B) / 2:.0f})">'
             + text(20, (T + B) / 2, 'Water table elevation (ft)', size=12, anchor='middle', fill='gray') + '</g>')
    s = np.arange(ga, gb, 1 / 48)
    b.append(path(poly(X(s), Y(actual(s))), 'gray', 2))
    show = t[kept & (t >= x0) & (t <= x1)]
    s = np.arange(show[0], show[-1], 1 / 48)
    b.append(path(poly(X(s), Y(curve(s))), 'orange', 2.8))
    b += [dot(X(x), Y(curve(x)), 4.5) for x in show]
    b.append(text((X(ga) + X(gb)) / 2, T - 10, '12 years of readings hidden', size=13, anchor='middle', italic=True))
    b += [dot(L + 6, 30, 4.5), text(L + 18, 34, 'Readings', size=13), line(L + 116, 30, L + 146, 30, 'orange', 2.9),
          text(L + 154, 34, 'Level the maps use', size=13), line(L + 310, 30, L + 340, 30, 'gray', 2),
          text(L + 348, 34, 'Real water level, from the hidden readings', size=13)]
    save('gap-one-well', svg_doc(W, H, '\n'.join(b), 'A well with 12 years of readings hidden: the level the maps use misses a rise of about 45 ft'))
    s = np.arange(1984, 1988, 1 / 48)
    print('gap', round(ga, 2), round(gb, 2), 'real level above the curve, 1984 to 1987:', (actual(s) - curve(s)).min().round(1),
          np.median(actual(s) - curve(s)).round(1), (actual(s) - curve(s)).max().round(1), 'highest', v[~kept].max(), 'ends', curve(ga), curve(gb))


def gap_map():
    W, H = 940, 400
    pw, top, bottom = 430, 95, 345
    b = []
    for k, (ox, title, sub) in enumerate(((20, 'Map for 1997 with the hold', "made from wells A and C, and well B's 1996 reading"),
                                         (490, 'Map for 1997 without the hold', 'made from wells A and C only'))):
        xs = np.linspace(ox, ox + pw, 200)
        u = (xs - ox) / pw
        ground = top + 22 + 10 * np.sin(2.2 * np.pi * u + .5)
        flat = 195 + 12 * u                                              # the level through A and C
        table = flat + 88 * np.exp(-((u - .5) / .13) ** 2)               # with B, at the bottom of a low spot
        mapped = table if k == 0 else flat
        b += [text(ox, 30, title, size=17, weight='bold', fill='navy'), text(ox, 52, sub, size=14)]
        b.append(path(poly(np.r_[xs, xs[::-1]], np.r_[ground, mapped[::-1]]) + ' Z', 'none', 0, 'gold', .13))
        b.append(path(poly(np.r_[xs, xs[::-1]], np.r_[mapped, np.full(200, bottom)]) + ' Z', 'none', 0, 'blue', .18))
        if k:
            b.append(path(poly(np.r_[xs, xs[::-1]], np.r_[flat, table[::-1]]) + ' Z', 'none', 0, 'orange', .45))
            b.append(path(poly(xs, table), 'gray', 2, dash='6 5'))
        b.append(path(poly(xs, ground), 'gold', 2))
        b.append(path(poly(xs, mapped), 'blue', 3.5))
        for name, uw in (('A', .14), ('B', .5), ('C', .86)):
            i = int(uw * 199)
            off = k == 1 and name == 'B'
            x, g = xs[i], ground[i]
            b.append(rect(x - 5, g - 12, 10, 320 - g, 'white', .3 if off else 1, 'gray' if off else 'darkgray', '4 4' if off else None))
            b.append(text(x, g - 20, name, size=15, anchor='middle', weight='bold', fill='gray' if off else 'navy'))
            if name == 'B' and not off:                                  # held from the year before: a hollow dot
                b.append(f'<circle cx="{x:.1f}" cy="{mapped[i]:.1f}" r="5.5" fill="white" stroke="{C["navy"]}" stroke-width="2.5"/>')
            elif not off:
                b.append(dot(x, mapped[i], 6))
        if k:
            b.append(text(ox + pw * .5 + 62, 262, 'false rise', size=14, weight='bold', fill='orange'))
            b.append(text(ox + pw * .5 + 14, ground[99] - 20, '(left out)', size=13, fill='gray', italic=True))
    b += [line(20, 376, 55, 376, 'blue', 3.5), text(63, 381, 'Water table on the map'), line(262, 376, 297, 376, 'gray', 2, '6 5'),
          text(305, 381, 'Low spot, missing from the map'), dot(560, 376, 6), text(573, 381, '1997 reading'),
          f'<circle cx="700" cy="376" r="5.5" fill="white" stroke="{C["navy"]}" stroke-width="2.5"/>', text(713, 381, '1996 reading, held')]
    save('gap-map', svg_doc(W, H, '\n'.join(b), 'The low spot at well B stays on the map when its last reading is held, and disappears when the well is left out'))


one_well()
gap_map()
