# Diameter graphs in typical norms: multipartite realizations and exact extremal counts

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The note establishes the generic diameter graph arboricity bound and a local multipartite realization theorem using independent convex cap interpolation. Tree packing gives sharp linear diameter pair counts; a quantitative forbidden near-Euclidean subgraph lemma and stable simplex existence give the exact relative-typical profile. The global generic saturation onset is exactly 2d+2 in dimensions 3, 4 and 5, and asymptotically 2d+o(d) in higher dimensions. All typicality assertions use the Hausdorff topology; the exact full profile is relative to an open neighborhood of the Euclidean ball. There is no general Borsuk chromatic claim, no unrestricted graph characterization, and no claim that the numerical near-Euclidean obstruction radius is optimal.

All arguments are analytic. The profile graphic illustrates the exact theorem, not numerical evidence.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled note.
- index.html, reader.css, build_reader.py: complete reading edition and its native MathML generator.
- card.json, figure-1.png, citation.bib: card metadata, image, citation.
- integration/, build_integration.py: reader-derived Notes excerpts and literal formula spans for the website adapter.
- make_figure.py: generates the figure in both formats.

Rebuild using TeX Live: run pdflatex -interaction=nonstopmode -halt-on-error paper.tex twice; then run python3 build_reader.py and python3 build_integration.py (requires Pandoc and lxml). The illustration generator requires Matplotlib. The reading page uses shared site assets. Verify the distributed payload with sha256sum -c SHA256SUMS.txt. The mathematical arguments were independently reviewed by AI agents, not by formal verification or human referees. This local package is not itself a publication or deployment.
