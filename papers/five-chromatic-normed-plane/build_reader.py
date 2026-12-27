"""Run after compiling paper.tex twice. Requires Pandoc and lxml."""
from pathlib import Path
import re,subprocess
from lxml import html
from html import escape
from lxml import etree
import json,shutil
D=Path(__file__).resolve().parent
root=D.parent.parent
card=json.loads((D/'card.json').read_text(encoding='utf-8'))
slug=card['slug']
out=root/'reading'/slug if D.parent.name=='papers' and D.name==slug else D
out.mkdir(parents=True,exist_ok=True)
tex=s=(D/'paper.tex').read_text(encoding='utf-8')
aux=(D/'paper.aux').read_text(encoding='utf-8')
s=s.replace(r'\Bigl(',r'\left(').replace(r'\Bigr)',r'\right)')
s=s.replace(r'\includegraphics[width=.73\linewidth]{figures/patch.pdf}',r'\includegraphics{patch.svg}')
s=s.replace(r'\OCGtitleblock','').replace(r'\OCGAIusage',r'\section*{AI Usage}')
s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',lambda _:r'\includegraphics{fig.svg}',s,flags=re.S)
for token in ("\\begingroup\n\\small","\\endgroup",r"\setlength{\itemsep}{.1em}",r"\setlength{\parsep}{0pt}",r"\fontsize{10}{11}\selectfont"):s=s.replace(token,'')
r=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml','--standalone','--wrap=none'],input=s,text=True,capture_output=True,check=True)

if r.stderr.strip():raise RuntimeError(r.stderr)
d=html.fromstring(r.stdout)
d.set('lang','en')
def add(p,t,txt=None,**kw):
    q=etree.SubElement(p,t,**kw)
    q.text=txt
    return q
keys=re.findall(r"\\bibitem\{([^}]+)}",tex);nums=dict(re.findall(r"\\bibcite\{([^}]+)}\{([^}]+)}",aux));labels=dict(re.findall(r"\\newlabel\{([^}]+)}\{\{([^}]+)}",aux));assert set(keys)==set(nums) and len(keys)==22
cits=re.findall(r"\\cite(?:\[([^\]]*)\])?\{([^}]+)}",tex);spans=d.xpath('//span[@data-cites]');assert len(cits)==len(spans)
for el,(loc,ks) in zip(spans,cits):
 kk=ks.split(',');assert el.get('data-cites').split()==kk
 el.set('class','cite-tag');el.text='[';loc=loc.strip().replace(r'\S','§').replace('~','\u00a0')
 for i,k in enumerate(kk):u=add(el,'a',nums[k]+(', '+loc if loc and len(kk)==1 else ''),href='#ref-'+k);u.tail=', ' if i+1<len(kk) else ']'
for q in d.xpath('//a[@data-reference-type]'):
 k=q.get('data-reference');assert k in labels and q.get('href')=='#'+k;q.text='('+labels[k]+')' if q.get('data-reference-type')=='eqref' else labels[k]
bd=d.xpath("//div[@class='thebibliography']")[0];ps=bd.findall('p');assert len(ps)==len(keys)+1 and ps[0].text_content().strip()=='10'
head=etree.Element('h2',id='references');head.text='References';ol=etree.Element('ol')
for k,x in zip(keys,ps[1:]):row=add(ol,'li',id='ref-'+k);row.append(x)
bd.addprevious(head);bd.addprevious(ol);bd.drop_tree()
for el in d.xpath("//h1[not(contains(@class,'title'))]"):el.tag='h2'
for el in d.xpath('//h4'):el.tag='h3';el.set('id',(el.get('id') or '').rstrip('.'))

hd=d.xpath('//header')[0]
hd.set('id','reading')
hd.find('div').set('id','abstract')
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
date=hd.xpath("./p[@class='date']")[0]
date.text='21 December 2026 · Revised 27 December 2026'
proj=etree.Element('p',{'class':'project'})
proj.text='Part of '
add(proj,'a',project,href='https://opencombgeo.github.io/')
date.addprevious(proj)
nav=add(hd,'nav',**{'aria-label':'Article sections'})
for label,href in [('Result overview','../../notes/'+slug+'/'),('Main result','#main-result'),
        ('PDF','../..'+card['pdf']),('Verification','../..'+card['archive']),('How to cite','#citation')]:
    add(nav,'a',label,href=href)
figs=[
 ('fig:patch','patch','A triangular lattice patch with six marked vertices and the unit chords joining them to their rotated images.'),
 ('fig:contacts','analytic-contacts','An illustrative oval touching the disk in six directions and its radial excess.'),
 ('fig:corner','smooth-corner','Two directions in the interiors of adjacent facets survive rounding of a corner.'),
 ('fig:parameter','parameter-window','The intervals from 20/19 to 6/5 and from 5/3 to 19/10 lie on opposite sides of the regular octagon.'),
 ('fig:tiling','octagonal-five','The truncated square and two staggered rows of rectangles labeled by color.')]
