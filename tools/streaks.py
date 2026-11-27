# -*- coding: utf-8 -*-
"""Brush-slash ("žaibas") SVG generator, inspired by the yellow speed streaks on the club's mural.
Each streak is a band of long, thin, overlapping rhombi: dense in the middle, jagged at both ends."""
import math, random


def _spikes(rnd, n, cx, cy, ang, band, lmin, lmax, wmin, wmax, back):
    dx, dy = -math.cos(ang), math.sin(ang)      # direction of the tips (down-left)
    nx, ny = -dy, dx                              # perpendicular
    out = []
    for _ in range(n):
        off = rnd.gauss(0, band / 2.6)
        st = rnd.uniform(-back, back)
        px, py = cx + nx * off + dx * st, cy + ny * off + dy * st
        L = rnd.uniform(lmin, lmax) * (1 - min(abs(off) / band, .9) * .55)
        L2 = rnd.uniform(.12, .38) * L
        w = rnd.uniform(wmin, wmax) * (1 - min(abs(off) / band, .9) * .6)
        bend = rnd.uniform(-.06, .06)
        pts = [(px - dx * L2, py - dy * L2),
               (px + nx * w / 2, py + ny * w / 2),
               (px + dx * L + nx * L * bend, py + dy * L + ny * L * bend),
               (px - nx * w / 2, py - ny * w / 2)]
        out.append('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z')
    return ''.join(out)


def streak(seed=1, main='var(--acc)', dark='#141414', grey='#8E8C86', cls='streak', w=640, h=360,
           angle=28, n=70, band=None, flip=False):
    rnd = random.Random(seed)
    a = math.radians(angle)
    cx, cy = w * .74, h * .4
    band = band or h * .34
    m = _spikes(rnd, n, cx, cy, a, band, w * .3, w * .66, 6, 28, w * .07)
    d1 = _spikes(rnd, 7, cx + 18, cy - band * .72, a, band * .25, w * .25, w * .55, 3, 9, w * .1)
    d2 = _spikes(rnd, 6, cx - 30, cy + band * .78, a, band * .25, w * .2, w * .5, 2, 7, w * .1)
    tf = f' style="transform:scaleX(-1)"' if flip else ''
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false"{tf}>'
            f'<path d="{d1}" fill="{grey}"/><path d="{m}" fill="{main}"/><path d="{d2}" fill="{dark}"/></svg>')
