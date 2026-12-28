"""Draw two made-up examples: gap-one-well.png for Gaps in Well Records, gap-map.png for Running a Spatial Analysis.

    python3 gaps.py

Nothing is read from the sample data. Writes editable SVGs to
docs/static/images/aquiferx/diagrams/ and 2x PNGs next to the pages' other images, with the helpers of diagrams.py.

  gap-one-well.png   one well: a drought the PCHIP curve misses, the last reading held for 10 years, then no level
  gap-map.png        a cross section of one map with a well's last reading held, and without it: a false rise
"""
import numpy as np
from scipy.interpolate import PchipInterpolator

from diagrams import C, line, path, save, svg_doc, text

LAST, HOLD = 1996.2, 10          # the well's last reading, and the years the app holds it by default


def dot(x, y, r=5, col='navy'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{C[col]}" stroke="white" stroke-width="1.5"/>'


def rect(x, y, w, h, fill, opacity=1, stroke='none', dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{C.get(fill, fill)}" fill-opacity="{opacity}" '
            f'stroke="{C.get(stroke, stroke)}" stroke-width="1.5"{d}/>')


def poly(xs, ys):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))


def actual(t):
    """The well's level in feet: a slow fall, a yearly swing, and a drought from 1981 to 1988."""
    t = np.asarray(t, float)
    return 100 - 0.35 * (t - 1970) + 0.8 * np.cos(2 * np.pi * (t - 0.2)) - 17 * np.exp(-((t - 1984.5) / 2.1) ** 2) \
        - 0.45 * np.clip(t - 1997, 0, None)


def one_well():
    W, H = 940, 400
    x0, x1, y0, y1 = 60, 915, 75, 340
    X = lambda t: x0 + (np.asarray(t) - 1970) / 40 * (x1 - x0)
    Y = lambda v: y1 - (np.asarray(v) - 72) / 32 * (y1 - y0)
    readings = np.r_[np.arange(1970.2, 1979), np.arange(1990.2, LAST + .1)]
    curve = PchipInterpolator(readings, actual(readings))
    end = LAST + HOLD
    b = [rect(X(1978.2), y0, X(1990.2) - X(1978.2), y1 - y0, 'faint'), rect(X(LAST), y0, X(end) - X(LAST), y1 - y0, 'faint')]
    # Legend
    b += [line(60, 26, 95, 26, 'gray', 2), text(103, 31, 'Actual water level'),
          line(260, 26, 295, 26, 'orange', 3.5), text(303, 31, 'Level the maps use'),
          dot(475, 26), text(487, 31, 'Readings')]
    for t, s in ((1984.2, 'no readings for 12 years'), ((LAST + end) / 2, 'last reading held'), ((end + 2010) / 2, 'left off')):
        b.append(text(X(t), y0 - 10, s, size=13, anchor='middle', italic=True))
    t = np.arange(1970, 2010.01, 1 / 24)
    b.append(path(poly(X(t), Y(actual(t))), 'gray', 1.6))
    t = np.arange(readings[0], LAST, 1 / 24)
    b.append(path(poly(X(t), Y(curve(t))), 'orange', 3.5))
    b.append(line(X(LAST), Y(actual(LAST)), X(end), Y(actual(LAST)), 'orange', 3.5))
    b += [dot(X(r), Y(actual(r))) for r in readings]
    b.append(text(X(1984.5), Y(76.5) + 14, 'a drought the maps miss', size=13, anchor='middle', fill='darkgray'))
    b.append(line(x0, y1, x1, y1, 'gray', 1.2))
    for yr in range(1970, 2011, 5):
        b += [line(X(yr), y1, X(yr), y1 + 6, 'gray', 1.2), text(X(yr), y1 + 24, yr, size=13, anchor='middle', fill='gray')]
    b.append(f'<g transform="rotate(-90 32 {(y0 + y1) / 2:.0f})">' + text(32, (y0 + y1) / 2, 'Water level', size=13, anchor='middle', fill='gray') + '</g>')
    save('gap-one-well', svg_doc(W, H, '\n'.join(b), 'A well with a gap and an early last reading, and the level the maps use'))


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
