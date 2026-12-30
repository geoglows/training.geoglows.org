"""Draw two figures for Making Maps from Imputed Data: imputed-maps.png, one date mapped without and with imputation, and the
difference; and imputed-wells.png, the readings, PCHIP curve and filled record of two of the wells on it.

    python3 imputed-maps.py

Reads imputed-maps.json: the December 1998 maps of the East Side Aquifer from the case study's two sets, and the seven wells with
no readings from 1996 to 2005. It shows the part of the northern end where the maps differ, on a color scale that fits the levels
there. The two wells' readings and filled records come from the same case study. Take them again from the maps the casestudy step of shots.mjs makes if the app's MC+LNN changes.
"""
import json
from datetime import date
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

import dates
from diagrams import C, FONT, Projection, aquifers, line, path, save, svg_doc, text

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
                                              (difference, shade, 'Difference'))):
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
        for letter, one in D['series'].items():
            px, py = m(*D['wells'][one['well']])
            b.append(f'<text x="{px - 11:.1f}" y="{py + 5:.1f}" font-family="{FONT}" font-size="15" font-weight="bold" text-anchor="end" '
                     f'fill="black" stroke="white" stroke-width="3.5" paint-order="stroke">{letter}</text>')
    n, sy = len(dates.STOPS) - 1, y0 + h + 22
    b.append('<defs><linearGradient id="scale">' + ''.join(f'<stop offset="{k / n:.3f}" stop-color="rgb({int(s[0])},{int(s[1])},{int(s[2])})"/>'
                                                          for k, s in enumerate(dates.STOPS)) + '</linearGradient>'
             f'<linearGradient id="more"><stop offset="0" stop-color="{shade(0)}"/><stop offset="1" stop-color="{shade(MOST)}"/></linearGradient></defs>')
    b += [f'<rect x="190" y="{sy}" width="230" height="12" fill="url(#scale)"/>', text(180, sy + 11, f'−{-dates.LOW} ft', size=13, anchor='end'),
          text(430, sy + 11, f'{dates.HIGH} ft or higher', size=13),
          f'<rect x="690" y="{sy}" width="140" height="12" fill="url(#more)" stroke="#cbd5e1" stroke-width="0.8"/>',
          text(680, sy + 11, '0 ft', size=13, anchor='end'), text(840, sy + 11, f'{MOST} ft higher', size=13),
          dot(320, sy + 42), text(335, sy + 47, 'Well with no readings from 1996 to 2005', size=14)]
    save('imputed-maps', svg_doc(W, H, '\n'.join(b), 'Part of the East Side Aquifer in December 1998, mapped without and with imputation, and the difference'))
    a, c = (np.array([np.nan if v is None else v for v in D[k]], float) for k in ('measurements', 'imputed'))
    print('largest difference', round(float(np.nanmax(np.abs(c - a))), 1), 'ft')


def year(day):
    d = date.fromisoformat(day)
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


def wells():
    W, H, top, bottom, w = 940, 370, 88, 318, 385
    x0, x1, at = 1994, 2010, year(D['date'])
    b = [f'<circle cx="66" cy="22" r="4.5" fill="{C["navy"]}"/>', text(78, 27, 'Readings', size=14),
         line(180, 22, 212, 22, 'orange', 2.8), text(220, 27, 'PCHIP curve, without imputation', size=14),
         line(480, 22, 512, 22, 'blue', 2.6), text(520, 27, 'Filled record, with imputation', size=14)]
    for (letter, one), L in zip(D['series'].items(), (60, 535)):
        X = lambda t: L + (np.asarray(t) - x0) / (x1 - x0) * w
        r = [(year(t), v) for t, v in one['readings']]
        shown = [(t, v) for t, v in r if x0 <= t <= x1]
        lo = 20 * np.floor(min(v for _, v in shown) / 20); hi = 20 * np.ceil(max(v for _, v in shown) / 20)
        Y = lambda v: bottom - (np.asarray(v) - lo) / (hi - lo) * (bottom - top)
        curve = PchipInterpolator(*zip(*r))
        ga, gb = max(t for t, _ in r if t < at), min(t for t, _ in r if t > at)
        b.append(f'<rect x="{X(ga):.1f}" y="{top}" width="{X(gb) - X(ga):.1f}" height="{bottom - top}" fill="{C["faint"]}"/>')
        b.append(text(L, top - 26, f'Well {letter}', size=16, weight='bold', fill='navy'))
        for v in np.arange(lo, hi + 1, 20):
            b += [line(L, Y(v), L + w, Y(v), 'lightgray', 1), text(L - 7, Y(v) + 4, f'{v:.0f}'.replace('-', '−'), size=12, anchor='end', fill='gray')]
        b.append(line(L, bottom, L + w, bottom, 'gray', 1))
        for t in range(x0, x1 + 1, 4):
            b += [line(X(t), bottom, X(t), bottom + 5, 'gray', 1), text(X(t), bottom + 20, t, size=12, anchor='middle', fill='gray')]
        b.append(line(X(at), top - 6, X(at), bottom, 'darkgray', 1.4, '5 4'))
        b.append(text(X(at), top - 12, 'December 1998', size=13, anchor='middle', italic=True))
        t = np.arange(max(x0, r[0][0]), min(x1, r[-1][0]), 1 / 48)
        b.append(path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(X(t), Y(curve(t)))), 'orange', 2.6))
        b.append(path('M' + ' L'.join(f'{X(year(t)):.1f},{Y(v):.1f}' for t, v in one['filled']), 'blue', 2.2))
        b += [f'<circle cx="{X(t):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{C["navy"]}" stroke="white" stroke-width="1.2"/>' for t, v in shown]
        filled = np.interp(at, [year(t) for t, _ in one['filled']], [v for _, v in one['filled']])
        print('Well', letter, one['well'], 'gap', round(ga, 2), round(gb, 2), 'December 1998: curve', round(float(curve(at)), 1), 'filled', round(float(filled), 1))
    b.append(f'<text transform="translate(16 {(top + bottom) / 2:.0f}) rotate(-90)" font-family="{FONT}" font-size="12" text-anchor="middle" '
             f'fill="{C["gray"]}">Water table elevation (ft)</text>')
    save('imputed-wells', svg_doc(W, H, '\n'.join(b), 'Two wells with no readings from August 1996 to August 2005: the PCHIP curve stays at the August level, and the filled record rises every winter'))


if __name__ == '__main__':
    main()
    wells()
