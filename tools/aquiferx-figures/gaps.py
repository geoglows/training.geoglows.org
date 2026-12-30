"""Draw gap-map.png for Running a Spatial Analysis: a made-up example.

    python3 gaps.py

Nothing is read from the sample data. Writes an editable SVG to docs/static/images/aquiferx/diagrams/ and a 2x PNG next to the
pages' other images, with the helpers of diagrams.py.

  gap-map.png        a cross section of one map with a well's last reading held, and without it: a false rise
"""
import numpy as np

from diagrams import C, line, path, save, svg_doc, text


def dot(x, y, r=5, col='navy'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{C[col]}" stroke="white" stroke-width="1.5"/>'


def rect(x, y, w, h, fill, opacity=1, stroke='none', dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{C.get(fill, fill)}" fill-opacity="{opacity}" '
            f'stroke="{C.get(stroke, stroke)}" stroke-width="1.5"{d}/>')


def poly(xs, ys):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))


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


gap_map()
