"""Draw map-dates.png for Interpolation Methods: the wells' values on three dates, and the map made from each.

    python3 dates.py

Reads the Escalante sample maps (raster_wte_kriging.json) and the Utah readings from the app repo, ../aquiferx next to this one.
Works out each well's value on a date as the app does (PCHIP, then the first or last reading held), and stops if the number of
wells differs from the one saved with the maps. Uses the helpers of diagrams.py; needs numpy and scipy.
"""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from shapely.geometry import shape

from diagrams import C, Projection, line, path, save, svg_doc, text

UTAH = Path(__file__).resolve().parents[3] / 'aquiferx' / 'public' / 'data' / 'utah'
SET = json.loads((UTAH / 'escalante_valley_beryl_enterprise' / 'raster_wte_kriging.json').read_text())
DATES = ('1941-03-01', '1942-03-01', '1999-03-01')
LOW, HIGH = 5040, 5160           # ft, the ends of the color scale
# The app's default colors (BGYR in components/RasterOverlay.tsx)
STOPS = np.array([[33, 72, 141], [44, 123, 182], [26, 152, 80], [102, 189, 99], [166, 217, 106], [217, 239, 139], [255, 255, 191],
                  [254, 224, 139], [253, 174, 97], [244, 109, 67], [214, 47, 39], [178, 24, 43]], float)


def color(v):
    t = np.clip((v - LOW) / (HIGH - LOW), 0, 1) * (len(STOPS) - 1)
    return 'rgb(%d,%d,%d)' % tuple(round(np.interp(t, range(len(STOPS)), STOPS[:, k])) for k in range(3))


def stamp(s):
    d = datetime.strptime(s, '%m/%d/%Y' if '/' in s else '%Y-%m-%d')
    return d.replace(tzinfo=timezone.utc).timestamp()


def values(dates=DATES):
    """{date: {well id: value}} for the wells of the maps."""
    spans, readings = SET['wellSpans'], {}
    for r in csv.DictReader(open(UTAH / 'data_wte.csv')):
        if r['well_id'] in spans:
            readings.setdefault(r['well_id'], {}).setdefault(stamp(r['date']), []).append(float(r['value']))
    out = {d: {} for d in dates}
    for w, by in readings.items():
        t = np.array(sorted(by)); v = np.array([np.mean(by[x]) for x in t])
        f = PchipInterpolator(t, v)
        for d in dates:
            if spans[w][0] <= d <= spans[w][1]:
                out[d][w] = float(f(np.clip(stamp(d), t[0], t[-1])))
    for d in dates:
        want = next(s['count'] for s in SET['stats'] if s['date'] == d)
        assert len(out[d]) == want, (d, len(out[d]), want)
    return out


def main():
    aquifer = next(f for f in json.loads((UTAH / 'aquifers.geojson').read_text())['features']
                   if str(f['properties'].get('aquifer_id')) == str(SET['aquiferId']))
    outline = shape(aquifer['geometry'])
    where = {w['well_id']: (float(w['long']), float(w['lat'])) for w in csv.DictReader(open(UTAH / 'wells.csv'))}
    g, vals = SET['grid'], values()
    W, pw, ph = 940, 215, 235
    xs, y1, y2 = (110, 365, 715), 62, 352
    H = y2 + ph + 62
    b = [text(20, y1 + ph / 2 - 8, 'Values at', size=14, weight='bold', fill='navy'), text(20, y1 + ph / 2 + 10, 'the wells', size=14, weight='bold', fill='navy'),
         text(20, y2 + ph / 2, 'The map', size=14, weight='bold', fill='navy')]
    for x, d in zip(xs, DATES):
        mid = x + pw / 2
        b += [text(mid, 26, f'March 1, {d[:4]}', size=17, anchor='middle', weight='bold', fill='navy'),
              text(mid, 47, f'{len(vals[d])} wells', size=13, anchor='middle')]
        top = Projection(outline.bounds, (x, y1, pw, ph))
        b.append(path(top.d(outline), 'gray', 1.2, 'sky'))
        for w, v in sorted(vals[d].items()):
            cx, cy = top(*where[w])
            b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{color(v)}" stroke="{C["darkgray"]}" stroke-width="0.6"/>')
        ay = y1 + ph + 10
        b += [line(mid, ay, mid, ay + 28, 'navy', 2.5), path(f'M{mid - 6:.1f},{ay + 24} L{mid + 6:.1f},{ay + 24} L{mid:.1f},{ay + 36} Z', 'navy', 1, 'navy')]
        low = Projection(outline.bounds, (x, y2, pw, ph))
        frame = next(f['values'] for f in SET['frames'] if f['date'] == d)
        for i, v in enumerate(frame):
            if v is None or not g['mask'][i]:
                continue
            r, c = divmod(i, g['nx'])
            px, py = low(g['minLng'] + c * g['dx'], g['minLat'] + (r + 1) * g['dy'])
            qx, qy = low(g['minLng'] + (c + 1) * g['dx'], g['minLat'] + r * g['dy'])
            b.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{qx - px + .3:.2f}" height="{qy - py + .3:.2f}" fill="{color(v)}"/>')
        b.append(path(low.d(outline), 'darkgray', 1.4))
    gap = (xs[1] + pw + xs[2]) / 2
    for y in (y1 + ph / 2, y2 + ph / 2):
        b += [f'<circle cx="{gap + k * 14:.1f}" cy="{y:.1f}" r="3.2" fill="{C["gray"]}"/>' for k in (-1, 0, 1)]
    # Color scale
    sx, sy, sw = 330, H - 34, 280
    b.append('<defs><linearGradient id="scale">' + ''.join(f'<stop offset="{k / (len(STOPS) - 1):.3f}" stop-color="rgb({int(s[0])},{int(s[1])},{int(s[2])})"/>'
                                                          for k, s in enumerate(STOPS)) + '</linearGradient></defs>')
    b += [f'<rect x="{sx}" y="{sy}" width="{sw}" height="12" fill="url(#scale)"/>',
          text(sx - 10, sy + 11, f'{LOW:,} ft or lower', size=13, anchor='end'), text(sx + sw + 10, sy + 11, f'{HIGH:,} ft or higher', size=13)]
    save('map-dates', svg_doc(W, H, '\n'.join(b), 'The values at the wells on three dates, and the map made from each'))


if __name__ == '__main__':
    main()
