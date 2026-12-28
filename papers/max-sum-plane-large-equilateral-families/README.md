# Large equilateral families in sparse-block maximum-norm products

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a maximum-norm sum X of ℓ lines and r strictly convex normed planes, the largest number a(X) of arbitrarily large classes with all cross distances one is exactly ⌊2^ℓ 3^r/2⌋. A general sparse-block upper bound controls the number of diameter pairs by the balanced multipartite graph count plus C n^(2−1/(s+1)), where s is the number of factors and C is determined by their sparsity bounds. In the line/plane case C=s+1. A weighted bounded-outdegree orientation and disjoint coordinate color palettes give an explicit forbidden multipartite graph; a matching in binary/ternary words and classical Minkowskian Reuleaux arcs attain the lower bound. If a line is present and the factors have the required equilateral sets, the upper invariant is exact for general sparse factors (including products with Euclidean three-dimensional blocks). The quantitative remainder concerns diameter-pair counts, not unrestricted finite unit-distance counts.

The classical all-line invariant, single-plane case, orientation criterion, planar Borsuk and Brass diameter results, Reuleaux properties, three-dimensional factor theorems, and Swanepoel's general leading-coefficient formula are established prior results and credited. The new conclusions concern these specific maximum-norm products and their sparse-factor transfer. No arbitrary normed-space Borsuk claim or exact second-order edge count is made.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible illustration, not a proof certificate.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib and NumPy). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Then run python3 build_reader.py (Pandoc and lxml); for integration sidecars run python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
