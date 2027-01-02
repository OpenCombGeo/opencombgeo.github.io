"""Generate the native-MathML reader from the reviewed manuscript.

Run from the normal author source directory after successful LaTeX compilation.
This is source code only; the rendered HTML must be checked before release.
"""
from pathlib import Path
import html as H
import json
import re
import shutil
import subprocess
from lxml import etree, html

root = Path(__file__).resolve().parent
source = (root / "paper.tex").read_text(encoding="utf-8")
card = json.loads((root / "card.json").read_text(encoding="utf-8"))
slug, title, author, date = (card[key] for key in ("slug", "title", "author", "date"))
project = "OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry"
assert date == "2027-01-02"
assert title

preamble = source[source.index(r"\newtheorem"):source.index(r"\title")]
abstract_source = source.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
body_source = source.split(r"\end{abstract}", 1)[1].split(r"\begin{thebibliography}", 1)[0].replace(r"\OCGAIusage", r"\section*{AI Usage}")
bib_source = re.split(r"\\begin\{thebibliography\}\{\d+\}", source, maxsplit=1)[1].split(r"\end{thebibliography}", 1)[0]
references = re.findall(r"\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)", bib_source, re.S)
reference_numbers = {key: i for i, (key, _) in enumerate(references, 1)}
aux = (root / "paper.aux").read_text(encoding="utf-8")
numbers = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
numbers = {key: value.lstrip("{") for key, value in numbers.items()}
source_labels = re.findall(r"\\label\{([^}]+)\}", source)
assert len(source_labels) == len(set(source_labels))
assert set(source_labels) <= set(numbers), "Compile the manuscript again."

def replace_citation(match):
    locator, keys = match.groups()
    links = []
    for key in keys.split(","):
        key = key.strip()
        number = str(reference_numbers[key])
        content = number + (", " + locator if locator else "")
        links.append(r"\href{#ref-" + key + "}{" + content + "}")
    return "[" + "; ".join(links) + "]"

def convert(fragment):
    fragment = fragment.replace(r"\qedhere", "")
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    result = subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment.replace(r"{\bf1}",r"\mathbf{1}"), text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout.replace("⌀","∅")  # Pandoc maps varnothing to a diameter sign.

    return result

doc = html.fragment_fromstring(convert(body_source), create_parent="div")

# LaTeX labels are the single source of truth for equation, statement, and
# figure numbers. Retain the MathML subtree and place its number beside it.
for math in doc.xpath('.//*[local-name()="math"][@display="block"]'):
    annotations = math.xpath('.//*[local-name()="annotation"]')
    if not annotations:
        continue
    labels = re.findall(r"\\label\{([^}]+)\}", annotations[0].text or "")
    if not labels:
        continue
    label, = labels
    number = numbers[label]
    parent = math.getparent()
    holder = etree.Element("span", id=label, attrib={"class": "numbered"})
    trailing = math.tail
    math.tail = None
    parent.replace(math, holder)
    holder.append(math)
    holder.tail = trailing
    tag = etree.SubElement(holder, "span", attrib={"class": "equation-tag"})
    tag.text = "(" + number + ")"

kinds = {"definition", "theorem", "lemma", "corollary", "proposition"}
for block in doc.xpath(".//div[@id]"):
    key = block.get("id")
    head = block.xpath("./p[1]/strong[1]")
    if key in numbers and head and kinds.intersection(block.get("class", "").split()):
        old = head[0].text or ""
        head[0].text = re.sub(r"\d+(?:\.\d+)*(?=\.?\s*$)", numbers[key], old)

for anchor in doc.xpath(".//a[@data-reference-type]"):
    key = anchor.get("data-reference")
    number = numbers[key]
    anchor.text = "(" + number + ")" if anchor.get("data-reference-type") == "eqref" else number
    anchor.set("href", "#" + key)

# No numbering for the disclosure. For ordinary headings, preserve any
# embedded links or math children while adding the section prefix.
section = subsection = 0
section_label = "0"
for element in list(doc):
    if element.tag == "h1":
        element.tag = "h2"
        if element.get("id") not in {"ai-usage","reproducibility"}:
            section += 1
            subsection = 0
            section_label = numbers.get(element.get("id"), str(section))
            element.text = f"{section_label}. " + (element.text or "")
    elif element.tag == "h2":
        element.tag = "h3"
        subsection += 1
        element.text=f"{section}.{subsection}. "+(element.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="maximum"]')[0]
