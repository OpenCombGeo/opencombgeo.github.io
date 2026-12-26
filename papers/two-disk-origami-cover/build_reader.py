#!/usr/bin/env python3
"""Build a native-MathML reading edition from the LaTeX source."""
from pathlib import Path
import html, re, subprocess, json
from lxml import etree, html as lh
HERE=Path(__file__).resolve().parent
SLUG='two-disk-origami-cover'
OUT=HERE.parent.parent/'reading'/SLUG
TITLE='The exact origami cover factor of two overlapping disks'
PROJECT='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
PDF='https://opencombgeo.github.io/preprints/'+SLUG+'.pdf'
src=(HERE/'paper.tex').read_text()
labels={}
for key,num in re.findall(r'\\newlabel{([^}]+)}{{([^}]+)}', (HERE/'paper.aux').read_text()):
    labels[key]=num
cites={k:str(i+1) for i,k in enumerate(re.findall(r'\\bibitem{([^}]+)}',src))}
def conv(text):
    return subprocess.check_output(['pandoc','-f','latex','-t','html5','--mathml','--shift-heading-level-by=1'],input=text,text=True)
def cite(m):
    note,keys=m.groups()
    links=', '.join(r'\href{#ref-'+k+'}{'+cites[k]+'}' for k in keys.split(','))
    return '['+links+((', '+note) if note else '')+']'
ab=re.search(r'\\begin{abstract}(.*?)\\end{abstract}',src,re.S).group(1).strip()
bibliog=re.search(r'\\begin{thebibliography}{[^}]+}(.*?)\\end{thebibliography}',src,re.S).group(1)
body=re.sub(r'\\begin{abstract}.*?\\end{abstract}','',src,flags=re.S)
body=re.sub(r'\\begin{thebibliography}.*?\\end{thebibliography}','',body,flags=re.S)
body=body.replace(r'\OCGtitleblock','').replace(r'\OCGAIusage',r'\section*{AI Usage}')
body=re.sub(r'\\cite(?:\[([^\]]+)\])?{([^}]+)}',cite,body)
root=lh.fragment_fromstring(conv(body),create_parent='div')
E=etree.Element
for node in root.xpath('//div[@class="center"]'):
    if not node.text_content().strip(): node.drop_tree()
for node in root.xpath('//*[@data-reference]'):
    key=node.get('data-reference')
    num=labels[key]
    node.text='('+num+')' if node.get('data-reference-type')=='eqref' else num
for i,h in enumerate(root.xpath('//h2[not(contains(@class,"unnumbered"))]'),1):
    h.text=str(i)+'. '+(h.text or '')
root.xpath('//*[@id="thm:main"]')[0].addprevious(E('span',id='main-result'))
for m in list(root.xpath('//math[@display="block"]')):
    tex=m.find('.//annotation').text
    label=re.search(r'\\label{([^}]+)}',tex)
    if label:
        key=label.group(1)
        holder=E('span',id=key,attrib={'class':'numbered'})
        m.addprevious(holder)
        holder.tail=m.tail;m.tail=None
        holder.append(m)
        tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'})
        tag.text='('+labels[key]+')'

for m in list(root.xpath('//math[@display="block"]')):
    tex=m.find('.//annotation').text
    if tex.startswith('e=') and r'\qquad' in tex:
        short=r'\begin{gathered}'+tex.replace(r'\qquad',r'\\')+r'\end{gathered}'
    elif tex.startswith('(-p,0)'):
        short=r'\begin{gathered}'+tex.replace(r'\qquad',r'\\')+r'\end{gathered}'
    elif tex.startswith(r'\begin{aligned}') and '2H-R-r' in tex:
        short=r'\begin{gathered}2H-R-r,\\ |m_R-m_r|,\\ P+H-R-m_r,\\P+H-r-m_R.\end{gathered}'
    elif tex.startswith(r'0\le x<P'):
        short=r'\begin{gathered}'+tex.replace(r'\qquad',r'\\')+r'\end{gathered}'
    else:
        continue
    narrow=lh.fragment_fromstring(conv(r'\['+short+r'\]'),create_parent='div').xpath('//math')[0]
    m.set('class','eq-wide')
    narrow.set('class','eq-narrow')
    narrow.tail=m.tail
    m.tail=None
    m.addnext(narrow)

for i,fig in enumerate(root.xpath('//figure'),1):
    emb=fig.find('embed')
    pic=E('picture')
    img=etree.SubElement(pic,'img',src=f'figure-{i}.png')
    img.set('alt',['Original two-disk sheet with two parallel crease lines, and the contracted pair','Two hulls of possible disk centers in a dilated sheet, showing the distances U and V'][i-1])
    emb.getparent().replace(emb,pic)
    cap=fig.find('figcaption')
    cap.text='Figure '+str(i)+'. '+(cap.text or '')
body_html=''.join(lh.tostring(node,encoding='unicode',method='html') for node in root)
# Supply the reference list from the original entries, not Pandoc's collapsed bibliography.
parts=re.split(r'\\bibitem{([^}]+)}',bibliog)
refs=''.join('<li id="ref-'+k+'">'+conv(v).strip()+'</li>' for k,v in zip(parts[1::2],parts[2::2]))
style=(HERE/'reader.css').read_text()
citation=f'''
<section class="cite-panel" id="citation"><h2>How to cite</h2>
<p class="cite-entry">Alexander Tolmachev. <em>{TITLE}</em>. {PROJECT}, <time datetime="2026-12-25">25 December 2026</time>. <a href="{SLUG}.pdf">{PDF}</a></p>
<details class="cite-disclosure"><summary>BibTeX</summary><div class="cite-code"><pre>{html.escape('@misc{tolmachev-2026-'+SLUG+',\n  author = {Tolmachev, Alexander},\n  title = {{'+TITLE+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+PROJECT+'}},\n  url = {'+PDF+'}\n}')}</pre><button class="cite-copy" type="button">Copy BibTeX</button></div></details>
<p class="cite-project"><strong>Project citation.</strong> Alexander Tolmachev (curator). <em>{PROJECT}</em>, 2026. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p>
<details class="cite-disclosure"><summary>Collection BibTeX</summary><div class="cite-code"><pre>{html.escape('@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+PROJECT+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}')}</pre><button class="cite-copy" type="button">Copy BibTeX</button></div></details></section>
'''
page=f'''<!doctype html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>{TITLE}</title><style>{style}</style></head>
<body class="article-reader"><main id="content"><header id="reading">
<h1 class="title">{TITLE}</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">{PROJECT}</a></p><p class="date">25 December 2026</p>
<div class="abstract" id="abstract"><div class="abstract-title">Abstract</div>{conv(ab)}</div>
<nav aria-label="Article sections"><a href="#main-result">Main result</a><a href="{SLUG}.pdf">PDF</a><a href="#citation">How to cite</a></nav></header>
{body_html}
<h2 id="references">References</h2><ol>{refs}</ol>
{citation}
</main><script>document.querySelectorAll('.cite-copy').forEach(button=>button.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(button.parentElement.querySelector('pre').textContent);button.textContent='Copied'}}catch{{button.textContent='Select and copy text'}}}}))</script></body></html>'''
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'index.html').write_text(page)

