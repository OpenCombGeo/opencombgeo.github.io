# Arbitrarily many disjoint diametral sets in plane metric graphs

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every positive integer m, a continuous plane geometric graph of maximum degree three has exactly m unordered pairs attaining its intrinsic diameter; each pair is connected by a unique shortest path, and these entire diametral sets are pairwise disjoint as point sets. The union of the graph with all bounded faces equals the enclosing rectangle, ensuring monotonicity in every direction in the sense used by Cáceres, Garijo, Márquez and Silveira (2026, Section 5). This answers their Section 5.2 question about how many disjoint diametral sets a plane geometric graph can have.

The analytic construction starts from a two-hub weighted core with m matching edges. An increasing sequence of rational spoke parameters yields strict slack for every unmatched cross-distance; hub paths and terminal ports preserve it under a subcubic planar refinement. An exact simple polygonal winding realizes the weights as metric lengths, one reserved exterior connector allows a small rectangular boundary without shortcuts, and long pendant tails force precisely the specified diameter pairs, including over points in edge interiors. Rational unit subdivision also gives ordinary unweighted subcubic planar examples.

Farley and Ekim (2026) already construct arbitrarily many disjoint *selected* diametral paths in planar ordinary graphs, and use long attached paths to force diameter pairs. Their central-route alternatives do not yield disjoint entire unions in those examples. We credit these antecedents, the 2024 conference introduction of the graph Borsuk number, and the 2026 continuity/monotonicity framework. No claim is made for a lower bound or unboundedness of the line-cut Borsuk number itself: added cut segments may create shortcuts outside an existing diametral set.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled manuscript.
- figure-1.png, make_figure.py: reproducible schematic of the weighted core and its refinement; coordinates in the drawing illustrate planarity before exact arclength realization, not the assigned weights.
- index.html, reader.css, build_reader.py: native MathML reader and generator.
- card.json, citation.bib: card metadata and citation.
- integration/, build_integration.py: reviewed literal card math spans and exact reader-derived Notes excerpts.

Rebuild the figure with python3 make_figure.py (Matplotlib). Compile paper.tex twice using pdflatex -interaction=nonstopmode -halt-on-error. Run python3 build_reader.py (Pandoc and lxml), then python3 build_integration.py PATH_TO_SITE_TOOLS using the canonical OpenCombGeo site tools. To reproduce deterministic PDF metadata use SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 (28 December 2026 UTC). Verify the distributed payload using SHA256SUMS.txt. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
