# Covering Grassmannian codes, corners and the density threshold

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The note relates covering Grassmannian codes to a matrix fiber avoidance problem by an exact graph-chart identity and averaging. For fixed parameters, the limiting density is zero precisely at or below the fiber-cardinality threshold; the density implication explicitly credits Filmus and Ihringer's complement lemma. The growth-rate limit at span increment two, binary corner and square equivalences, quantitative all-field corner transfer and the nonbinary exponential bound are proved. No exact binary corner/square exponent, exact positive limiting density, or improvement over stronger prior estimates for larger span increments is claimed.

All arguments are analytic. The diagram of a binary rank-one fiber is illustrative, not a proof certificate.

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- paper.pdf: compiled note.
- index.html, reader.css, build_reader.py: complete reading edition and its native MathML generator.
- card.json, figure-1.png, citation.bib: card metadata, image, citation.
- integration/, build_integration.py: reader-derived Notes excerpts and literal formula spans for the website adapter.
- make_figure.py: generates the figure in both formats.

Rebuild using TeX Live: run pdflatex -interaction=nonstopmode -halt-on-error paper.tex twice; then run python3 build_reader.py and python3 build_integration.py (requires Pandoc and lxml). The illustration generator requires Matplotlib. The reading page uses shared site assets. Verify the distributed payload with sha256sum -c SHA256SUMS.txt. The mathematical arguments were independently reviewed by AI agents, not by formal verification or human referees. This local package is not itself a publication or deployment.
