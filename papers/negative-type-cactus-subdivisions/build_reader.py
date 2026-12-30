#!/usr/bin/env python3
"""Build a native-MathML reading edition directly from paper.tex (Pandoc 3)."""
from pathlib import Path
import re, subprocess
from html import escape
from lxml import html, etree

P=Path(__file__).parent.resolve()
SLUG='negative-type-cactus-subdivisions'
tex=(P/'paper.tex').read_text(encoding='utf-8')
def pandoc(s):
    return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],
                          input=s,text=True,capture_output=True,check=True).stdout

def part(pattern):
    return re.search(pattern,tex,re.S).group(1).strip()

title=part(r'\\title\{([^{}]+)\}')
author=part(r'\\author\{([^{}]+)\}')
date=part(r'\\date\{([^{}]+)\}')
abstract=part(r'\\begin\{abstract\}(.*?)\\end\{abstract\}')
bib=part(r'\\begin\{thebibliography\}\{\d+\}(.*?)\\end\{thebibliography\}')
items=list(re.finditer(r'\\bibitem\{([^{}]+)\}\s*(.*?)(?=\\bibitem\{|$)',bib,re.S))
bibnums={m.group(1):i for i,m in enumerate(items,1)}
assert len(items)==4
body=tex[:tex.index(r'\begin{thebibliography}')]+'\\end{document}\n'
body=body.replace(r'\OCGtitleblock','').replace(r'\OCGAIusage',r'\section*{AI Usage}')
body=re.sub(r'\\begin\{abstract\}.*?\\end\{abstract\}','',body,flags=re.S)
citations={}
def cite(m):
    locator,key=m.group(1),m.group(2)
    assert key in bibnums
    token=f'OCGCITATION{len(citations):04d}XYZ'
    label=str(bibnums[key])+(', '+locator if locator else '')
    citations[token]=f'<a class="citation" href="#bib-{escape(key)}">[{escape(label.replace("--","–"))}]</a>'
    return token
body=re.sub(r'\\cite(?:\[([^\]]+)\])?\{([^{}]+)\}',cite,body)
fragment=pandoc(body)
for token,value in citations.items():
    assert fragment.count(token)==1, token
    fragment=fragment.replace(token,value)
root=html.fragment_fromstring(fragment,create_parent='div')
# Pandoc supplies theorem and table anchors, but labels inside math need IDs.
eqnums={}
for node in root.xpath('.//math[@display="block"]'):
    a=node.xpath('./semantics/annotation')
    assert len(a)==1
    label=re.search(r'\\label\{([^{}]+)\}',a[0].text or '')
    if label:
        k=label.group(1); assert k not in eqnums
        n=len(eqnums)+1;eqnums[k]=n
        node.set('id',k)
        tail=node.tail;node.tail=None
        marker=etree.Element('span',{'class':'equation-number'});marker.text=f'({n})'
        marker.tail=tail;node.addnext(marker)
for a in root.xpath('.//a[@data-reference-type="eqref"]'):
    a.text='('+str(eqnums[a.get('data-reference')])+')'
for n,head in enumerate(root.xpath('./h1[not(contains(@class,"unnumbered"))]'),1):
    head.tag='h2';head.text=f'{n}. '+(head.text or '')
for n in root.xpath('./h1'):
    n.tag='h2'
# Only the one subsection is generated as h2 by pandoc.
for n in root.xpath('./h2[@id="even-and-larger-odd-replacement-lengths"]'):
    n.tag='h3';n.text='3.1. '+(n.text or '')
for n,f in enumerate(root.xpath('.//figure'),1):
    cap=f.find('figcaption');cap.text=f'Figure {n}. '+(cap.text or '')
    im=f.find('img');im.set('alt','Three paths of subdivided theta with aligned vertices at the ends and midpoints of short intervals.')
for n,table in enumerate(root.xpath('.//table'),1):
    cap=table.find('caption');cap.text=f'Table {n}. '+(cap.text or '')
for a in root.xpath('.//a[@data-reference]'):
    assert a.get('href').startswith('#')
    for key in ('data-reference-type','data-reference'):
        a.attrib.pop(key,None)
assert len(eqnums)==8,eqnums
# Preserve the exact bibliography text and native math from TeX; no placeholder labels.
refs=[]
for m in items:
    key,content=m.groups()
    chunk=html.fragment_fromstring(pandoc(content),create_parent='div')
    para=chunk[0]
    assert para.tag=='p' and len(chunk)==1
    para.tag='li';para.set('id','bib-'+key)
    refs.append(html.tostring(para,encoding='unicode',with_tail=False))
main=''.join(html.tostring(n,encoding='unicode',with_tail=True) for n in root)
css=''.join(f'<link rel="stylesheet" href="../../assets/{x}.css">' for x in ('style','presentation','result-edition','responsive-edition','math-typography','shell'))
nav=' '.join(f'<a href="../../{p}">{label}</a>' for p,label in [('', 'Home'),('results/','Results'),('preprints/','Preprints'),('library/','Library'),('verify/','Verification'),('about/','About')])
page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)} | OpenCombGeo</title><link rel="canonical" href="https://opencombgeo.github.io/reading/{SLUG}/">{css}<link rel="stylesheet" href="reader.css"></head>
<body><a class="skip" href="#content">Skip to content</a><header class="top"><div class="wrap top-inner"><a href="../../" class="brand">OpenCombGeo</a><nav aria-label="Main navigation">{nav}</nav></div></header>
<main id="content" class="wrap page reading"><article class="reading-body"><header class="reader-title"><h1>{escape(title)}</h1><p class="reading-subtitle">{escape(author)} · <time datetime="2026-12-29">{escape(date)}</time></p><p><a class="collection" href="https://opencombgeo.github.io/">OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry</a></p><div class="link-buttons"><a href="../../notes/{SLUG}/">Note</a><a href="../../preprints/{SLUG}.pdf">PDF</a><a href="../../verification/{SLUG}.zip">Verification package</a></div></header>
<h2 id="abstract">Abstract</h2>{pandoc(abstract)}
{main}
<h2 id="references">References</h2><ol class="bibliography">{''.join(refs)}</ol>
</article></main><script defer src="../../assets/math-reading.js"></script></body></html>
'''
doc=html.fromstring(page)
ids=doc.xpath('//@id')
assert len(ids)==len(set(ids))
assert all(a[1:] in ids for a in doc.xpath('//a[starts-with(@href,"#")]/@href'))
assert len(doc.xpath('//math'))>250
assert not re.search(r'OCGCITATION\d+XYZ',page)
(P/'reader.html').write_text(page,encoding='utf-8')
print('MathML',len(doc.xpath('//math')),'equations',len(eqnums),'references',len(refs),'unique anchors',len(ids))
