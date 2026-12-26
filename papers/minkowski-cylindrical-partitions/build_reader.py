"""Generate the MathML reading edition from the LaTeX source."""
from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
c=json.loads((p/'card.json').read_text())
slug='minkowski-cylindrical-partitions'
title=c['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
def convert(src):
    src=re.sub(r'\\diam\b',r'\\operatorname{diam}',src)
    src=re.sub(r'\\Needspace\{[^}]+\}', '', src)
    result=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    if 'Could not convert TeX math' in result.stderr: raise RuntimeError(result.stderr)
    return result.stdout
def cite(m):
    desc=m.group(1); keys=m.group(2).split(',')
    return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(raw),create_parent='div')
nums={'thm:polyhedral':'1','cor:cube':'2','thm:curved':'3','lem:angle':'4','cor:symmetric':'5','fig:polyhedral':'1','fig:lens':'2'}
for a in doc.xpath('.//a[@data-reference-type]'):
    a.text=nums[a.get('data-reference')]
for e in doc.xpath('.//div[@class="theorem" or @class="lemma" or @class="corollary"]'):
    marker=e.xpath('.//span[@id]')[0]
    name=e.get('class').capitalize()+' '+nums[marker.get('id')]+'.'
    bold=etree.Element('strong'); bold.text=name+' '
    marker.addnext(bold);bold.tail=marker.tail;marker.tail=None
    if marker.get('id')=='thm:polyhedral':
        e.addprevious(etree.Element('span',id='main-result'))
for e in doc.xpath('.//embed'):
    profile=e.get('src')=='figure-1.pdf'
    img=etree.Element('img',src='figure-1.png' if profile else 'figure-2.png',
                      alt='Truncated square with three cylindrical strips and separation of opposite exposed faces in a quotient' if profile else 'A lens and its projection over the complementary space')
    img.tail=e.tail;e.getparent().replace(e,img)
for fig in doc.xpath('.//figure'):
    cap=fig.find('figcaption')
    cap.text='Figure '+nums[fig.get('id')]+'. '+(cap.text or '')
sec=0;sub=0
for h in doc.xpath('./h1|./h2'):
    if h.tag=='h1':
        h.tag='h2'
        if h.get('id')!='ai-usage':
            sec+=1;sub=0;h.text=f'{sec}. '+h.text
    else:
        sub+=1;h.tag='h3';h.text=f'{sec}.{sub}. '+h.text
# Mobile variants are exact line breaks at natural separations.
for m in list(doc.xpath('.//*[local-name()="math"][@display="block"]')):
    tex=m.xpath('.//*[local-name()="annotation"]')[0].text
    alt=None
    if tex.startswith(r'B=\{z:'):
        alt=r'\begin{gathered}B=\{z:|f_i(z)|\le1,\\ 1\le i\le m\}.\end{gathered}'
    elif tex.startswith(r'K_1='):
        alt=r'\begin{gathered}K_1=[0,1]^n\cap\{x:\\ \textstyle\sum_i x_i\le n-\varepsilon\}.\end{gathered}'
    elif tex.startswith(r'\lambda |w|'):
        alt=r'\begin{gathered}\lambda |w|^2\le D^2g_u(z)[w,w]\\\le\Lambda |w|^2\end{gathered}'
    elif tex.startswith(r'\begin{aligned}') and 'g_u(q-p)' in tex:
        alt=r'\begin{gathered}g_u(q-p)-g_u(q)\\-g_u(-p)+g_u(0)\\=-\int_0^1\int_0^1 D^2g_u(aq-bp)[q,p]\,da\,db.\end{gathered}'
    elif tex.startswith(r'L_u='):
        alt=r'\begin{gathered}L_u=\{p\in D_u:\\ h_u(p)+h_u(-p)\ge1\}.\end{gathered}'
    elif tex.startswith(r'aq-bp='):
        alt=r'\begin{aligned}aq-bp&=\left(a-\frac{b|p|}{|q|}\right)q\\ &\quad+b\left(\frac{|p|}{|q|}q-p\right).\end{aligned}'
    elif tex.startswith(r's\\ge') or tex.startswith(r's\ge'):
        alt=r'\begin{gathered}s\ge1-h_u(-p),\quad t\le h_u(q),\\ t-s=h_u(q-p).\end{gathered}'
    elif tex.startswith(r'\\{P(o)+p') or tex.startswith(r'\{P(o)+p'):
        alt=r'\begin{gathered}\{P(o)+p:\langle p,w\rangle\ge|p|\cos\beta,\\\langle p,w\rangle\ge R\delta\}.\end{gathered}'
    elif r'\qquad' in tex and r'\begin' not in tex:
        alt=r'\begin{aligned}&'+tex.replace(r'\qquad',r'\\ &')+r'\end{aligned}'
    if alt:
        tmp=html.fragment_fromstring(convert(r'\['+alt+r'\]'),create_parent='div')
        ms=tmp.xpath('.//*[local-name()="math"]')
        assert len(ms)==1 and not ms[0].xpath('.//*[local-name()="merror"]')
        m.set('class','eq-wide');ms[0].set('class','eq-narrow');m.addnext(ms[0])
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
history='<details id="history" class="history"><summary>History</summary>'+''.join('<div class="history-row"><strong>'+str(h['year'])+'</strong><div>'+H.escape(h['description'].rstrip('.'))+' <a href="'+H.escape(h['url'].replace('https://opencombgeo.github.io/reading/minkowski-cylindrical-partitions/','') if h['url'].startswith('https://opencombgeo.github.io/reading/minkowski-cylindrical-partitions/') else h['url'])+'">Source</a></div></div>' for h in sorted(c['prior_work'],key=lambda x:x['year']))+'</details>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collection='@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#history">History</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+history+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(project)+'</em>, 2026. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collection)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
