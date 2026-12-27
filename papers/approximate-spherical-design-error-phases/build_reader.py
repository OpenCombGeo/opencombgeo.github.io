"""Generate the native-MathML reading edition from the exact PDF source."""
from pathlib import Path
from html import escape
import json, re, subprocess
from lxml import html, etree

p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=p.name
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
pdf='https://opencombgeo.github.io'+card['pdf']
num={'thm:main': '1', 'thm:signed': '2', 'lem:zonal': '3', 'eq:error': '1', 'eq:lower': '2', 'eq:upper': '3', 'eq:sharp': '4', 'eq:signed': '5', 'eq:kernel': '6', 'eq:explicit': '7', 'eq:moments': '8', 'eq:norm': '9', 'eq:harmerror': '10', 'eq:cumulants': '11', 'eq:cubemoment': '12', 'eq:cube': '13', 'eq:sampling': '14', 'eq:rank': '15', 'eq:cov': '16', 'eq:grambound': '17', 'fig:bounds': '1'}

def convert(src):
    src=src.replace(r'\textperiodcentered{}','·')
    r=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,capture_output=True,check=True)
    if r.stderr.strip():raise RuntimeError(r.stderr)
    return r.stdout

def fragment(src):return html.fragment_fromstring(src,create_parent='div')
def markup(el):return html.tostring(el,encoding='unicode',method='html',with_tail=False)
def inner(el):return ''.join(html.tostring(i,encoding='unicode',method='html') for i in el)

abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\})',s.split(r'\begin{thebibliography}{99}',1)[1],re.S)
idx={key:i+1 for i,(key,t) in enumerate(refs)}
assert len(idx)==9

def cite(m):
    keys=m[2].split(','); add=(', '+m[1]) if m[1] else ''
    assert len(keys)==1 or not add
    return '['+', '.join(r'\href{#ref-'+key+'}{'+str(idx[key])+add+'}' for key in keys)+']'
raw=re.sub(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)\}',cite,raw)
raw=re.sub(r'\\eqref\{([^}]+)\}',lambda m:r'(\href{#'+m[1]+'}{'+num[m[1]]+'})',raw)
raw=re.sub(r'\\ref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{'+num[m[1]]+'}',raw)
raw=re.sub(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}',lambda m:'\n'+r'\hypertarget{'+m[1]+r'}{}'+'\n'+r'\['+m[2]+r'\]'+'\n',raw,flags=re.S)
preamble=s[s.index(r'\newtheorem'):s.index(r'\title')]
frag=fragment(convert(preamble+raw))
for mark in frag.xpath('.//div[starts-with(@id,"eq:")]'):
    nxt=mark.getnext()
    if nxt is None or not nxt.xpath('.//math[@display="block"]'):
        raise ValueError('missing numbered equation '+mark.get('id'))
    nxt.set('id',mark.get('id'));nxt.set('class','numbered')
    tag=etree.SubElement(nxt,'span',{'class':'equation-tag'})
    tag.text='('+num[mark.get('id')]+')'
    mark.getparent().remove(mark)
for key in (k for k in num if not k.startswith(('eq:','fig:'))):
    div=frag.xpath('.//div[@id=$id]',id=key)[0]
    strong=div.xpath('./p[1]/strong[1]')[0]
    strong.text=re.sub(r'\d+(?:\.\d+)*',num[key],strong.text,count=1)
for tag in frag.xpath('./h2'):tag.tag='h3'
sec=0
for tag in frag.xpath('./h1'):
    tag.tag='h2'
    if tag.get('id')!='ai-usage':
        sec+=1; tag.text=f'{sec}. '+(tag.text or '')
for fig in frag.xpath('.//figure'):
    fig.set('id','fig:bounds')
    for img in fig.xpath('.//img'):
        img.set('alt','At strength twelve, the cardinality exponents of the new lower and upper bounds match once beta is at least three halves.')
    for cap in fig.xpath('.//figcaption'):cap.text='Figure 1. '+(cap.text or '')
main=frag.xpath('.//*[@id="thm:main"]')[0]
assert len(frag.xpath('.//*[@id="main-result"]'))==1
refshtml='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(st)+'</li>' for k,st in refs)+'</ol>'
E=lambda v:escape(v,quote=True)
collection='@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
how='<section class="cite-panel" id="citation"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+E(card['title'])+'</em>. '+project+', <time datetime="2026-12-27">27 December 2026</time>. <a href="'+pdf+'">'+pdf+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+E((p/'citation.bib').read_text().strip())+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+project+'</em>, 2026. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+E(collection)+'</pre></details></section>'
full='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-27"><title>'+E(card['title'])+'</title><style>'+(p/'reader.css').read_text()+'</style><link rel="stylesheet" href="../../assets/math-typography.css"><script src="../../assets/math-reading.js" defer></script></head><body class="article-reader"><main id="content"><header id="reading"><h1 class="title">'+E(card['title'])+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">27 December 2026</p><div class="abstract" id="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div><nav aria-label="Article sections"><a href="../../notes/'+slug+'/">Result overview</a><a href="#main-result">Main result</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#citation">How to cite</a></nav></header><div class="article-reader-body reading-body">'+inner(frag)+refshtml+how+'</div></main></body></html>\n'
out=p.parent.parent/'reading'/slug;out.mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(full)
(out/'figure-1.png').write_bytes((p/'figure-1.png').read_bytes())
