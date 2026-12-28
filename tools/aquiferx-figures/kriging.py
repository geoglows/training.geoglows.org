"""Draw the two kriging figures of Interpolation Methods: the three variogram models, and the weights at one cell.

    python3 kriging.py

Uses the app's models with its default settings, written as variograms (services/kriging.ts has them as covariances, which give the same
weights), and the range and sill it takes for Escalante Valley-Beryl-Enterprise, 19.4 km and 1,717 square feet. The second
figure is one cell of the Escalante sample maps (see dates.py), and stops if its value differs from the saved one. Uses the helpers of
diagrams.py; needs numpy and scipy.

  kriging-models.png    the exponential, spherical and Gaussian curves against distance
  kriging-weights.png   one cell of the March 1, 1997 map, the wells around it, and the weight of each
"""
import csv

import numpy as np

from dates import SET, UTAH, values
from diagrams import C, line, path, save, svg_doc, text

RANGE = 19.4                      # km
SILL = 1717                       # square feet, the variance of the mean values of the 209 wells of the sample maps
NUGGET = 1e-4                     # of the sill, the trace the app keeps without a nugget
MODELS = {'Exponential': ('blue', lambda q: 1 - np.exp(-q)),
          'Spherical': ('orange', lambda q: np.where(q < 1, 1.5 * q - .5 * q ** 3, 1)),
          'Gaussian': ('purple', lambda q: 1 - np.exp(-q * q))}


def models():
    W, H = 940, 400
    x0, x1, y0, y1 = 80, 915, 50, 335
    X = lambda d: x0 + np.asarray(d) / 60 * (x1 - x0)
    Y = lambda r: y1 - np.asarray(r) * (y1 - y0)
    b = []
    for v in (0, 500, 1000, 1500):
        y = float(Y(v / SILL))
        b += [line(x0, y, x1, y, 'lightgray' if v else 'gray', 1.2), text(x0 - 10, y + 5, f'{v:,}', size=13, anchor='end', fill='gray')]
    for d in range(0, 61, 10):
        b += [line(X(d), y1, X(d), y1 + 6, 'gray', 1.2), text(X(d), y1 + 24, d, size=13, anchor='middle', fill='gray')]
    b += [line(X(RANGE), y0 - 8, X(RANGE), y1, 'darkgray', 1.5, '6 5'), text(X(RANGE), y0 - 16, 'Range, 19 km', size=14, anchor='middle', weight='bold', fill='navy')]
    b += [line(x0, Y(1), x1, Y(1), 'darkgray', 1.5, '6 5'), text(x1, y0 - 12, f'Sill, {SILL:,} ft²', size=14, anchor='end', weight='bold', fill='navy')]
    d = np.linspace(0, 60, 400)
    for col, f in MODELS.values():
        b.append(path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(X(d), Y(f(d / RANGE)))), col, 3.2))
    for name, (lx, ly) in {'Gaussian': (10.2, .1), 'Exponential': (31, .67), 'Spherical': (1.2, .7)}.items():
        x, y = float(X(lx)), float(Y(ly))
        b += [line(x, y - 5, x + 22, y - 5, MODELS[name][0], 3.2), text(x + 30, y, name, size=15, weight='bold')]
    b.append(text((x0 + x1) / 2, H - 12, 'Distance between two places (km)', size=14, anchor='middle'))
    b.append(f'<g transform="rotate(-90 26 {(y0 + y1) / 2:.0f})">' + text(24, (y0 + y1) / 2, 'Variogram, γ (ft²)', size=14, anchor='middle') + '</g>')
    save('kriging-models', svg_doc(W, H, '\n'.join(b), 'The exponential, spherical and Gaussian variogram models with a range of 19 km'))


def weights(P):
    """The ordinary kriging weights of wells at P, in km from the cell."""
    n, f = len(P), MODELS['Exponential'][1]
    K = np.ones((n + 1, n + 1)); K[n, n] = 0
    K[:n, :n] = NUGGET + (1 - NUGGET) * f(np.linalg.norm(P[:, None] - P[None], axis=2) / RANGE)
    K[range(n), range(n)] = 0
    return np.linalg.solve(K, np.append(NUGGET + (1 - NUGGET) * f(np.linalg.norm(P, axis=1) / RANGE), 1))[:n]


