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


def chain(p0, p1, p2, link=34, cls='chain', w=1440, h=200, main='#B39B2E', dark='#1C1605', hi='#DCC660',
          slice_=True):
    """A chain of alternating front (ring) and side (bar) links laid along a quadratic curve p0 -> p2 with control p1.
    Inspired by the chain on the club's dog painting: chunky olive-mustard links with dark outlines."""
    def q(t):
        a = (1 - t) ** 2; b = 2 * (1 - t) * t; c = t * t
        return (a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1])
    pts = [q(i / 2000) for i in range(2001)]
    acc, lens = 0, [0]
    for i in range(1, len(pts)):
        acc += math.dist(pts[i - 1], pts[i]); lens.append(acc)
    step = link * .82
    rings, bars = [], []
    k, s = 0, step / 2
    j = 0
    while s < acc:
        while lens[j] < s: j += 1
        x, y = pts[j]; x2, y2 = pts[min(j + 1, len(pts) - 1)]
        ang = math.degrees(math.atan2(y2 - y, x2 - x))
        tf = f'translate({x:.1f} {y:.1f}) rotate({ang:.1f})'
        if k % 2 == 0:
            rx, ry, sw = link * .54, link * .34, link * .17
            rings.append(f'<g transform="{tf}"><ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{dark}" stroke-width="{sw+3:.1f}"/>'
                         f'<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{main}" stroke-width="{sw:.1f}"/>'
                         f'<path d="M{-rx*.7:.1f} {-ry*.72:.1f}Q0 {-ry*1.12:.1f} {rx*.7:.1f} {-ry*.72:.1f}" fill="none" stroke="{hi}" stroke-width="1.6" stroke-linecap="round"/></g>')
        else:
            L, T = link * 1.24, link * .34
            bars.append(f'<g transform="{tf}"><rect x="{-L/2:.1f}" y="{-T/2:.1f}" width="{L:.1f}" height="{T:.1f}" rx="{T/2:.1f}" fill="{main}" stroke="{dark}" stroke-width="2.4"/>'
                        f'<path d="M{-L*.3:.1f} 0H{L*.3:.1f}" stroke="{dark}" stroke-width="1.6" stroke-linecap="round"/>'
                        f'<path d="M{-L*.36:.1f} {-T*.22:.1f}H{L*.1:.1f}" stroke="{hi}" stroke-width="1.2" stroke-linecap="round"/></g>')
        k += 1; s += step
    par = 'xMidYMid slice' if slice_ else 'xMidYMid meet'
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="{par}" aria-hidden="true" focusable="false">'
            + ''.join(bars) + ''.join(rings) + '</svg>')
