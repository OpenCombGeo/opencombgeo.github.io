"""Generate the MathML reading edition from the LaTeX source."""
from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
c=json.loads((p/'card.json').read_text())
slug='cube-section-diameter-partitions'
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
nums={'thm:main':'1','thm:borsuk':'2','thm:simplex':'3','lem:cap':'1','lem:polytope':'2','cor:matroids':'1','fig:profile':'1','fig:bridge':'2'}
for a in doc.xpath('.//a[@data-reference-type]'):
    a.text=nums[a.get('data-reference')]
for e in doc.xpath('.//div[@class="theorem" or @class="lemma" or @class="corollary"]'):
    marker=e.xpath('.//span[@id]')[0]
    name=e.get('class').capitalize()+' '+nums[marker.get('id')]+'.'
    bold=etree.Element('strong'); bold.text=name+' '
    marker.addnext(bold);bold.tail=marker.tail;marker.tail=None
    if marker.get('id')=='thm:main':
        e.addprevious(etree.Element('span',id='main-result'))
for e in doc.xpath('.//embed'):
    profile=e.get('src')=='cube-profile.pdf'
    img=etree.Element('img',src='cube-profile.png' if profile else 'johnson-bridge.png',
                      alt='Graph of the optimal bisection diameter for 5 and 6 coordinates' if profile else 'Even-length conflict path joining the families indexed by neighboring r-sets')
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
    if tex.startswith('P_{n,s}'):
        alt=r'\begin{gathered}P_{n,s}=\{x\in[0,1]^n:\\ \textstyle\sum_{i=1}^{n} x_i=s\},\\ 0<s<n.\end{gathered}'
    elif tex.startswith('A_S='):
        alt=r'\begin{gathered}A_S=\{x\in P_{n,s}:\\ x_i=1\text{ for }i\in S\},\\ B_S=\{x\in P_{n,s}:\\ x_i=0\text{ for }i\in S\}.\end{gathered}'
    elif tex.startswith('R_c='):
        alt=r'\begin{gathered}R_c=\{x\in\Delta_{n-1}:\\ x_i\le c\text{ for all }i\}.\end{gathered}'
    elif r'\qquad' in tex:
        alt=r'\begin{aligned}&'+tex.replace(r'\qquad',r'\\ &')+r'\end{aligned}'
    elif tex.startswith(r'\min(|A|'):
        alt=r'\begin{aligned}&\min(|A|,s)\\ &+\min(n-|A|,s)-s.\end{aligned}'
    elif tex.startswith('d(x,y)='):
        if r'\max_A' in tex and r'\sum_i' in tex:
            alt=r'\begin{aligned}d(x,y)&=\max_A\bigl(x(A)-y(A)\bigr)\\&=s-\sum_i\min(x_i,y_i).\end{aligned}'
    elif tex.startswith(r'\mathcal G(S)='):
        alt=r'\begin{gathered}\mathcal G(S)=\{\mathbf 1_{S\setminus\{i\}}+\alpha e_i:\\i\in S\}.\end{gathered}'
    if alt:
        tmp=html.fragment_fromstring(convert(r'\['+alt+r'\]'),create_parent='div')
        ms=tmp.xpath('.//*[local-name()="math"]')
        assert len(ms)==1 and not ms[0].xpath('.//*[local-name()="merror"]')
        m.set('class','eq-wide');ms[0].set('class','eq-narrow');m.addnext(ms[0])
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
history='<details id="history" class="history"><summary>History</summary>'+''.join('<div class="history-row"><strong>'+str(h['year'])+'</strong><div>'+H.escape(h['description'].rstrip('.'))+' <a href="'+H.escape(h['url'].replace('https://opencombgeo.github.io/reading/cube-section-diameter-partitions/','') if h['url'].startswith('https://opencombgeo.github.io/reading/cube-section-diameter-partitions/') else h['url'])+'">Source</a></div></div>' for h in sorted(c['prior_work'],key=lambda x:x['year']))+'</details>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collection='@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#history">History</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+history+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(project)+'</em>, 2026. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collection)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
