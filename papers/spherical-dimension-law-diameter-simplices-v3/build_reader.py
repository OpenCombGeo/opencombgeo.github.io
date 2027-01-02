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
assert date == "2026-12-28"
edition=card["citation_id"]
assert card["edition_date"] == "2027-01-02"
assert title == "Dimension laws for pairs of diameter simplices"

preamble = source[source.index(r"\newtheorem"):source.index(r"\title")]
abstract_source = source.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
body_source = source.split(r"\end{abstract}", 1)[1].split(r"\begin{thebibliography}", 1)[0].replace(r"\OCGAIusage", r"\section*{AI Usage}")
bib_source = re.split(r"\\begin\{thebibliography\}\{\d+\}", source, maxsplit=1)[1].split(r"\end{thebibliography}", 1)[0]
references = re.findall(r"\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)", bib_source, re.S)
reference_numbers = {key: i for i, (key, _) in enumerate(references, 1)}
aux = (root / "paper.aux").read_text(encoding="utf-8")
numbers = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
numbers = {key: value.lstrip("{") for key,value in numbers.items()}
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
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    return subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout

# Separate the two numbered rows and modernize the roman font switch
# for Pandoc. The reviewed source is unchanged.
left,rows=body_source.split(r"\begin{align}")
rows,right=rows.split(r"\end{align}")
rows=rows.split(r"\\")
assert len(rows)==2 and all(r.count("&=")==1 for r in rows)
body_source=left+"\n".join(r"\begin{equation}"+r.replace("&=","=")+r"\end{equation}" for r in rows)+right
body_source=body_source.replace(r"{\rm res}",r"{\mathrm{res}}")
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
    label = labels[0]
    assert label in numbers
    parent = math.getparent()
    holder = etree.Element("span", id=label, attrib={"class": "numbered"})
    trailing = math.tail
    math.tail = None
    parent.replace(math, holder)
    holder.append(math)
    holder.tail = trailing
    tag = etree.SubElement(holder, "span", attrib={"class": "equation-tag"})
    tag.text = "(" + numbers[label] + ")"

kinds = {"definition", "theorem", "lemma", "corollary", "proposition"}
counter=0
for block in doc.xpath(".//div[@class]"):
    if not kinds.intersection(block.get("class").split()):
        continue
    counter+=1
    key=block.get("id")
    if key: assert numbers[key]==str(counter)
    head=block.xpath("./p[1]/strong[1]")[0]
    head.text,n=re.subn(r"\d+(?:\.\d+)*(?=\.?\s*$)",str(counter),head.text)
    assert n==1, head.text
assert counter==17

for anchor in doc.xpath(".//a[@data-reference-type]"):
    key = anchor.get("data-reference")
    number = numbers[key]
    anchor.text = "(" + number + ")" if anchor.get("data-reference-type") == "eqref" else number
    anchor.set("href", "#" + key)

# No numbering for the disclosure. For ordinary headings, preserve any
# embedded links or math children while adding the section prefix.
section = subsection = 0
for element in list(doc):
    if element.tag == "h1":
        element.tag = "h2"
        if element.get("id") not in {"ai-usage"}:
            section += 1
            subsection = 0
            element.text = f"{section}. " + (element.text or "")
    elif element.tag == "h2":
        element.tag = "h3"
        subsection += 1
        element.text = f"{section}.{subsection}. " + (element.text or "")

alt = ("Minimum dimension versus squared radius for disjoint simplices with eleven or twelve vertices each; cross distances of one are allowed.")
for figure in doc.xpath(".//figure"):
    if figure.get("id") == "fig:phase":
        media = figure.xpath('.//embed[@src] | .//img[@src]')
        assert len(media) == 1
        old = media[0]
        assert old.get("src").endswith("figure-1.pdf")
        image = etree.Element("img", src="figure-1.png", alt=alt)
        image.tail = old.tail
        old.getparent().replace(old, image)
        caption = figure.find("figcaption")
        if caption is not None:
            caption.text = "Figure " + numbers["fig:phase"] + ". " + (caption.text or "")

alt = ("Dimensions for two eight-vertex simplices with and without strict cross distances. The strict minimum drops from fifteen at the critical radius to twelve above it.")
for figure in doc.xpath(".//figure"):
    if figure.get("id") == "fig:strictphase":
        media = figure.xpath('.//embed[@src] | .//img[@src]')
        assert len(media) == 1
        old = media[0]
        assert old.get("src").endswith("figure-2.pdf")
        image = etree.Element("img", src="figure-2.png", alt=alt)
        image.tail = old.tail
        old.getparent().replace(old, image)
        caption = figure.find("figcaption")
        if caption is not None:
            caption.text = "Figure " + numbers["fig:strictphase"] + ". " + (caption.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="th:global"]')[0]
main.addprevious(etree.Element("span", id="main-result"))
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
    + H.escape(project) + '</a>, Version 3, January 2, 2027. '
    + '<a href="' + H.escape(pdf_url) + '">' + H.escape(pdf_url) + '</a>.</p>'
    + '<details><summary>BibTeX</summary><pre>' + H.escape(bib) + '</pre></details>'
)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="author" content="' + H.escape(author) + '">'
        '<meta name="dcterms.date" content="' + H.escape(card["edition_date"]) + '">'
        '<title>' + H.escape(title) + '</title><style>' + css + '</style>'
        '<link rel="stylesheet" href="../../assets/math-typography.css">'
        '<script src="../../assets/math-reading.js" defer></script>'
        '</head><body class="article-reader"><main id="content">'
        '<header id="reading"><nav aria-label="Article sections">'
        '<a href="../../notes/' + slug + '/">Result overview</a>'
        '<a href="../../preprints/' + edition + '.pdf">PDF</a>'
        '<a href="../../preprints/' + slug + '.pdf">First edition</a>'
        '<a href="../../preprints/' + slug + '-v2.pdf">Second edition</a>'
        '<a href="#main-result">Main results</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">2 January 2027 · v3 (first published 28 December 2026)</p>'
        '<div class="abstract"><p class="abstract-title">Abstract</p>' + abstract + '</div></header>'
        '<div class="article-reader-body reading-body">' + body + reference_html + citation + '</div></main></body></html>\n')

rendered = html.fromstring(page)
ids = rendered.xpath("//*[@id]/@id")
assert len(ids) == len(set(ids)), "Duplicate anchors."
assert rendered.xpath('//*[local-name()="math"]'), "Expected native MathML."
assert not rendered.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]'), "Unconverted math."
for link in rendered.xpath("//a[starts-with(@href,'#')]/@href"):
    assert link[1:] in ids, link
assert rendered.xpath("//img/@src") == ["figure-1.png", "figure-2.png"]
(root / "index.html").write_text(page, encoding="utf-8")
