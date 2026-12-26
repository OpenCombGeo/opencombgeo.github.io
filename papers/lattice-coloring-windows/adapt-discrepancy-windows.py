#!/usr/bin/env python3
"""Reflow the original discrepancy diagram for narrow HTML readers.

The two original vector panels are repositioned vertically with larger
type. Their geometry and label wording remain the same.
"""
from pathlib import Path
from xml.etree import ElementTree as ET

d = Path(__file__).resolve().parent
ns = "http://www.w3.org/2000/svg"
ET.register_namespace("", ns)
tag = lambda name: f"{{{ns}}}{name}"
original = ET.parse(d / "discrepancy-windows.svg").getroot()
assert original.attrib["viewBox"] == "0 0 444 184"
out = ET.Element(tag("svg"), dict(original.attrib))
out.attrib.update({"width": "252", "height": "409", "viewBox": "0 0 227 368"})
panels = [
    ET.Element(tag("g")),
    ET.Element(tag("g"), {"transform": "translate(-217 184)"}),
]
for child in original:
    if child.tag in {tag("title"), tag("desc")}:
        out.append(child)
        continue
    xs = (
        [float(child.get("x"))]
        if child.tag == tag("text")
        else [float(p.split(",")[0]) for p in child.get("points").split()]
    )
    assert max(xs) < 217 or min(xs) > 217
    if child.tag == tag("text"):
        size = int(child.get("font-size"))
        child.set("font-size", str(size + (2 if size == 10 else 1)))
    panels[int(min(xs) > 217)].append(child)
for panel in panels:
    out.append(panel)
ET.indent(out, space="  ")
(d / "discrepancy-windows-mobile.svg").write_bytes(
    ET.tostring(out, encoding="utf-8") + b"\n"
)
