"""Draw the two kriging figures of Interpolation Methods: the three variogram models, and the weights at one cell.

    python3 kriging.py

Uses the app's models with its default settings, written as variograms (services/kriging.ts has them as covariances, which give the same
weights), and the range and sill it takes for Escalante Valley-Beryl-Enterprise, 19.4 km and 1,717 square feet. The wells of the second
figure are made up. Uses the helpers of diagrams.py; needs numpy.

  kriging-models.png    the exponential, spherical and Gaussian curves against distance
  kriging-weights.png   four wells around one cell, and the weight of each
"""
import numpy as np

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


def one_cell():
    W, H, s = 940, 330, 27        # s: pixels in a km
    cx, cy = 440, 165
    turn = np.radians(9)
    wells = {'A': (5, 0), 'B': (-5 * np.cos(turn), 5 * np.sin(turn)), 'C': (-5 * np.cos(turn), -5 * np.sin(turn)), 'D': (10, 1)}
    w = dict(zip(wells, weights(np.array(list(wells.values())))))
    print({k: round(float(v), 3) for k, v in w.items()})
    assert abs(sum(w.values()) - 1) < 1e-9
    b = [f'<circle cx="{cx}" cy="{cy}" r="{5 * s}" fill="{C["sky"]}" stroke="{C["gray"]}" stroke-width="1.2" stroke-dasharray="5 5"/>',
         text(cx, cy - 5 * s + 24, '5 km from the cell', size=13, anchor='middle', fill='gray', italic=True)]
    at = {k: (cx + x * s, cy - y * s) for k, (x, y) in wells.items()}
    for k in 'ABC':
        b.append(line(cx, cy, *at[k], 'blue', 14 * w[k], opacity=.55))
    b += [f'<rect x="{cx - 9}" y="{cy - 9}" width="18" height="18" fill="{C["orange"]}" stroke="white" stroke-width="2"/>',
          text(cx, cy + 32, 'the cell', size=14, anchor='middle', weight='bold', fill='navy')]
    for k, (x, y) in at.items():
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{C["blue"]}" stroke="white" stroke-width="2"/>')
    pct = {k: f'{100 * v:.0f}%' for k, v in w.items()}
    for k, dx, dy, anchor in (('A', 15, 5, 'start'), ('B', -15, 1, 'end'), ('C', -15, 9, 'end'), ('D', 15, 5, 'start')):
        x, y = at[k]
        b.append(text(x + dx, y + dy, f'{k}: {pct[k]}', size=17, anchor=anchor, weight='bold', fill='navy'))
    b += [text(at['B'][0] - 15, at['B'][1] - 26, 'side by side, so they share', size=14, anchor='end', italic=True),
          text(at['D'][0] - 8, at['D'][1] - 22, 'behind A, so it adds little', size=14, italic=True)]
    save('kriging-weights', svg_doc(W, H, '\n'.join(b), 'The kriging weights of four wells at one cell'))


models()
one_cell()
