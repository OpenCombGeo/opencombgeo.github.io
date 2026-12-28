# Exact Borsuk and equilateral numbers of parallel-path Lipschitz norms

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a connected simple graph formed by internally disjoint paths of arbitrary integer lengths with common terminals, the article proves an exact binomial product-sum formula for the equilateral number and the finite, unrestricted and fractional Borsuk numbers of the graph Lipschitz norm. It includes mixed path parities. The key step is simultaneous integer rounding of the path sums in an arbitrary translated unit edge box, followed by a one-dimensional rearrangement. For bipartite parallel-path graphs, the numerical expression is the known Braun–Bruegge facet count; no new facet-count formula is claimed. The result extends to vertex gluings of the specified graph blocks by the standard maximum-norm product argument. It does not claim a result for general series-parallel graphs, weighted metrics, or arbitrary symmetric edge polytopes.

The paper's figure illustrates three paths of lengths 2, 3 and 4 and computes the three binomial products for the example; it is not an exhaustive numerical certificate.

## Reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The complete compiled note is paper.pdf. The script make_figure.py generates the figure PDF and PNG with Python 3 and Matplotlib, including the integer arithmetic in the example.

From an extracted archive, run:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, used by the Pandoc/lxml reader generator to transfer statement, section and equation references. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes the two local sidecars only and does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. Check payload integrity using SHA256SUMS.txt.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
