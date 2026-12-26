"""Generate proposed overview sections from current selected public readers.

No private note is a content source. Review each new excerpt with its current
article; strict allowlist preserves only the exact manuscript's text/MathML
and existing links. This helper is run locally and uses lxml.
"""
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit
import json,re,hashlib,copy,sys
ROOT=Path(sys.argv[1]).resolve()
ALLOWED={'div','p','strong','em','sub','sup','b','i','span','a','cite','math','semantics','annotation','mrow','mi','mo','mn','mtext','mspace','msup','msub','msubsup','msqrt','mroot','mfrac','mtable','mtr','mtd','mfenced','mstyle','munder','mover','munderover','mpadded','menclose','mmultiscripts','mprescripts','none','br'}
MATHATTR={'xmlns','display','encoding','mathvariant','form','minsize','maxsize','stretchy','fence','separator','largeop','movablelimits','accent','lspace','rspace','width','height','depth','linethickness','displaystyle','columnalign','rowalign','rowspacing','columnspacing','columnlines','rowlines','mathsize','scriptlevel','notation'}
def visible(p):
    z=copy.deepcopy(p)
    for n in z.xpath('.//annotation'):n.drop_tree()
    return ' '.join(z.text_content().split())
def safe_html(p,slug,ids,inner=False):
    n=copy.deepcopy(p)
    for q in n.iter():
        if q is n and inner:continue
        if not isinstance(q.tag,str) or q.tag not in ALLOWED:return None
        for key in list(q.attrib):
            val=q.get(key)
            if q.tag=='a' and key=='href':
                if val.startswith('#'):
                    if val[1:] not in ids:return None
                    q.set('href','../../reading/'+slug+'/'+val)
                elif val.startswith('https://'):
                    u=urlsplit(val)
                    if u.username or u.password or not u.hostname or any(x in val.lower() for x in ('chatgpt.site','alexandr-tolmachev/opencombgeo','/private/','/draft/')):return None
                else:return None
            elif q.tag in {'math','semantics','annotation','mrow','mi','mo','mn','mtext','mspace','msup','msub','msubsup','msqrt','mroot','mfrac','mtable','mtr','mtd','mfenced','mstyle','munder','mover','munderover','mpadded','menclose','mmultiscripts','mprescripts','none'} and key in MATHATTR:continue
            elif key=='class' and q.tag=='div' and val in ('theorem','proposition','lemma','corollary'):continue
            elif key in ('class','role','aria-label','id','title','data-cites','data-reference-type','data-reference'):q.attrib.pop(key)
            else:return None
    if inner:
        # Heading and reference labels are themselves inside a single anchor.
        # Preserve text/MathML, not nested links (invalid HTML).
        for nested in n.xpath('.//a'):nested.drop_tag()
        from html import escape
        return escape(n.text or '')+''.join(html.tostring(i,encoding='unicode',with_tail=True)for i in n)
    return html.tostring(n,encoding='unicode',with_tail=False)
def substantive_head(h):
    x=visible(h).lower()
    return h.get('id') and not re.search(r'ai usage|references|bibliography|how to cite|acknowledg',x)
