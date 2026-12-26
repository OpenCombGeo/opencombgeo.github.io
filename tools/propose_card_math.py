"""Generate proposed literal MathML spans before adding/editing selected cards.

Inspect the proposal and source semantics (not just absence of caret marks).
Merge reviewed field hashes/spans into card_math_spans.json only after review.
The regular builder fails closed on new unreviewed mathematical spans.
"""
from pathlib import Path
import sys,json,hashlib
from math_markup import candidates,wrap
ROOT=Path(sys.argv[1]).resolve()
files=sys.argv[2:] or [str(p.relative_to(ROOT))for p in sorted(ROOT.glob('papers/*/card.json'))]
out={};errors=[]
for rel in files:
 p=ROOT/rel
 c=json.loads(p.read_bytes())
 for k,v in [('title',c['title']),('question',c['question']),('answer',c['answer'])]+[(f'prior{i}',h['description'].rstrip('.'))for i,h in enumerate(c['prior_work'])]:
  spans=[]
  for a,b,x in candidates(v):
   try:wrap(x);spans.append([a,b,x])
   except ValueError as ex:errors.append({'card':p.parent.name,'field':k,'span':x,'reason':str(ex)})
  if spans:out[hashlib.sha256(v.encode()).hexdigest()]=spans
print(json.dumps({'format':'literal-span-v1','reviewed_spans':out,'unresolved':errors},ensure_ascii=False,indent=2))
