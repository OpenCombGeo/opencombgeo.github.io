# A sharp logarithmic coloring threshold for the random Borsuk graph

## Public checkout and reproduction

- [Compiled PDF](../../preprints/random-borsuk-logarithmic-sharp-threshold.pdf) and [native MathML reader](../../reading/random-borsuk-logarithmic-sharp-threshold/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

## Result and scope

For each fixed sphere dimension d ≥ 5, the final coloring transition of the random nearly-antipodal graph on independent uniform points of the unit sphere occurs at a sharp logarithmic threshold with a positive finite constant. The proof is analytical: it extracts a local odd-degree coloring defect from a high-parameter colorable sample, then implants its fixed pair of antipodal empty-cell patterns into independent placements at the lower parameter. It resolves Conjecture 56 of Acitores Montero, Irlbeck, Müller and Stehlík (arXiv:2603.05467v2), and the corresponding Conjecture 4.51 in Irlbeck's thesis, in the stated dimensions. It gives no numerical threshold value, no answer to the small-dimensional or intermediate-threshold questions, and no assertion about exact Euclidean diameter graphs or finite counterexamples to the classical Borsuk conjecture.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`: full scientific manuscript and article style.
- `paper.pdf`: compiled paper. All mathematical arguments are in the text; there is no computational proof or numerical certificate.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: reproducible schematic of the equator deformation and local defect extension, not numerical evidence.
- `card.json`, `citation.bib`, `index.html`, `reader.css`, `build_reader.py`: result-card metadata, citation, native MathML article reader, styles and reader-generator source.
- `integration/card_math_spans.json`, `integration/note_public_excerpts.json`, `build_integration.py`: literal reviewed card-formula spans and source-exact native MathML Notes excerpts and their generator. `SHA256SUMS.txt` identifies the exact payloads.

Run `python3 make_figure.py` (Python 3, Matplotlib, NumPy). The diagram is schematic only and does not prove a separate low-dimensional statement. Compile `pdflatex -halt-on-error -interaction=nonstopmode paper.tex` twice (standard TeX Live with the packages imported by the style, including Latin Modern). For a byte-deterministic PDF use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` with the same TeX installation. Run `python3 build_reader.py` after compiling; it requires Pandoc with native MathML output and Python lxml. Run `python3 build_integration.py /path/to/current/site/tools` with the actual public OpenCombGeo source-renderer tools, including `math_markup.py` and `collect_note_public_excerpts.py`. The article reader links to the site's shared math typography and script assets. The standalone reader retains native MathML in HTML; the PDF is independently usable. Check the payloads with `sha256sum -c SHA256SUMS.txt` after extraction.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
