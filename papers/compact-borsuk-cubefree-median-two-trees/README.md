# Borsuk numbers of cube-free median complexes and pairs of real trees

## Public checkout and reproduction

- [Compiled PDF](../../preprints/compact-borsuk-cubefree-median-two-trees.pdf) and [native MathML reader](../../reading/compact-borsuk-cubefree-median-two-trees/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a finite connected nontrivial cube-free median graph realized by rectangles with positive split-class weights and the sum metric, the Borsuk number for compact subsets of positive diameter is exactly the largest equilateral cardinality. If there are squares, this number is the maximum of the largest vertex degree, two plus the largest number of squares incident to an edge, and four. For a tree, it is the larger of the largest vertex degree and two. The sharp universal bound for maximum degree Δ≥2 is max(4,Δ+1). The equivalent two-compatible Buneman formulation uses the classical tight-span isometry and the inherited sum metric. For a fixed pair of nontrivial real trees of finite maximal valencies Δ_1, Δ_2, the sum-metric product has exact compact-subset Borsuk number Δ_1+Δ_2, also attained by a finite equilateral set. Neither tree need be complete. These are ambient supremum invariants, not the partition numbers of every subset.

The proof uses the half-diameter center supplied by classical hyperconvexity, an initial local signed-axis color in the finite-coordinate model, and a compact branch-coloring argument in the tree product. It supplies positive strict diameter margins for infinite compact subsets, not merely a coloring of exact diameter pairs. The finite real-tree product center proof uses convex tubes, the tree four-point identity and finite Helly; compact hulls allow passage to compact sets without completeness. The old injectivity, single-tree center and branch argument, median graph structure and axis witness construction are not claimed new. The precise prior includes Chepoi's 2000 Theorem 7.8, the two-compatible Buneman theorems of Dress–Huber–Moulton and Herrmann et al., the squaregraph and dendron studies of Bandelt–Chepoi–Eppstein, and the discrete tree edge-deletion center-degree formula of Cáceres–Garijo–Márquez–Silveira (Proposition 6.1). We do not solve the graph-cut formulation, rank-three or higher complexes, other product metrics, or arbitrary bounded noncompact sets of infinite tree products.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible schematic of local signed directions, not an isometric projection.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. For deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
