#!/usr/bin/env python3
"""Build the three exact vector editions of the convex-window proof diagram."""
from html import escape
from pathlib import Path

PW, PH, GAP = 214, 159, 10
INK = (38, 54, 65)
MUTED = (62, 79, 91)
BORDER = (193, 205, 212)
CORE = (223, 237, 248)
GRID = (118, 151, 175)
PLUS = (198, 229, 218)
DEEP_PLUS = (224, 240, 233)
MINUS = (239, 209, 195)
DEEP_MINUS = (248, 230, 219)
TAIL = (250, 231, 205)
ACCENT = (180, 95, 55)
GREEN = (17, 103, 85)
WHITE = (255, 255, 255)


def figure(stack=False):
    """Use one set of geometric primitives for PDF, side-by-side SVG and stacked SVG."""
    ops = []
    xoff = yoff = 0

    def transform(points):
        return [(x + xoff, y + yoff) for x, y in points]

    def fill(points, color):
        ops.append(("polygon", transform(points), color))

    def stroke(points, color=INK, width=.9, dash=()):
        ops.append(("line", transform(points), color, width, dash))

    def label(x, y, value, size=9.6, color=INK, bold=False):
        ops.append(("text", x + xoff, y + yoff, value, size, color, bold))

    def rect(x0, y0, x1, y1, color=None, edge=None, width=.9, dash=()):
        p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        if color is not None:
            fill(p, color)
        if edge is not None:
            stroke(p + p[:1], edge, width, dash)

    def panel(title, subtitle):
        rect(.6, .6, PW - .6, PH - .6, WHITE, BORDER, .8)
        label(13, 20, title, 13, INK, True)
        label(13, 36, subtitle, 9.6, MUTED)

    panel("Axis-aligned box", "Tile the core, then recurse on the tail")
    rect(15, 51, 123, 123, CORE)
    for x in range(33, 123, 18):
        stroke([(x, 51), (x, 123)], GRID, .55)
    for y in range(69, 123, 18):
        stroke([(15, y), (123, y)], GRID, .55)
    rect(123, 51, 136, 123, TAIL)
    stroke([(123, 51), (123, 123)], ACCENT, .9)
    rect(15, 51, 136, 123, edge=INK, width=.85)
    stroke([(140, 87), (153, 87)], ACCENT, .9)
    fill([(153, 87), (149, 85), (149, 89)], ACCENT)
    rect(157, 51, 192, 123, CORE)
    for x in [165.75, 174.5, 183.25]:
        stroke([(x, 51), (x, 121)], GRID, .55)
    for y in [59.75, 68.5, 77.25, 86, 94.75, 103.5, 112.25]:
        stroke([(157, y), (192, y)], GRID, .55)
    rect(157, 121, 192, 123, TAIL)
    stroke([(157, 121), (192, 121)], ACCENT, .65)
    rect(157, 51, 192, 123, edge=INK, width=.85)
    label(155, 45, "child enlarged", 8.2, MUTED)
    for x, c, title in [(15, CORE, "cube core"), (91, TAIL, "first tail")]:
        rect(x, 139, x + 12, 149, c, BORDER, .5)
        label(x + 16, 148, title, 9.5, MUTED)

    if stack:
        yoff = PH + GAP
    else:
        xoff = PW + GAP
    panel("Sloping boundary patch", "Opposite layers cancel on whole columns")

    def f(x):
        return 110 - .25 * (x - 20)

    lo, hi = 20, 193
    for shift0, shift1, c in [(-24, -12, DEEP_MINUS), (-12, -6, MINUS),
                               (6, 12, PLUS), (12, 24, DEEP_PLUS)]:
        fill([(lo, f(lo) + shift0), (hi, f(hi) + shift0),
              (hi, f(hi) + shift1), (lo, f(lo) + shift1)], c)
    stroke([(lo, f(lo)), (hi, f(hi))], GREEN, 1.65)
    rect(80, 48, 144, 112, edge=INK, width=1.05, dash=(3.0, 2.45))
    # One column is cut by the bottom face; the other contains both complete signed pairs.
    stroke([(87, f(87) - 24), (87, 112)], ACCENT, 1.15)
    stroke([(137, f(137) - 24), (137, f(137) + 24)], GREEN, 1.15)
    label(149, 56, "test cube", 8.7, MUTED)
    for x, c, title in [(15, PLUS, "+ inside"), (109, MINUS, "- outside")]:
        rect(x, 139, x + 12, 149, c, BORDER, .5)
        label(x + 16, 148, title, 9.5, MUTED)
    return (PW, 2 * PH + GAP, ops) if stack else (2 * PW + GAP, PH, ops)


