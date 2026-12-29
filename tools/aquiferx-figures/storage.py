"""Draw the two figures of Storage Change: the storage coefficient, and the volume between two maps.

    python3 storage.py

The second figure uses the Escalante sample map of 1941 (see dates.py), along the line of the Cross Sections page's pictures (SECTION in
shots.mjs). A year's fall there averages under 1 ft, too thin to see, so the next map is drawn FALL of the way down to the 1999 map. Uses the helpers of diagrams.py; needs numpy and scipy.

  storage-coefficient.png   a block of ground, and the water that drains from it at a storage coefficient of 0.1
  storage-volume.png        a map with a line across it, and the water tables of that map and the next along the line, with the space between them
"""
import json

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from shapely.geometry import shape

import dates
from dates import SET, UTAH, color
from diagrams import C, Projection, line, path, save, svg_doc, text

A, B = (-113.808, 37.740), (-113.408, 37.856)
WATER, DRAINED = '#4299e1', '#f6ad55'
FALL = .5
dates.LOW, dates.HIGH = 5070, 5217      # ft, the ends of the app's color scale for these maps, as in map-view.webp


def arrow(x1, y1, x2, y2, col='navy', w=2.5, head=11):
    a = np.arctan2(y2 - y1, x2 - x1); ux, uy = np.cos(a), np.sin(a)
    bx, by = x2 - head * ux, y2 - head * uy
    return line(x1, y1, bx, by, col, w) + path(f'M{bx - .55 * head * uy:.1f},{by + .55 * head * ux:.1f} L{bx + .55 * head * uy:.1f},{by - .55 * head * ux:.1f} L{x2:.1f},{y2:.1f} Z', col, 1, col)


def slab(x, y, w, h, dx, dy, front, top, side, edge):
    """A box: its front face w by h with the top left corner at x, y, and its depth drawn dx to the right and dy up."""
    P = lambda pts, fill: path('M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + ' Z', edge, 1.4, fill)
    return [P([(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)], top), P([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y - dy + h), (x + w, y + h)], side),
            P([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], front)]


def dots(rng, w, h, share, clear=None):
    """Circles that cover a share of a w by h face without touching, leaving the box clear (x0, y0, x1, y1) free for a label."""
    out, area = [], 0
    while area < share * w * h:
        r, best = rng.uniform(2.2, 4.2), None
        for _ in range(12):       # of 12 random places, the one farthest from the other dots, so they spread evenly
            x, y = rng.uniform(r + 2.5, w - r - 2.5), rng.uniform(r + 2.5, h - r - 2.5)
            if clear and clear[0] - r < x < clear[2] + r and clear[1] - r < y < clear[3] + r:
                continue
            room = min((np.hypot(x - a, y - b) - q for a, b, q in out), default=1e9) - r
            if room > 2.5 and (best is None or room > best[0]):
                best = (room, x, y)
        if best:
            out.append((best[1], best[2], r)); area += np.pi * r * r
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>' for x, y, r in out)


def coefficient():
    W, H = 940, 240
    w, h, dx, dy, y = 250, 110, 90, 55, 72
    x1, x2, D, share = 95, 555, 125, .1       # D: the depth of the box on the scale of its front
    b = slab(x1, y, w, h, dx, dy, '#ead9b5', '#f3e8cf', '#dcc79a', '#8c7545')
    # The water, as dots over a tenth of each face, drawn flat and then slanted onto it
    rng = np.random.default_rng(7)
    mid = (w / 2, D / 2)
    for m, face in (((1, 0, 0, 1, x1, y), dots(rng, w, h, share)),
                    ((1, 0, dx / D, -dy / D, x1, y), dots(rng, w, D, share, (mid[0] - 34, mid[1] - 26, mid[0] + 34, mid[1] + 26))),
                    ((dx / D, -dy / D, 0, 1, x1 + w, y), dots(rng, D, h, share))):
        b.append(f'<g transform="matrix({" ".join(f"{v:.4f}" for v in m)})" fill="{WATER}">{face}</g>')
    b += [line(x1 - 22, y + 2, x1 - 22, y + h - 2, 'darkgray', 1.5), line(x1 - 28, y, x1 - 16, y, 'darkgray', 1.5), line(x1 - 28, y + h, x1 - 16, y + h, 'darkgray', 1.5),
          text(x1 - 34, y + h / 2 + 5, '1 ft', size=15, anchor='end', weight='bold', fill='navy')]
    b += [text(x1 + (w + dx) / 2, y - dy / 2 + 5, '1 acre', size=15, anchor='middle', weight='bold', fill='navy')]
    b += [text(x1 + w / 2, y + h + 32, 'The water that can drain, 10% of the ground', size=15, anchor='middle')]
    b += [arrow(x1 + w + dx + 25, y + h / 2 - 5, x2 - 25, y + h / 2 - 5)]
    t = share * h
    b += slab(x2, y + h - t, w, t, dx, dy, WATER, '#90cdf4', '#3182ce', '#2b6cb0')
    b += [text(x2 + (w + dx) / 2, y + h - t - dy / 2 + 5, '0.1 acre-ft', size=15, anchor='middle', weight='bold', fill='navy'),
          text(x2 + w / 2, y + h + 32, 'The same water by itself', size=15, anchor='middle')]
    save('storage-coefficient', svg_doc(W, H, '\n'.join(b), 'A block of ground 1 ft thick over 1 acre with the water that can drain as blue dots, and the same water by itself, 0.1 acre-ft'))