scope_re=re.compile(r'(?i)remains? open|not claim|do not claim|not resolve|does not resolve|does not solve|does not prove|not a proof of|unrestricted minimum|outside the scope|not asserted|not claimed|restricted to|only positive homotheties (?:are|were) considered|not known whether')
advance_re=re.compile(r'(?i)\b(?:we (?:prove|show|establish|obtain|improve|resolve|answer|give|construct|identify|derive|determine|compute)|our (?:main )?(?:result|bound|theorem|construction)|the (?:new )?(?:result|improvement)|this (?:paper|note|work) (?:proves|shows|establishes|obtains|resolves|answers)|counterexample|the distinction here)\b')
literature_re=re.compile(r'(?i)\b(?:previous|earlier|known|published|prior|conjectur\w*|question|open problem|literature|benchmark|asked|best known|formerly|improv\w*)\b')
method_re=re.compile(r'(?i)\b(?:our proof|the proof (?:uses|combines|reduces|is based|proceeds|consists)|the key (?:idea|step|observation)|our (?:approach|method|argument|construction)|the main (?:idea|step|ingredient)|we (?:reduce|construct|combine|use)|the construction (?:uses|is based))\b')
generic_label=re.compile(r'(?i)^(?:source|pdf|arxiv|doi|author.s copy(?: of the article)?|article|link|preprint|full text|publisher|journal|online|paper)$')
out={};counts={}
for p in sorted(ROOT.glob('papers/*/card.json')):
    c=json.loads(p.read_bytes());slug=p.parent.name;reader=ROOT/c['reader'].strip('/')/'index.html';raw=reader.read_bytes();doc=html.fromstring(raw);ids=set(doc.xpath('//@id'))
    h=[q for q in doc.xpath('//h2') if substantive_head(q)]
    sections=[]
    for q in h:
        paras=[]
        for n in q.itersiblings():
            if n.tag=='h2':break
            if n.tag=='p':paras.append(n)
        sections.append((q,paras))
    entry={'reader_sha256':hashlib.sha256(raw).hexdigest()}
    heads=[]
    for q,_ in sections:
        if len(heads)>=8:break
        title=visible(q)
        rich=safe_html(q,slug,ids,inner=True)
        if title and rich:heads.append({'id':q.get('id'),'text':title,'html':rich})
    if heads:entry['proof_outline']=heads
    # Prefer substantive exact headings/current evidence over making up old
    # scientific summaries. Scope candidates must explicitly limit the claim.
    advances=[];scopes=[];methods=[];exact_theorems=[]
    for i,(head,paras) in enumerate(sections):
        label=visible(head).lower()
        for j,q in enumerate(paras):
            text=visible(q)
            if not 60<=len(text)<=850:continue
            clean=safe_html(q,slug,ids)
            if not clean:continue
            lit=bool(literature_re.search(text) and advance_re.search(text))
            if advance_re.search(text) and (i==0 or re.search(r'prior|compar|novel|background|previous|related|introduc|main result',label)):
                rank=0 if lit and re.search(r'compar|prior|novel|previous',label) else 1 if lit else 2
                advances.append((rank,i,j,clean))
            if scope_re.search(text) or re.search(r'\bscope\b|limitation|limits of',label):
                scopes.append((0 if re.search(r'scope|limitation|limits of',label) else 1,i,j,clean))
            if (re.search(r'\bmethod\b|proof (?:idea|strategy|overview)|\bconstruction\b',label) and j==0) or (i==0 and method_re.search(text)):
                methods.append((i,j,clean))
        if i<=1 and (i==0 or re.search(r'main result|main theorem|introduction',label)):
            for q in head.itersiblings():
                if q.tag=='h2':break
                if q.tag=='div' and q.get('class') in ('theorem','proposition') and 35<=len(visible(q))<=850:
                    clean=safe_html(q,slug,ids)
                    if clean:exact_theorems.append((i,clean));break
    # Hand-checked exemplar: exact source paragraph identities, not old prose.
    if slug=='four-relative-distances':
        intro=next(q for q in h if q.get('id')=='four-points-and-a-hexagon')
        paragraphs=[n for n in intro.itersiblings()if n.tag=='p' and not any(x.tag=='h2' for x in list(intro.itersiblings())[:list(intro.itersiblings()).index(n)])]
        assert len(paragraphs)==3
        entry['what_improved']=safe_html(paragraphs[1],slug,ids)
        entry['scope']=safe_html(paragraphs[2],slug,ids)
        methodhead=next(q for q in h if q.get('id')=='an-exact-four-point-formula')
        last=[n for q,ps in sections if q is methodhead for n in ps]
        assert last and 'two' not in visible(last[-1])[:1]
        entry['method']=safe_html(last[-1],slug,ids)
    else:
        if advances:entry['what_improved']=min(advances)[3]
        if scopes:entry['scope']=min(scopes)[3]
        elif exact_theorems:entry['scope']=exact_theorems[0][1]
        if methods:entry['method']=min(methods)[2]
    # Avoid reusing the same paragraph under several headings.
    for a,b in [('scope','what_improved'),('method','what_improved'),('method','scope')]:
        if entry.get(a) and entry.get(a)==entry.get(b):entry.pop(a)
    for key in ('what_improved','scope','method'):
        if not entry.get(key):entry.pop(key,None)
    # Existing public bibliography only. Preserve the exact history URL; use
    # an actual title label only when the corresponding reference is identified
    # by its exact URL. No external lookups or old note text.
    labels={}
    rh=doc.xpath('//h2[@id="references"]')
    if rh:
        for li in rh[0].xpath('following-sibling::ol[1]/li'):
            links=li.xpath('.//a[@href]')
            for old in c.get('prior_work',[]):
                matches=[a for a in links if a.get('href')==old['url']]
                if len(matches)!=1:continue
                node=matches[0];label=visible(node).rstrip('.')
                if generic_label.fullmatch(label):
                    names=[x for x in links if not generic_label.fullmatch(visible(x).rstrip('.'))]
                    if names:node=names[0];label=visible(node).rstrip('.')
                rich=safe_html(node,slug,ids,inner=True)
                if label and rich and not generic_label.fullmatch(label) and len(label)<=180:labels[old['url']]={'text':label,'html':rich.rstrip('.') }
    if labels:entry['history_labels']=labels
    out[slug]=entry
    for k in entry:counts[k]=counts.get(k,0)+1
print(counts)
(ROOT/'tools/note_public_excerpts.json').write_text(json.dumps({'format':'current-public-reader-excerpts-v1','entries':out},indent=2,ensure_ascii=False)+'\n')
