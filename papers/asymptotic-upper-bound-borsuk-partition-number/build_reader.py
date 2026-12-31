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
assert date == "2026-12-31"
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
    # Pandoc does not accept the legacy TeX roman declaration in math.
    # Reader-only formatting, no changes to paper.tex.
    for name in ('prev','lin'):
        fragment=fragment.replace(r'{\rm '+name+'}',r'\mathrm{'+name+'}')
    fragment=fragment.replace(r'\notag','')
    def split_signal(match):
        rows=match.group('rows')
        if r'\label{eq:signal}' not in rows:
            return match.group(0)
        rr=rows.split(r'\\'); assert len(rr)==2
        return '\n'.join(r'\begin{equation}'+r'\begin{aligned}'+row+r'\end{aligned}'+r'\end{equation}' for row in rr)
    fragment=re.sub(r'\\begin\{align\}(?P<rows>.*?)\\end\{align\}',split_signal,fragment,flags=re.S)
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    return subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout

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
        if element.get("id") not in {"ai-usage","reproducibility-and-credits","scope-of-verification"}:
            section += 1
            subsection = 0
            section_label = numbers.get(element.get("id"), str(section))
            element.text = f"{section_label}. " + (element.text or "")
    elif element.tag == "h2":
        element.tag = "h3"
        subsection += 1
        element.text = f"{section_label}.{subsection}. " + (element.text or "")

alt = ("Schematic of two local gates joined by a state transport chain, with ports of either prescribed color.")
for figure in doc.xpath(".//figure"):
    if figure.get("id") == "fig:clause":
        media = figure.xpath('.//embed[@src] | .//img[@src]')
        assert len(media) == 1
        old = media[0]
        assert old.get("src").endswith("figure-1.pdf")
        image = etree.Element("img", src="figure-1.png", alt=alt)
        image.tail = old.tail
        old.getparent().replace(old, image)
        caption = figure.find("figcaption")
        if caption is not None:
            caption.text = "Figure " + numbers["fig:clause"] + ". " + (caption.text or "")

for tbl in doc.xpath(".//div[@id]/table"):
    key=tbl.getparent().get("id")
    if key in numbers:
        caption=tbl.find("caption")
        if caption is not None:
            caption.text = "Table " + numbers[key] + ". " + (caption.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="th:main"]')[0]
main.addprevious(etree.Element("span", id="main-result"))
body = "".join(html.tostring(child, encoding="unicode", method="html") for child in doc)
overview = ('<section aria-label="Editorial overview"><h2 id="editorial-overview">Editorial overview</h2>'
 '<p>The result below establishes an upper exponential base strictly below 1.156979 for Borsuk partitions, which is smaller than the binary lower base for universal equal-diameter ball coverings.</p>'
 '<p>The main idea is to use two successive conditional matchings and the preceding matched input in a Gaussian channel, together with a mixed inverse cost and a normalized test. The companion Gaussian Hessian inequality is also a reweighting of Eriksson’s Section 3 equations (6)–(9), not a separate novelty claim; see <a href="#ref-Eriksson">the working-paper record</a>.</p>'
 '<p>The proof below concerns the classical Borsuk endpoint for arbitrary bounded sets, not just finite sets. The certificate checks finite rational inequalities, not the full analytic argument. Neither exact growth nor a prescribed diameter reduction is determined.</p>'
 '<figure><img src="figure-1.png" alt="The proved upper bound for partitions lies strictly below the lower bound for universal equal-diameter ball coverings. Both are bounds rather than exact rates."><figcaption>Comparison of the two universal bounds. The illustration is an editorial overview, not part of the proof.</figcaption></figure></section>')
body=overview+body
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
    + H.escape(project) + '</a>, December 31, 2026. '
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
        '<a href="#main-result">Main results</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">31 December 2026</p>'
        '<div class="abstract"><p class="abstract-title">Abstract</p>' + abstract + '</div></header>'
        '<div class="article-reader-body reading-body">' + body + reference_html + citation + '</div></main></body></html>\n')

rendered = html.fromstring(page)
ids = rendered.xpath("//*[@id]/@id")
assert len(ids) == len(set(ids)), "Duplicate anchors."
assert rendered.xpath('//*[local-name()="math"]'), "Expected native MathML."
assert not rendered.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]'), "Unconverted math."
for link in rendered.xpath("//a[starts-with(@href,'#')]/@href"):
    assert link[1:] in ids, link
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