for idx,(lab,stem,alt) in enumerate(figs,1):
    el=d.get_element_by_id(lab)
    im=el.find('img')
    pic=etree.Element('picture')
    fn='figure-'+str(idx)
    if idx>1:
        add(pic,'source',media='(max-width: 600px)',srcset=fn+'-mobile.svg')
        shutil.copyfile(D/'figures'/(stem+'-mobile.svg'),out/(fn+'-mobile.svg'))
    im.addprevious(pic)
    pic.append(im)
    im.attrib.clear()
    im.set('src',fn+'.svg')
    im.set('alt',alt)
    shutil.copyfile(D/'figures'/(stem+'.svg'),out/(fn+'.svg'))
    cap=el.find('figcaption')
    cap.text='Figure '+str(idx)+'. '+(cap.text or '')
shutil.copyfile(D/'figures'/'patch.png',out/'figure-1.png')
for cap in d.xpath('//table/caption'):cap.text='Table 1. '+(cap.text or '')
for el in d.xpath("//div[@class='theorem' or @class='proposition' or @class='lemma' or @class='transfer']"):
 k=el.get('id');st=el.find('p/strong');assert st is not None
 if k in labels:st.text=re.sub(r'\d+',labels[k],st.text or '')
 if el.get('class')=='transfer':st.text='Simultaneous transfer theorem';el.set('id','finite-direction-transfer')
math=d.xpath('//math');assert len(math)>500 and all(x.find('semantics/annotation') is not None for x in math) and not d.xpath('//merror|//script')
ds=d.xpath('//math[@display="block"]')
for m in ds:
 ann=m.findtext('semantics/annotation')
 lab=re.search(r'\\label\{([^}]+)\}',ann)
 if lab:
  k=lab.group(1);assert k in labels
  wrap=etree.Element('span',{'class':'ocg-numbered-equation','id':k,'style':'display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:.22em;margin:.55em 0;max-width:100%'});tail=m.tail;m.tail=None;m.addprevious(wrap);wrap.append(m);wrap.tail=tail
  add(wrap,'span','('+labels[k]+')',**{'class':'ocg-equation-tag','style':'font-size:.85em;font-style:normal;white-space:nowrap','aria-label':'equation '+labels[k]})

for el in d.xpath('//head/style'):el.drop_tree()
head=d.find('head')
add(head,'style',(D/'reader.css').read_text(encoding='utf-8'))
add(head,'link',rel='stylesheet',href='../../assets/math-typography.css')
add(head,'script',src='../../assets/math-reading.js',defer='defer')
add(head,'meta',name='dcterms.date',content=card['date'])
body=d.find('body')
body.set('class','article-reader')
main=etree.Element('main',id='content')
main.append(hd)
content=add(main,'div',**{'class':'article-reader-body reading-body'})
for node in list(body):content.append(node)
body.append(main)
for i,h in enumerate(content.xpath('./h2[not(@class) and not(@id="references")]'),1):
    h.text=str(i)+'  '+(h.text or '')
for el in content.xpath('.//a'):
    if el.get('href')=='https://opencombgeo.github.io'+card['archive']:
        el.set('href','../..'+card['archive'])
cite=add(content,'section',id='citation',**{'class':'cite-panel'})
add(cite,'h2','How to cite')
pdf='https://opencombgeo.github.io'+card['pdf']
collection='@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
for j,(title,meta,link,href,bib) in enumerate([
    (card['title'],project+', 21 December 2026. Revised 27 December 2026',pdf,'../..'+card['pdf'],(D/'citation.bib').read_text(encoding='utf-8').strip()),
    (project,'2026','https://opencombgeo.github.io/','https://opencombgeo.github.io/',collection)]):
    if j:add(cite,'h3','Project citation')
    p=add(cite,'p','Alexander Tolmachev. ',**{'class':'cite-entry'})
    add(p,'em',title).tail='. '+meta+'. '
    add(p,'a',link,href=href)
    detail=add(cite,'details',**{'class':'cite-disclosure'})
    add(detail,'summary','Collection BibTeX' if j else 'Standalone BibTeX')
    add(detail,'pre',bib)
ids=d.xpath('//@id')
links=d.xpath("//a[starts-with(@href,'#')]/@href")
assert len(ids)==len(set(ids))
assert all(x[1:] in ids for x in links),[x for x in links if x[1:] not in ids]
assert len(d.xpath('//figure'))==5 and len(d.xpath('//table/tbody/tr'))==6
result=html.tostring(d,encoding='utf-8',doctype='<!doctype html>').replace(b'</source>',b'')
(out/'index.html').write_bytes(result)
print(f'{len(math)} MathML formulas, {len(links)} internal links, {len(figs)} figures, {len(nums)} references')
