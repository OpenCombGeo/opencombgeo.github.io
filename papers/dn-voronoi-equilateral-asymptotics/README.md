# Equilateral sets in the Voronoi norms of the D-series root lattices

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For the norm on R^n given by the sum of the two largest absolute coordinate values (the Voronoi gauge of the root lattice D_n), the article establishes the asymptotically exact equilateral number, 2^(n−1)(1+O(n^(−1/2))), including the explicit dimension-dependent upper bound in Theorem 1. The proof applies to arbitrary equilateral sets. The lower constructions are the coordinate axes and the even-parity binary code; the upper proof combines coordinate midpoint sign labels, a tournament constraint on local cube graphs, and a count of two-edge paths. The n=2 and n=3 values are prior; this note makes no claim of an exact finite value for n≥4, a general Borsuk-number theorem, or an ambient unit-distance density result. The figure is a schematic of the combinatorial proof, not a numerical experiment.

## Reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The complete compiled note is paper.pdf. The make_figure.py script creates the figure PDF and PNG with Python 3 and Matplotlib. From an extracted archive, run:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, used by the Pandoc/lxml reader generator to transfer statement, section and equation references. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes only the two local sidecars. It does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. SHA256SUMS.txt checks payload integrity.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
