"""Draw imputed-maps.png for Making Maps from Imputed Data: one date mapped from the measurements and from the filled records.

    python3 imputed-maps.py

Reads imputed-maps.json: the December 1998 maps of the East Side Aquifer from the case study's two sets, and the seven wells with
no readings from 1996 to 2005. It shows the northern end, where the maps differ. Take them again from the maps the casestudy step of shots.mjs makes if the app's MC+LNN changes.
"""
import json
from pathlib import Path

import numpy as np

import dates
from diagrams import Projection, aquifers, path, save, svg_doc, text

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / 'imputed-maps.json').read_text())
dates.LOW, dates.HIGH = -100, 60      # ft, the ends of the color scale
VIEW = (-121.70, 36.605, -121.475, 36.777)     # the northern end


def dot(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="black" stroke="white" stroke-width="1.8"/>'


def main():
    g, outline = D['grid'], next(a for n, a in aquifers.values() if n == 'East Side Aquifer')
    W, H, y0, w, h = 940, 520, 46, 420, 400
    b = []
    for x, key, name in ((30, 'measurements', 'From the measurements'), (490, 'imputed', 'From the filled records')):
        b.append(f'<clipPath id="{key}"><rect x="{x}" y="{y0}" width="{w}" height="{h}"/></clipPath>')
        b.append(text(x + w / 2, 28, name, size=17, anchor='middle', weight='bold', fill='navy'))
        m = Projection(VIEW, (x, y0, w, h))
        b.append(f'<g clip-path="url(#{key})">')
        for i, v in enumerate(D[key]):
            if v is None or not g['mask'][i]:
                continue
            r, c = divmod(i, g['nx'])
            px, py = m(g['minLng'] + c * g['dx'], g['minLat'] + (r + 1) * g['dy'])
            qx, qy = m(g['minLng'] + (c + 1) * g['dx'], g['minLat'] + r * g['dy'])
            b.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{qx - px + .3:.2f}" height="{qy - py + .3:.2f}" fill="{dates.color(v)}"/>')
        b.append(path(m.d(outline), 'darkgray', 1.6) + '</g>')
        b += [dot(*m(*p)) for p in D['wells'].values()]
    sx, sy, sw, n = 110, H - 34, 250, len(dates.STOPS) - 1
    b.append('<defs><linearGradient id="scale">' + ''.join(f'<stop offset="{k / n:.3f}" stop-color="rgb({int(s[0])},{int(s[1])},{int(s[2])})"/>'
                                                          for k, s in enumerate(dates.STOPS)) + '</linearGradient></defs>')
    b += [f'<rect x="{sx}" y="{sy}" width="{sw}" height="12" fill="url(#scale)"/>',
          text(sx - 10, sy + 11, f'−{-dates.LOW} ft', size=13, anchor='end'), text(sx + sw + 10, sy + 11, f'{dates.HIGH} ft', size=13),
          dot(560, sy + 6), text(575, sy + 11, 'Well with no readings from 1996 to 2005', size=14)]
    save('imputed-maps', svg_doc(W, H, '\n'.join(b), 'The East Side Aquifer in December 1998, mapped from the measurements and from the filled records'))
    a, c = (np.array([np.nan if v is None else v for v in D[k]], float) for k in ('measurements', 'imputed'))
    print('largest difference', round(float(np.nanmax(np.abs(c - a))), 1), 'ft')


if __name__ == '__main__':
    main()