main.addprevious(etree.Element("span", id="main-theorem-anchor"))
# Preserve the manuscript caption and its MathML; serve the matching raster.
art, = doc.xpath(".//figure")
pic, = art.xpath('./embed[@src="figure-1.pdf"]|./img[@src="figure-1.pdf"]')
pic.tag="img"
pic.set("src","figure-1.png")
pic.set("alt","Two placements of the same complete bipartite graph. In the contact placement the line through the two vertices is perpendicular to the triangle; in the overlap placement it is tilted.")
cap, = art.xpath("./figcaption")
cap.text="Figure 1. "+(cap.text or "")
# Preserve horizontal and vertical rules in the two numerical arrays.
arrays=doc.xpath('.//math[.//annotation[contains(., "hline")]]//mtable')
assert len(arrays)==2
for t in arrays: t.set("class","ruled")
body = "".join(html.tostring(child, encoding="unicode", method="html") for child in doc)
abstract = convert(abstract_source)
reference_html = '<h2 id="references">References</h2><ol>' + "".join(
    '<li id="ref-' + H.escape(key) + '">' + convert(fragment) + "</li>"
    for key, fragment in references
) + "</ol>"
css = (root / "reader.css").read_text(encoding="utf-8")
bib = (root / "citation.bib").read_text(encoding="utf-8")
pdf_url = "https://opencombgeo.github.io/preprints/" + slug + ".pdf"
citation = (
    '<h2 id="citation">How to cite</h2><p>' + H.escape(author) + ', '
    + H.escape(title) + ', <a href="https://opencombgeo.github.io/">'
    + H.escape(project) + '</a>, January 2, 2027. '
    + '<a href="' + H.escape(pdf_url) + '">' + H.escape(pdf_url) + '</a>.</p>'
    + '<details><summary>BibTeX</summary><pre>' + H.escape(bib) + '</pre></details>'
)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="author" content="' + H.escape(author) + '">'
        '<meta name="dcterms.date" content="' + H.escape(date) + '">'
        '<title>' + H.escape(title) + '</title><style>' + css + '</style>'
        '<link rel="stylesheet" href="../../assets/math-typography.css">'
        '<script src="../../assets/math-reading.js" defer></script>'
        '</head><body class="article-reader"><main id="content">'
        '<header id="reading"><nav aria-label="Article sections">'
        '<a href="../../notes/' + slug + '/">Result overview</a>'
        '<a href="../../preprints/' + slug + '.pdf">PDF</a>'
        '<a href="../../verification/' + slug + '.zip">Verification archive</a>'
        '<a href="#main-theorem-anchor">Main results</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">2 January 2027</p>'
        '<div class="abstract"><p class="abstract-title">Abstract</p>' + abstract + '</div></header>'
        '<div class="article-reader-body reading-body">' + body + reference_html + citation + '</div></main></body></html>\n')

rendered = html.fromstring(page)
ids = rendered.xpath("//*[@id]/@id")
assert len(ids) == len(set(ids)), "Duplicate anchors."
assert rendered.xpath('//*[local-name()="math"]'), "Expected native MathML."
assert not rendered.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]'), "Unconverted math."
for link in rendered.xpath("//a[starts-with(@href,'#')]/@href"):
    assert link[1:] in ids, link
# Every source formula, in order, must have a matching annotation.
original = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]|\\begin\{(?:equation|gather)\}(.*?)\\end\{(?:equation|gather)\}|(\\begin\{align\*\}.*?\\end\{align\*\})|(\\begin\{multline\*\}.*?\\end\{multline\*\})", source.split(r"\begin{document}",1)[1], re.S)
def normalized(x):
    for key,value in re.findall(r"\\newcommand\{(\\\w+)\}\{(.*)\}",preamble):
        x=re.sub(re.escape(key)+r'(?![A-Za-z])',lambda _:value,x)
    return ''.join(x.replace(r"{\bf1}",r"\mathbf{1}").replace(r'\qedhere','').replace('{align*}','{aligned}').replace('{multline*}','{gathered}').split())
aa=[normalized(''.join(f)) for f in original]
bb=[normalized(a) for a in rendered.xpath('//math//annotation/text()')]
assert aa==bb,(len(aa),len(bb),[(i,x,y) for i,(x,y) in enumerate(zip(aa,bb)) if x!=y][:3])
nonmath="".join(rendered.xpath("//body//text()[not(ancestor::math) and not(ancestor::pre)]"))
assert not re.search(r"\\[A-Za-z]|\$|\?\?",nonmath)
print("MathML",len(aa),"formulas",len(source_labels),"labels")
assert not rendered.xpath('//merror')
# Check the actual visible case split, constants, contribution bounds,
# statement headings, tags, cross-references and numeric citations.
def cells(t):
    return [[''.join(e.itertext()).strip() for e in row] for row in t.xpath('./mtr')]
cases,=rendered.xpath('//div[@id="sphericalmax"]//mtable')
assert cells(cases)==[['D(N)−1,','N=5,6,'],['D(N),','otherwise.']]
constants,choices=rendered.xpath('//mtable[@class="ruled"]')
assert cells(constants)==[['g','6','7','8','9','10','11'],['c','1.03','1.01','0.99','0.97','0.96','0.95'],['q*','0.376','0.361','0.357','0.362','0.353','0.348'],['r*','0.270','0.235','0.213','0.200','0.185','0.175']]
assert cells(choices)==[['number of free vertices in U','0','1','2','3'],['upper bound','1','0','0','−1']]
k=re.findall(r'\\begin\{(definition|theorem|lemma|corollary)\}',body_source)
assert [n.text_content() for n in rendered.xpath('//div/p/strong')]==[f'{t.title()} {i}' for i,t in enumerate(k,1)]
assert [n.text_content() for n in rendered.xpath('//span[@class="equation-tag"]')]==[f'({i})' for i in range(1,1+body_source.count(r'\begin{equation}'))]
assert [(n.get('href'),n.text_content()) for n in rendered.xpath('//a[@data-reference-type]')]==[('#'+key,('('+numbers[key]+')' if typ=='eqref' else numbers[key])) for typ,key in re.findall(r'\\(eqref|ref)\{([^}]+)\}',body_source)]
keys=[key.strip() for m in re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',body_source) for key in m.split(',')]
assert [(n.get('href'),n.text_content().split(',')[0]) for n in rendered.xpath('//a[starts-with(@href,"#ref-")]')]==[('#ref-'+key,str(reference_numbers[key])) for key in keys]
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