def svg(stack=False):
    width, height, ops = figure(stack)
    color = lambda col: "#%02x%02x%02x" % col
    coords = lambda pts: " ".join(f"{x:g},{y:g}" for x, y in pts)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        '<title id="title">Two ways to count inside convex windows</title>',
        '<desc id="description">An axis-aligned box is split into a cubical core and a thin remainder. In a sloping patch, signed layers cancel along a column unless a face of the test cube cuts the layers.</desc>',
    ]
    for item in ops:
        if item[0] == "polygon":
            _, pts, col = item
            out.append(f'<polygon points="{coords(pts)}" fill="{color(col)}"/>')
        elif item[0] == "line":
            _, pts, col, w, dash = item
            da = f' stroke-dasharray="{" ".join(map(str, dash))}"' if dash else ""
            out.append(f'<polyline points="{coords(pts)}" fill="none" stroke="{color(col)}" stroke-width="{w:g}" stroke-linejoin="round"{da}/>')
        else:
            _, x, y, content, sz, col, bold = item
            out.append(f'<text x="{x:g}" y="{y:g}" fill="{color(col)}" font-family="Arial, Helvetica, sans-serif" font-size="{sz:g}" font-weight="{700 if bold else 400}">{escape(content)}</text>')
    return ("\n".join(out + ["</svg>"]) + "\n").encode()


def pdf():
    width, height, ops = figure()
    rgb = lambda col: " ".join(f"{v / 255:.5f}" for v in col)

    def path(pts):
        return " ".join(f'{x:g} {height-y:g} {"l" if i else "m"}'
                        for i, (x, y) in enumerate(pts))

    commands = []
    for item in ops:
        if item[0] == "polygon":
            _, pts, c = item
            commands.append(f"{rgb(c)} rg {path(pts)} h f")
        elif item[0] == "line":
            _, pts, c, w, dash = item
            setting = " ".join(map(str, dash))
            commands.append(f"{rgb(c)} RG {w:g} w [{setting}] 0 d 1 j {path(pts)} S")
        else:
            _, x, y, value, sz, c, bold = item
            value = value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            commands.append(f'{rgb(c)} rg BT /{"F2" if bold else "F1"} {sz:g} Tf 1 0 0 1 {x:g} {height-y:g} Tm ({value}) Tj ET')
    data = ("\n".join(commands) + "\n").encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] "
         "/Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>").encode(),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
        f"<< /Length {len(data)} >>\nstream\n".encode() + data + b"endstream",
    ]
    buffer = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    locations = []
    for i, obj in enumerate(objects, 1):
        locations.append(len(buffer))
        buffer += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(buffer)
    buffer += f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode()
    for location in locations:
        buffer += f"{location:010d} 00000 n \n".encode()
    buffer += (f"trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\n"
               f"startxref\n{xref}\n%%EOF\n").encode()
    return bytes(buffer)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent
    for name, data in {"convex-window-methods.pdf": pdf(),
                       "convex-window-methods.svg": svg(),
                       "convex-window-methods-stack.svg": svg(True)}.items():
        (out / name).write_bytes(data)
