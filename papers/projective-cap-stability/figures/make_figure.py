#!/usr/bin/env python3
"""Draw two meridional sections of the complementary reference cones."""
from math import cos, radians, sin
from pathlib import Path

width, height = 798, 255
ink, muted, line = "#182630", "#415764", "#a9b5b7"
teal, teal_fill = "#1a6467", "#e4f2f1"
ochre, ochre_fill = "#8b522c", "#faf0e2"
items = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
    '<title id="title">Dual projective caps before and after axial scaling</title>',
    '<desc id="description">Meridional sections of the reference cones, showing one boundary ray of each cone. Axial scaling and its inverse transpose change the openings by reciprocal factors in their tangents. The boundary rays remain perpendicular.</desc>',
    '<rect width="100%" height="100%" fill="white"/>',
]


def path(d, stroke="none", fill="none", thick=1.5):
    items.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{thick}" stroke-linecap="round" stroke-linejoin="round"/>')


def txt(x, y, label, size=20, color=ink, bold=False, italic=False, anchor="start"):
    family = "DejaVu Serif" if italic else "DejaVu Sans"
    weight = "600" if bold else "400"
    style = "italic" if italic else "normal"
    items.append(
        f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-family="{family}" '
        f'font-size="{size}" font-style="{style}" font-weight="{weight}" text-anchor="{anchor}">{label}</text>'
    )


def point(ox, oy, distance, angle):
    angle = radians(angle)
    return ox + distance * cos(angle), oy - distance * sin(angle)


def pt(p):
    return f"{p[0]:.2f} {p[1]:.2f}"


def arc(ox, oy, r, a, b):
    # Positive mathematical angle is counterclockwise, hence SVG sweep 0.
    return f'M {pt(point(ox, oy, r, a))} A {r} {r} 0 0 {int(b<a)} {pt(point(ox, oy, r, b))}'


def panel(x, deg, heading, r_label, s_label):
    ox, oy, radius = x + 98, 152, 108
    other = deg - 90
    txt(x + 24, 31, heading, 24, bold=True)
    for endpoint, color, fill in ((deg, teal, teal_fill), (other, ochre, ochre_fill)):
        path(f"M {ox} {oy} L {pt(point(ox, oy, radius, 0))} "
             f"A {radius} {radius} 0 0 {int(endpoint < 0)} "
             f"{pt(point(ox, oy, radius, endpoint))} Z", fill=fill)
        path(arc(ox, oy, radius, 0, endpoint), stroke=color, thick=1.2)
        path(f"M {ox} {oy} L {pt(point(ox, oy, radius, endpoint))}", stroke=color, thick=2.2)
    path(f"M {ox-33} {oy} H {ox+164} m -7 -4 l 7 4 l -7 4", stroke=line, thick=1.6)
    txt(ox + 175, oy + 6, "z", 24, color=muted, italic=True)
    path(arc(ox, oy, 48, 0, deg), stroke=teal, thick=1.9)
    path(arc(ox, oy, 48, 0, other), stroke=ochre, thick=1.9)
    p1, p2 = point(ox, oy, 18, deg), point(ox, oy, 18, other)
    mid = p1[0] + p2[0] - ox, p1[1] + p2[1] - oy
    path(f"M {pt(p1)} L {pt(mid)} L {pt(p2)}", stroke=muted, thick=1.5)
    items.append(f'<circle cx="{ox}" cy="{oy}" r="2.6" fill="{ink}"/>')
    for axis_angle, label, color in ((deg / 2, r_label, teal), (other / 2, s_label, ochre)):
        lx, ly = point(ox, oy, 71, axis_angle)
        txt(lx, ly + 6, label, 23, color=color, italic=True, anchor="middle")


panel(15, 33, "Reference cones", "r", "s")
panel(473, 53, "After axial rescaling", "r′", "s′")
path("M 359 149 H 452 m -9 -5 l 9 5 l -9 5", stroke=muted, thick=1.9)
txt(405, 130, "T, T⁻ᵀ", 23, muted, italic=True, anchor="middle")
items.append("</svg>")
Path(__file__).with_name("complementary-cones.svg").write_text("\n".join(items)+"\n", encoding="utf-8")
