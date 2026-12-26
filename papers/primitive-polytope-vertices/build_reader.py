"""Build the native-MathML reading edition, using the same TeX as the PDF."""
from pathlib import Path
import html as esc, json,re,subprocess
from lxml import html,etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=p.name; project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
pdf='https://opencombgeo.github.io'+card['pdf']
def convert(s):
    return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=s,text=True,capture_output=True,check=True).stdout
h=lambda s:html.fragment_fromstring(s,create_parent='div')
def flat(e):return ''.join(html.tostring(i,encoding='unicode',method='html') for i in e)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\})',s.split(r'\begin{thebibliography}{99}')[1],re.S)
idx={key:i+1 for i,(key,t) in enumerate(refs)}
def cite(m):
    key=m[2]; add=(', '+m[1]) if m[1] else ''
    return r'[\href{#ref-'+key+'}{'+str(idx[key])+add+'}]'
raw=re.sub(r'\\Needspace\{[^}]*\}', '', raw)
raw=re.sub(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)\}',cite,raw)
num={'thm:main': '1', 'thm:rate': '2', 'lem:groups': '3', 'lem:vertices': '4', 'prop:bound': '5', 'lem:planar': '6', 'fig:counts': '1', 'eq:lift': '1', 'eq:slack': '2', 'eq:parameters': '3', 'eq:vertexsum': '4', 'eq:refined': '5', 'eq:sum': '6', 'eq:uniform': '7', 'eq:shorttable': '8', 'eq:marked': '9', 'eq:gf': '10', 'eq:rat': '11'}
raw=re.sub(r'\\eqref\{([^}]+)\}',lambda m:r'(\href{#'+m[1]+'}{'+num[m[1]]+'})',raw)
raw=re.sub(r'\\ref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{'+num[m[1]]+'}',raw)
# Preserve equation anchors and numbers in the MathML edition.
raw=re.sub(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}',lambda m:'\n'+r'\hypertarget{'+m[1]+r'}{}'+'\n'+r'\['+m[2]+r'\]'+'\n',raw,flags=re.S)
frag=h(convert(r'\newtheorem{theorem}{Theorem}'+'\n'+r'\newtheorem{proposition}[theorem]{Proposition}'+'\n'+r'\newtheorem{lemma}[theorem]{Lemma}'+'\n'+raw))
for mark in frag.xpath('.//div[starts-with(@id,"eq:")]'):
    nxt=mark.getnext()
    if nxt is None or not nxt.xpath('.//math[@display="block"]'):
        raise ValueError('missing numbered equation '+mark.get('id'))
    nxt.set('id',mark.get('id'));nxt.set('class','numbered')
    tag=etree.SubElement(nxt,'span',{'class':'equation-tag'})
    tag.text='('+num[mark.get('id')]+')'
    mark.getparent().remove(mark)
# Wrap long displays at explicit separators, preserving the original math and tail prose.
for math in list(frag.xpath('.//math[@display="block"]')):
    tex=math.xpath('string(.//annotation[@encoding="application/x-tex"])')
    if r'\qquad' in tex and r'\begin{' not in tex:
        pieces=tex.split(r'\qquad')
        block=etree.Element('span',{'class':'math-pieces'})
        block.tail=math.tail
        parent=math.getparent()
        for piece in pieces:
            mm=h(convert(chr(36)*2+piece.strip()+chr(36)*2)).xpath('.//math')[0]
            block.append(mm)
        parent.replace(math,block)

section=0; subsection=0
for el in frag.xpath('./h1|./h2'):
    if el.tag=='h1':
        el.tag='h2'; subsection=0
        if el.get('id')!='ai-usage':
            section+=1;el.text=f'{section}. '+el.text
    else:
        el.tag='h3';subsection+=1;el.text=f'{section}.{subsection}. '+el.text
for el in frag.xpath('.//embed|.//img'):
    a=etree.Element('img',src='figure-1.png',alt='Schematic extreme-ray grouping and the exact vertex count ratios through dimension twenty.');a.tail=el.tail
    el.getparent().replace(el,a)
for caption in frag.xpath('.//figure/figcaption'):
    caption.text='Figure 1. '+(caption.text or '')
main=frag.xpath('.//*[@id="thm:main"]')[0]
main.addprevious(etree.Element('span',id='main-result'))
refshtml='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(st)+'</li>' for k,st in refs)+'</ol>'
clean=esc.escape; E=lambda x:clean(x,quote=True)
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
how='<section class="cite-panel" id="citation"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+E(card['title'])+'</em>. '+project+', <time datetime="2026-12-25">25 December 2026</time>. <a href="'+pdf+'">'+pdf+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+E((p/'citation.bib').read_text().strip())+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+E(collect)+'</pre></details></section>'
full='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+E(card['title'])+'</title><style>'+(p/'reader.css').read_text()+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+E(card['title'])+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+flat(frag)+refshtml+how+'</main></body></html>'
out=p.parent.parent/'reading'/slug;out.mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(full)
(out/'figure-1.png').write_bytes((p/'figure-1.png').read_bytes())

