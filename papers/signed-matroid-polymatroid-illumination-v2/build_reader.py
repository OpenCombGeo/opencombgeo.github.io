"""Generate the native-MathML reader from the reviewed manuscript.

Run from the normal author source directory after successful LaTeX compilation.
This is source code only; the rendered HTML must be checked before release.
"""
from pathlib import Path
import html as H
import re
import subprocess
from lxml import etree, html

root = Path(__file__).resolve().parent
source = (root / "paper.tex").read_text(encoding="utf-8")
# Edition-specific metadata: the live project card can change on later revisions.
slug = "signed-matroid-polymatroid-illumination"
edition = slug + "-v2"
title = "Illumination of signed matroid and real polymatroid independence bodies"
author = "Alexander Tolmachev"
date = "2027-01-01"
project = "OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry"
assert (r"\title{" + title + "}") in source and (r"\author{" + author + "}") in source
assert r"\date{1 January 2027 \textperiodcentered{} v2 (first published 30 December 2026)}" in source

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
    fragment = fragment.replace(r"\notag", "")
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    return subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout.replace("⌀","∅")  # Pandoc maps varnothing to a diameter sign.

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
        element.text = f"{section_label}.{subsection}. " + (element.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="thm:main"]')[0]
main.addprevious(etree.Element("span", id="main-theorem-anchor"))
# Preserve the manuscript caption and its MathML; serve the matching raster.
art, = doc.xpath(".//figure")
pic, = art.xpath('./embed[@src="figure-1.pdf"]|./img[@src="figure-1.pdf"]')
pic.tag="img"
pic.set("src","figure-1.png")
pic.set("alt",'Four plus signs on a directed cycle, with prescribed signs at the first and third vertices. Only the dashed transition into the first vertex violates its sign rule.')
cap, = art.xpath("./figcaption")
cap.text="Figure 1. "+(cap.text or "")
body = "".join(html.tostring(child, encoding="unicode", method="html") for child in doc)
abstract = convert(abstract_source)
reference_html = '<h2 id="references">References</h2><ol>' + "".join(
    '<li id="ref-' + H.escape(key) + '">' + convert(fragment) + "</li>"
    for key, fragment in references
) + "</ol>"
css = (root / "reader.css").read_text(encoding="utf-8")
bib = (root / "citation.bib").read_text(encoding="utf-8")
pdf_url = "https://opencombgeo.github.io/preprints/" + edition + ".pdf"
citation = (
    '<h2 id="citation">How to cite</h2><p>' + H.escape(author) + ', '
    + H.escape(title) + ', <a href="https://opencombgeo.github.io/">'
    + H.escape(project) + '</a>, January 1, 2027 · v2. '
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
        '<a href="../../preprints/' + edition + '.pdf">PDF</a>'
        '<a href="#main-theorem-anchor">Main result</a><a href="../../verification/signed-matroid-polymatroid-illumination-v2.zip">Verification</a><a href="../../notes/signed-matroid-polymatroid-illumination/#history">History</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">1 January 2027 · v2 (first published 30 December 2026)</p>'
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
original = re.findall(r"\$([^$]*)\$|\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(\\begin\{align\*\}.*?\\end\{align\*\})|(\\begin\{multline\*\}.*?\\end\{multline\*\})", source.split(r"\begin{document}",1)[1], re.S)
normalized = lambda x: ' '.join(x.replace('{align*}','{aligned}').replace('{multline*}','{gathered}').split())
aa=[normalized(''.join(f)) for f in original]
bb=[normalized(a) for a in rendered.xpath('//math//annotation/text()')]
assert aa==bb,(len(aa),len(bb),[(i,x,y) for i,(x,y) in enumerate(zip(aa,bb)) if x!=y][:3])
nonmath="".join(rendered.xpath("//body//text()[not(ancestor::math) and not(ancestor::pre)]"))
assert not re.search(r"\\[A-Za-z]|\$|\?\?",nonmath)
print("MathML",len(aa),"formulas",len(source_labels),"labels")
assert not rendered.xpath('//merror')
for subset in ({"definition"}, kinds - {"definition"}):
    statements = [n for n in rendered.xpath("//div[@class]") if subset.intersection(n.get("class").split())]
    for i,n in enumerate(statements,1):
        heading=n.xpath("./p[1]/strong[1]")[0].text
        assert int(re.search(r"[0-9]+",heading)[0])==i,heading
assert len(rendered.xpath('//li[starts-with(@id,"ref-")]'))==len(references)
assert set(re.findall(r"\\href\{([^}]+)\}",source))<=set(rendered.xpath('//a/@href'))
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
