# Borsuk bounds in the Voronoi norms of the D-series root lattices

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript concerns arbitrary bounded sets in the norm defined by the largest sum of two absolute coordinates, not only the unit ball or the entire unit-distance graph. It gives the finite upper bound min(2^n, 3·2^(n−2)+2n) for the ambient Borsuk number and the uniform asymptotic upper coefficient 2/3. The known equilateral lower coefficient is 1/2. For the residual coordinate graph, a coordinate with a diverging number of nonneighbors gives an upper coefficient 1/2 in that regime. The proof uses a strict cover of the finite vertex set of a slab enclosure, narrow spike classes, sign-label classes and a near-perfect edge cover of an auxiliary 3-uniform hypergraph. The precise hypergraph theorem is Alon–Spencer, *The Probabilistic Method*, 3rd ed., Theorem 4.7.1: it is a tolerant edge-cover theorem, not a regular-hypergraph matching theorem. No optimal asymptotic constant or improvement to the ambient unit-distance chromatic number or avoidance density is asserted.

## Reproduction

The LaTeX source is paper.tex, the shared style is opencombgeo-journal.sty, and the compiled five-page note is paper.pdf. The proof is mathematical; there is no numerical search or solver certificate. The Python script make_figure.py illustrates the three central cells and the two covering classes for one hypergraph edge. Its illustrative value q=1/5 is not used as a restricted assumption in the proof. The figure is supplied as PDF and PNG.

From an extracted archive, with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader generator transfers the equation, statement and section references from paper.aux into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. It does not publish or deploy anything. The card.json, citation.bib, reader.css and index.html files provide the catalogue metadata, citation, and standalone native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
