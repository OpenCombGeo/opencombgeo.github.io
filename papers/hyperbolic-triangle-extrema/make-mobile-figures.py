#!/usr/bin/env python3
"""Stack the exact approved vector panels for small screens."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import sys
from lxml import etree

src,out=map(Path,sys.argv[1:])
assert src.resolve()!=out.resolve()
data=src.read_bytes()
s=etree.fromstring(data)
q=lambda t: "{http://www.w3.org/2000/svg}"+t
assert s.tag==q("svg") and s[0].tag==q("defs")
if src.name=="vertex-transport.svg":
    assert sha256(data).hexdigest()=="c28061a9fa92f6aef254dd876c9e805193d363b0f51c3fd4a334f74031808038"
    assert len(s)==65 and s[18].get("d","").startswith("M 170.082725 9.071373")
    W,H=172,290
    groups=[("translate(6 0)",list(s[1:11])+list(s[19:44])),("translate(-178 145)",list(s[11:18])+list(s[44:]))]
    label="Vertex labels transported across a common edge"
    description="First panel: cyclic A, B and three C sectors at a mixed vertex. Second panel: A and B exchange positions across their shared edge."
    sep=18
else:
    assert src.name=="coxeter-pair.svg"
    assert sha256(data).hexdigest()=="16e442d6c6ac5a2d667a6a44060929eaf4b26b3d597e548e312e2e2392ee66c2"
    assert len(s)==59 and s[16].get("d","").startswith("M 160.442866 9.92096")
    W,H=158,266
    groups=[("translate(3 0)",list(s[1:10])+list(s[17:34])),("translate(-158 128)",list(s[10:16])+list(s[34:]))]
    label="Two congruent hyperbolic triangle chambers"
    description="First panel: a Coxeter chamber with angles pi over 7, pi over 3 and pi over 2. Second panel: the paired isosceles triangle across the common leg."
    sep=16
r=etree.Element(q("svg"),nsmap=s.nsmap,width=str(W),height=str(H),viewBox=f"0 0 {W} {H}")
r.set("role","img")
r.set("aria-labelledby","diagram-title diagram-description")
etree.SubElement(r,q("title"),id="diagram-title").text=label
etree.SubElement(r,q("desc"),id="diagram-description").text=description
r.append(deepcopy(s[0]))
for i,(tx,group) in enumerate(groups,1):
    g=etree.SubElement(r,q("g"),id=f"panel-{i}",transform=tx)
    for n in group: g.append(deepcopy(n))
c14=lambda n: etree.tostring(n,method="c14n",with_comments=False)
assert sorted(c14(n) for idx,n in enumerate(s) if idx not in (0,sep))==sorted(c14(n) for g in r[-2:] for n in g)
assert c14(s[0])==c14(r[2])
out.write_bytes(etree.tostring(r,encoding="UTF-8",xml_declaration=True))

