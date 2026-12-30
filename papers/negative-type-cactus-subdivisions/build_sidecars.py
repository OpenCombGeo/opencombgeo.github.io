#!/usr/bin/env python3
"""Run the genuine public card and Notes helpers for this single new article."""
import json, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
P=Path(__file__).parent.resolve()
TOOLS=Path(sys.argv[1]).resolve()
SLUG='negative-type-cactus-subdivisions'
with TemporaryDirectory(prefix='article-sidecars-',dir=P) as tmp:
    r=Path(tmp)
    (r/'tools').mkdir()
    for f in ('collect_note_public_excerpts.py','propose_card_math.py','math_markup.py'):
        shutil.copyfile(TOOLS/f,r/'tools'/f)
    for path,member in [(f'papers/{SLUG}/card.json','card.json'),
                        (f'reading/{SLUG}/index.html','reader.html')]:
        p=r/path;p.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(P/member,p)
    x=subprocess.run([sys.executable,'-B',str(r/'tools/propose_card_math.py'),str(r)],capture_output=True,check=True)
    obj=json.loads(x.stdout)
    assert obj['unresolved']==[],obj['unresolved']
    (P/'card_math_spans.json').write_bytes(x.stdout)
    subprocess.run([sys.executable,'-B',str(r/'tools/collect_note_public_excerpts.py'),str(r)],check=True)
    shutil.copyfile(r/'tools/note_public_excerpts.json',P/'note_public_excerpts.json')