def one_cell(date='1997-03-01', cell=1127, named=('374252113385801', '374504113370301', '374505113363001', '374252113391801', '374131113352901')):
    """A real cell: the wells called A to E are the named ones, and every other well in the window has its weight in gray."""
    g, ny = SET['grid'], 111.195                                                    # km in a degree of latitude
    lng, lat = g['minLng'] + (cell % g['nx'] + .5) * g['dx'], g['minLat'] + (cell // g['nx'] + .5) * g['dy']
    nx = ny * np.cos(np.radians(lat))
    where = {r['well_id']: (float(r['long']), float(r['lat'])) for r in csv.DictReader(open(UTAH / 'wells.csv'))}
    vals = values((date,))[date]
    P = {k: ((where[k][0] - lng) * nx, (where[k][1] - lat) * ny) for k in vals}
    w = dict(zip(P, weights(np.array(list(P.values())))))
    saved = next(f for f in SET['frames'] if f['date'] == date)['values'][cell]
    est = sum(w[k] * vals[k] for k in w)
    assert abs(est - saved) < .1, (est, saved)
    km = {k: float(np.hypot(*P[k])) for k in P}
    print(date, len(P), 'wells; cell', round(est, 2), 'saved', saved)
    for a, k in zip('ABCDE', named):
        print(a, f'{km[k]:.1f} km, {100 * w[k]:.0f}%', {b: round(float(np.hypot(P[k][0] - P[j][0], P[k][1] - P[j][1])), 1) for b, j in zip('ABCDE', named) if j != k})
    print('largest of the others', round(max(w[k] for k in w if k not in named), 3))

    W, H, s = 940, 440, 30        # s: pixels in a km
    cx, cy, left, right, top, bottom = 275, 200, 30, 480, 15, 425
    size = .9 * s                 # the cells are about 900 m wide
    b = [f'<rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" fill="{C["sky"]}" stroke="{C["lightgray"]}" stroke-width="1.2"/>']
    for lo, hi, mid, draw in ((left, right, cx, lambda v: line(v, top, v, bottom, 'lightgray', .8)), (top, bottom, cy, lambda v: line(left, v, right, v, 'lightgray', .8))):
        b += [draw(mid + (i + .5) * size) for i in range(-20, 20) if lo < mid + (i + .5) * size < hi]
    at = {k: (cx + x * s, cy - y * s) for k, (x, y) in P.items()}
    for k in named:
        b.append(line(cx, cy, *at[k], 'blue', max(1.2, 16 * w[k]), opacity=.55))
    b.append(f'<rect x="{cx - size / 2}" y="{cy - size / 2}" width="{size}" height="{size}" fill="{C["orange"]}"/>')
    for k, (x, y) in at.items():
        if left + 14 < x < right - 14 and top + 8 < y < bottom - 22 and k not in named:
            b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{C["gray"]}" stroke="white" stroke-width="1.2"/>',
                  text(x, y + 19, f'{100 * w[k]:.0f}%'.replace('-0%', '0%').replace('-', '−'), size=12, anchor='middle', fill='gray')]
    b.append(text(cx + size / 2 + 5, cy + 17, 'the cell', size=13, weight='bold', fill='navy'))
    for a, k, dx, dy, anchor in zip('ABCDE', named, (12, -13, 13, -13, 13), (13, 4, 4, 1, 5), ('start', 'end', 'start', 'end', 'start')):
        x, y = at[k]
        b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{C["blue"]}" stroke="white" stroke-width="2"/>',
              text(x + dx, y + dy, a, size=16, anchor=anchor, weight='bold', fill='navy')]
    b += [line(left + 16, bottom - 12, left + 16 + 2 * s, bottom - 12, 'darkgray', 3), text(left + 16 + s, bottom - 19, '2 km', size=12, anchor='middle')]
    # The table
    cols, y = (540, 720, 880), 95
    b += [text(cols[0], y, 'Well', size=14, weight='bold', fill='navy'), text(cols[1], y, 'From the cell', size=14, anchor='end', weight='bold', fill='navy'),
          text(cols[2], y, 'Weight', size=14, anchor='end', weight='bold', fill='navy'), line(cols[0], y + 11, cols[2], y + 11, 'gray', 1.2)]
    for i, (a, k) in enumerate(zip('ABCDE', named)):
        yy = y + 38 + 32 * i
        b += [text(cols[0], yy, a, size=16, weight='bold', fill='navy'), text(cols[1], yy, f'{km[k]:.1f} km', size=16, anchor='end'),
              text(cols[2], yy, f'{100 * w[k]:.0f}%', size=16, anchor='end', weight='bold', fill='navy')]
    yy = y + 38 + 32 * 5
    b += [line(cols[0], yy - 20, cols[2], yy - 20, 'lightgray', 1.2),
          text(cols[0], yy + 6, 'The numbers under the gray wells are', size=13, fill='gray'), text(cols[0], yy + 24, 'their weights.', size=13, fill='gray')]
    save('kriging-weights', svg_doc(W, H, '\n'.join(b), 'One cell of the Escalante map of March 1, 1997, the wells around it, and the kriging weight of each'))

models()
one_cell()
