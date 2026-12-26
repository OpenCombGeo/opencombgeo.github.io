from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
slug='simplex-homothet-threshold'
card=json.loads((p/'card.json').read_text())
title=card['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
nums={'thm:main':1,'thm:fail':2,'lem:dual':3,'lem:lower':4,'prop:stability':5,'cor:poly':6,'fig:blocks':1,'eq:main':1,'eq:reward':2,'eq:balance':3,'eq:lower':4}
macros=s[s.index(r'\newtheorem'):s.index(r'\title')]
def convert(src):
    out=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=macros+'\n'+src,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    if 'Could not convert TeX math' in out.stderr: raise ValueError(out.stderr)
    return out.stdout
def cite(m):
    desc=m.group(1); keys=m.group(2).split(',')
    return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(raw),create_parent='div')
for a in doc.xpath('.//a[@data-reference-type]'):
    key=a.get('data-reference')
    n=str(nums[key]); a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for math in doc.xpath('.//*[local-name()="math"]'):
    ant=math.xpath('.//*[local-name()="annotation"]'); tex=ant[0].text or '' if ant else ''
    label=re.search(r'\\label\{([^}]+)\}',tex)
    if label:
        key=label.group(1); math.set('id',key); ant[0].text=re.sub(r'\\label\{[^}]+\}\s*','',tex)
        marker=etree.Element('span',{'class':'formula-number'});marker.text='('+str(nums[key])+')';math.addnext(marker)
for e in doc.xpath('.//embed'):
    img=etree.Element('img',src='figure-1.png',alt='Balanced disjoint support matrix with three rows of three equal nonzero entries, beside a two-row overlapping matrix on three columns.');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
    if e.get('src')=='figure-1.pdf': e.set('src','figure-1.png')
for i,t in enumerate(doc.xpath('./h1')):
    t.tag='h2'
    if t.get('id')!='ai-usage':t.text=f'{i+1}. '+t.text
# Only wide displayed expressions need multiline mobile alternatives. Their
# values and terms are unchanged; there is no internal scroll or clipping.
mobile = {
 'eq:main':r'\begin{aligned}\Gamma_{N+r}(\Delta)&=1-\frac1h,\\h&=N-r+\frac{r-b}{a}+\frac{b}{a+1}.\end{aligned}',
 'eq:reward':r'\begin{aligned}E(P)=\max_f\sum_{i:g_i>0}\bigl(&g_i-1\\&+\min_{j\in J_i}p_{ji}\bigr).\end{aligned}',
 'eq:balance':r'\begin{aligned} F_N(r)&=\frac{r-b}{a}+\frac{b}{a+1}\\&(N=ar+b,\ 0\leq b<r).\end{aligned}',
}
extra = [
 (r'\Gamma_m(K)=',r'\begin{aligned}\Gamma_m(K)=\inf\{\lambda>0:\quad&\\K\subseteq\textstyle\bigcup_{j=1}^m(t_j+\lambda K)\}.&\end{aligned}'),
 (r'\Delta=\{x',r'\Delta=\{x\in\mathbb R^N:x_i\geq0,\ \sum_i x_i=1\}'),
 (r'\sum_i c_i=N-r+',r'\begin{aligned}\sum_i c_i={}&N-r+\\&\sum_{i:g_i>0}(g_i-1+u_i),\\u_i={}&\min_{j\in J_i}p_{ji}.\end{aligned}'),
 (r'\frac1d-\alpha_a',r'\begin{aligned}\frac1d-\alpha_a+\beta_a d&=\frac{(d-a)(d-a-1)}{d\,a(a+1)}\\&\geq0.\end{aligned}'),
 ('\\begin{aligned}\n  y_{j_B}',r'\begin{aligned}y_{j_B}&=1/|B|-\varepsilon,\\y_i&=1+(N-1)\varepsilon,\\y_j&=1-\varepsilon\\&\quad(j\notin\{i\}\cup\{j_B:B\}).\end{aligned}'),
]
for math in list(doc.xpath('.//*[local-name()="math"][@display="block"]')):
    ant=math.xpath('.//*[local-name()="annotation"]');tex=ant[0].text.strip() or '' if ant else ''
    alt=mobile.get(math.get('id'))
    if alt is None:
        alt=next((v for k,v in extra if tex.startswith(k)),None)
    if not alt:continue
    tmp=html.fragment_fromstring(convert(r'\['+alt+r'\]'),create_parent='div')
    ms=tmp.xpath('.//*[local-name()="math"]')
    if len(ms)!=1 or ms[0].xpath('.//*[local-name()="merror"]'):raise ValueError(alt)
    if math.get('id'):
        anchor=etree.Element('span',id=math.get('id'));anchor.set('style','display:block;height:0;scroll-margin-top:.45rem');math.addprevious(anchor);del math.attrib['id']
    math.set('class','eq-wide');ms[0].set('class','eq-narrow');math.addnext(ms[0])
for div in doc.xpath('.//*[@id="thm:main"]'):
    div.addprevious(etree.Element('span',id='main-result'))
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
(p/'citation.bib').write_text(bib+'\n')
css=(p/'reader.css').read_text()
css+='\nbody{overflow-wrap:break-word} main{min-width:0} #references+ol a{overflow-wrap:anywhere} .cite-entry a{overflow-wrap:anywhere} @media(max-width:480px){body{padding:1.2rem .72rem}math[display="block"]{font-size:.96em}.numbered{gap:.15rem}}\n'
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body class="article-reader"><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
(p/'index.html').write_text(page)
