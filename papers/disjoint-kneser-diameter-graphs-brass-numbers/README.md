# Disjoint Kneser diameter graphs and Brass numbers

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Positive unit vectors with prescribed supports and different coordinate sums project onto the zero-sum hyperplane to give arbitrarily many independent copies of a Kneser diameter graph in one fewer dimension. For pairs of indices the elementary star-or-triangle characterization yields the exact number of deletions required for a specified color budget. In particular every d≥5 admits a family of diameter graphs with unbounded deletion cost when k≤d−2 colors are allowed.

This uniform exact realization and deletion count do not determine the full boundary of finite Brass numbers or resolve the question about d-critical subsets. Earlier work covers some of the numerical parameter range, as credited in the text, and the graph-coloring argument is an application of the established problem of unions of intersecting families. The proof is entirely analytic.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source and figure; `paper.pdf`: compiled manuscript.
- `make_figure.py`: generates both figure formats, using Python 3, NumPy and Matplotlib. Its two panels illustrate the exact weighted projection construction; they are not input to the mathematical proof.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived HTML reader, native MathML and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, `integration/`: result card, history labels, exact manuscript excerpts and formula spans for the shared site template.

Run `python3 make_figure.py`. Compile twice with `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex`. Run `python3 build_reader.py` and `python3 build_integration.py` with Pandoc and Python lxml installed. The second LaTeX pass resolves bibliography and cross-references. The reader and the card use the collection's shared style assets. The mathematics does not rely on a numerical search or computer certificate. Verify the distributed payload with `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