def volume():
    g = SET['grid']; nx, ny = g['nx'], g['ny']
    frames = {f['date'][:4]: np.array([np.nan if v is None else v for v in f['values']], float).reshape(ny, nx) for f in SET['frames']}
    lng, lat = g['minLng'] + (np.arange(nx) + .5) * g['dx'], g['minLat'] + (np.arange(ny) + .5) * g['dy']
    t = np.linspace(0, 1, 201)
    along = np.column_stack([A[1] + t * (B[1] - A[1]), A[0] + t * (B[0] - A[0])])
    z = {y: RegularGridInterpolator((lat, lng), frames[y])(along) for y in ('1941', '1999')}
    assert not any(np.isnan(v).any() for v in z.values()), 'the line leaves the maps'
    print({y: (round(float(v[0])), round(float(v[-1])), round(float(v.min()))) for y, v in z.items()})
    z = {'one': z['1941'], 'next': z['1941'] - FALL * (z['1941'] - z['1999'])}
    a, c = frames['1941'], frames['1999']; ok = ~np.isnan(a) & ~np.isnan(c)
    area = np.cos(np.radians(lat))[:, None] * ok
    print('mean fall', round(float((np.where(ok, a - c, 0) * area).sum() / area.sum()), 1), 'ft')

    aquifer = next(f for f in json.loads((UTAH / 'aquifers.geojson').read_text())['features'] if str(f['properties'].get('aquifer_id')) == str(SET['aquiferId']))
    outline = shape(aquifer['geometry'])
    W, H = 940, 375
    b = [text(190, 26, 'A map of the water table', size=16, anchor='middle', weight='bold', fill='navy')]
    m = Projection(outline.bounds, (30, 45, 320, 310))
    for i, v in enumerate(frames['1941'].ravel()):
        if np.isnan(v) or not g['mask'][i]:
            continue
        r, k = divmod(i, nx)
        px, py = m(g['minLng'] + k * g['dx'], g['minLat'] + (r + 1) * g['dy']); qx, qy = m(g['minLng'] + (k + 1) * g['dx'], g['minLat'] + r * g['dy'])
        b.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{qx - px + .3:.2f}" height="{qy - py + .3:.2f}" fill="{color(v)}"/>')
    b.append(path(m.d(outline), 'darkgray', 1.4))
    (ax, ay), (bx, by) = m(*A), m(*B)
    b += [line(ax, ay, bx, by, 'white', 6), line(ax, ay, bx, by, 'black', 3)]
    for t_, x, y, anchor in (('A', ax - 8, ay + 6, 'end'), ('A′', bx + 8, by + 6, 'start')):
        halo = text(x, y, t_, size=18, anchor=anchor, weight='bold', fill='white')
        b += [halo.replace('<text ', '<text stroke="white" stroke-width="5" stroke-linejoin="round" '), text(x, y, t_, size=18, anchor=anchor, weight='bold', fill='black')]
    # The section
    x0, x1, y0, y1 = 430, 900, 75, 255
    lo, hi = min(v.min() for v in z.values()), max(v.max() for v in z.values())
    X = x0 + t * (x1 - x0); Y = {y: y1 - (v - lo) / (hi - lo) * (y1 - y0) for y, v in z.items()}
    P = lambda y, rev=False: ' L'.join(f'{p:.1f},{q:.1f}' for p, q in (list(zip(X, Y[y]))[::-1] if rev else zip(X, Y[y])))
    b.append(text((x0 + x1) / 2, 26, 'The water table from A to A′', size=16, anchor='middle', weight='bold', fill='navy'))
    b += [f'<path d="M{P("one")} L{P("next", True)} Z" fill="{DRAINED}"/>', path('M' + P('one'), 'blue', 3.5), path('M' + P('next'), 'blue', 3.5, dash='9 7')]
    mid = lambda f, y: float(np.interp(f, t, Y[y]))
    f = .62
    b += [text(x0 + f * (x1 - x0), mid(f, 'one') - 16, 'This map', size=15, weight='bold', fill='blue')]
    f = .62
    b += [text(x0 + f * (x1 - x0), mid(f, 'next') + 30, 'The next map', size=15, weight='bold', fill='blue')]
    f = .3; yy = (mid(f, 'one') + mid(f, 'next')) / 2
    b += [text(x0 + f * (x1 - x0), yy + 5, 'volume', size=17, anchor='middle', weight='bold', fill='#7b341e')]
    b += [text(x0 - 12, (Y['one'][0] + Y['next'][0]) / 2 + 6, 'A', size=18, anchor='end', weight='bold', fill='black'),
          text(x1 + 10, (Y['one'][-1] + Y['next'][-1]) / 2 + 6, 'A′', size=18, weight='bold', fill='black')]
    b.append(text((x0 + x1) / 2, H - 14, 'The fall is drawn larger than it is.', size=13, anchor='middle', fill='gray'))
    b.append(text((x0 + x1) / 2, H - 42, 'Change in storage = volume × storage coefficient', size=17, anchor='middle', weight='bold', fill='navy'))
    save('storage-volume', svg_doc(W, H, '\n'.join(b), 'A map of the water table with a line from A to A′, and the water tables of this map and the next along the line'))


coefficient()
volume()
