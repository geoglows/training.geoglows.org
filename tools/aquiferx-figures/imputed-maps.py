"""Draw imputed-maps.png for Making Maps from Imputed Data: one date mapped without and with imputation, and the difference.

    python3 imputed-maps.py

Reads imputed-maps.json: the December 1998 maps of the East Side Aquifer from the case study's two sets, and the seven wells with
no readings from 1996 to 2005. It shows the part of the northern end where the maps differ, on a color scale that fits the levels
there. Take them again from the maps the casestudy step of shots.mjs makes if the app's MC+LNN changes.
"""
import json
from pathlib import Path

import numpy as np

import dates
from diagrams import Projection, aquifers, path, save, svg_doc, text

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / 'imputed-maps.json').read_text())
dates.LOW, dates.HIGH = -100, 0      # ft, the ends of the color scale
MOST = 55                            # ft, the end of the difference's scale
PALE, DARK = np.array([250, 248, 252.]), np.array([74, 20, 134.])
VIEW = (-121.697, 36.637, -121.553, 36.766)     # around the seven wells


def shade(v):
    return 'rgb(%d,%d,%d)' % tuple(np.round(PALE + (DARK - PALE) * np.clip(v / MOST, 0, 1)))


def dot(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="black" stroke="white" stroke-width="1.8"/>'


def main():
    g, outline = D['grid'], next(a for n, a in aquifers.values() if n == 'East Side Aquifer')
    W, H, y0, w, h = 940, 450, 46, 290, 324
    without, with_ = D['measurements'], D['imputed']
    difference = [None if p is None or q is None else q - p for p, q in zip(without, with_)]
    b = []
    for k, (values, fill, name) in enumerate(((without, dates.color, 'Without imputation'), (with_, dates.color, 'With imputation'),
                                              (difference, shade, 'How much higher with imputation'))):
        x = 12 + k * (w + 23)
        b.append(f'<clipPath id="map{k}"><rect x="{x}" y="{y0}" width="{w}" height="{h}"/></clipPath>')
        b.append(text(x + w / 2, 28, name, size=16, anchor='middle', weight='bold', fill='navy'))
        m = Projection(VIEW, (x, y0, w, h))
        b.append(f'<g clip-path="url(#map{k})">')
        for i, v in enumerate(values):
            if v is None or not g['mask'][i]:
                continue
            r, c = divmod(i, g['nx'])
            px, py = m(g['minLng'] + c * g['dx'], g['minLat'] + (r + 1) * g['dy'])
            qx, qy = m(g['minLng'] + (c + 1) * g['dx'], g['minLat'] + r * g['dy'])
            b.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{qx - px + .3:.2f}" height="{qy - py + .3:.2f}" fill="{fill(v)}"/>')
        b.append(path(m.d(outline), 'darkgray', 1.6) + '</g>')
        b += [dot(*m(*p)) for p in D['wells'].values()]
    n, sy = len(dates.STOPS) - 1, y0 + h + 22
    b.append('<defs><linearGradient id="scale">' + ''.join(f'<stop offset="{k / n:.3f}" stop-color="rgb({int(s[0])},{int(s[1])},{int(s[2])})"/>'
                                                          for k, s in enumerate(dates.STOPS)) + '</linearGradient>'
             f'<linearGradient id="more"><stop offset="0" stop-color="{shade(0)}"/><stop offset="1" stop-color="{shade(MOST)}"/></linearGradient></defs>')
    b += [f'<rect x="190" y="{sy}" width="230" height="12" fill="url(#scale)"/>', text(180, sy + 11, f'−{-dates.LOW} ft', size=13, anchor='end'),
          text(430, sy + 11, f'{dates.HIGH} ft or higher', size=13),
          f'<rect x="700" y="{sy}" width="150" height="12" fill="url(#more)" stroke="#cbd5e1" stroke-width="0.8"/>',
          text(690, sy + 11, '0 ft', size=13, anchor='end'), text(860, sy + 11, f'{MOST} ft', size=13),
          dot(320, sy + 42), text(335, sy + 47, 'Well with no readings from 1996 to 2005', size=14)]
    save('imputed-maps', svg_doc(W, H, '\n'.join(b), 'Part of the East Side Aquifer in December 1998, mapped without and with imputation, and the difference'))
    a, c = (np.array([np.nan if v is None else v for v in D[k]], float) for k in ('measurements', 'imputed'))
    print('largest difference', round(float(np.nanmax(np.abs(c - a))), 1), 'ft')


if __name__ == '__main__':
    main()
