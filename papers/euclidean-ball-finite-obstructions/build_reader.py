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
    keys=m[2].split(','); add=(', '+m[1]) if m[1] else ''
    return '['+', '.join(r'\href{#ref-'+key+'}{'+str(idx[key])+(add if j==0 else '')+'}' for j,key in enumerate(keys))+']'
raw=re.sub(r'\\Needspace\{[^}]*\}', '', raw)
raw=re.sub(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)\}',cite,raw)
num={'thm:rates':'1','lem:contacts':'2','fig:contacts':'1'}
raw=re.sub(r'\\ref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{'+num[m[1]]+'}',raw)
frag=h(convert(r'\newtheorem{theorem}{Theorem}'+'\n'+r'\newtheorem{lemma}[theorem]{Lemma}'+'\n'+raw))
# Wrap long displays at explicit separators, preserving the original math and tail prose.
for math in list(frag.xpath('.//math[@display="block"]')):
    tex=math.xpath('string(.//annotation[@encoding="application/x-tex"])')
    if r'\tag{1}' in tex:
        block=etree.Element('span',{'class':'numbered','id':'eq:criterion'})
        block.tail=math.tail
        math.tail=None
        math.getparent().replace(math,block)
        block.append(math)
        tag=etree.SubElement(block,'span',{'class':'equation-tag'})
        tag.text='(1)'
    elif r'\qquad' in tex and r'\begin{' not in tex:
        pieces=tex.split(r'\qquad')
        block=etree.Element('span',{'class':'math-pieces'})
        block.tail=math.tail
        parent=math.getparent()
        for piece in pieces:
            mm=h(convert(chr(36)*2+piece.strip()+chr(36)*2)).xpath('.//math')[0]
            block.append(mm)
        parent.replace(math,block)


# Only these four long displays need a dedicated layout at narrow viewports.
# Match their exact normalized TeX to prevent accidental substitutions.
narrow_display = {
    r'\tau_{m,\eta}(B)=\min\{|W|:W\subset B\text{ finite},\ \rho_m(W;B)>\eta\}.':
        r'\begin{aligned}\tau_{m,\eta}(B)&=\min\{|W|:\\&\quad W\subset B\text{ finite},\\&\quad \rho_m(W;B)>\eta\}.\end{aligned}',
    r'\operatorname{dist}(R^{-1}w,F)\ge\delta \quad\text{for all }w\in W\text{ with }\lVert w\rVert_2\ge r_0,':
        r'\begin{gathered}\operatorname{dist}(R^{-1}w,F)\ge\delta\\\text{for all }w\in W\text{ with }\lVert w\rVert_2\ge r_0,\end{gathered}',
    r'\begin{aligned} \lVert rv-(1-t)c_i\rVert_2^2 &\le(1-t)^2\gamma^2+r^2-2(1-t)\kappa r\\ &\le(1-t)^2\gamma^2. \end{aligned}':
        r'\begin{aligned}\lVert rv-(1-t)c_i\rVert_2^2&\le(1-t)^2\gamma^2\\&\quad+r^2-2(1-t)\kappa r\\&\le(1-t)^2\gamma^2.\end{aligned}',
    r'0=\lambda_j\langle v,u_j\rangle+(1-\lambda_j)h \ge-\lambda_j+(1-\lambda_j)h.':
        r'\begin{aligned}0&=\lambda_j\langle v,u_j\rangle+(1-\lambda_j)h\\&\ge-\lambda_j+(1-\lambda_j)h.\end{aligned}',
}
matched=set()
for math in list(frag.xpath('.//math[@display="block"]')):
    tex=' '.join(math.xpath('string(.//annotation[@encoding="application/x-tex"])').split())
    if tex not in narrow_display:
        continue
    assert tex not in matched
    matched.add(tex)
    narrow=h(convert('$$'+narrow_display[tex]+'$$')).xpath('.//math')[0]
    math.set('class','eq-wide')
    narrow.set('class','eq-narrow')
    # Preserve the surrounding prose even when either version is hidden via CSS.
    narrow.tail=math.tail
    math.tail=None
    math.addnext(narrow)
assert matched==set(narrow_display)

for i,el in enumerate(frag.xpath('./h1')):
    el.tag='h2'
    if el.get('id')!='ai-usage':
        el.text=f'{i+1}. '+el.text
for el in frag.xpath('.//embed|.//img'):
    a=etree.Element('img',src='figure-1.png',alt='Three-disc covering of a unit disk with boundary contact points, before and after rotating the covering.');a.tail=el.tail
    el.getparent().replace(el,a)
for caption in frag.xpath('.//figure/figcaption'):
    caption.text='Figure 1. '+(caption.text or '')
main=frag.xpath('.//*[@id="thm:rates"]')[0]
main.addprevious(etree.Element('span',id='main-result'))
refshtml='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(st)+'</li>' for k,st in refs)+'</ol>'
clean=esc.escape; E=lambda x:clean(x,quote=True)
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
how='<section class="cite-panel" id="citation"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+E(card['title'])+'</em>. '+project+', <time datetime="2026-12-25">25 December 2026</time>. <a href="'+pdf+'">'+pdf+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+E((p/'citation.bib').read_text().strip())+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+E(collect)+'</pre></details></section>'
full='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+E(card['title'])+'</title><style>'+(p/'reader.css').read_text()+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+E(card['title'])+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+flat(frag)+refshtml+how+'</main></body></html>'
out=p.parent.parent/'reading'/slug;out.mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(full)
(out/'figure-1.png').write_bytes((p/'figure-1.png').read_bytes())

