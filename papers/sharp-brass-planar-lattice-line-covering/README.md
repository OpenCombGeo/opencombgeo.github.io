# The sharp planar constant for Brass's lattice-line covering problem

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note determines the constant in the plane: every finite convex set of lattice points covered by N affine lines can be covered by at most floor(5N/3) parallel lines, and the factor 5/3 is attained by a ten-point lattice triangle. The proof also gives the uniform bound ceil(4(N+2)/3), with no asymptotic optimality claim. This resolves the dimension-two instance of Brass's problem from *Research Problems in Discrete Geometry* (2005), Section 10.2, Problem 3, restated by Bezdek and Verreault. It does not resolve Corzatt's different four-direction conjecture or the Bezdek–Hausel conjecture for lattice width.

The proof combines a new row-counting lemma with the classical lattice-width/diameter inequality and normalization of Bárány and Füredi (2001). Ten residual cases with N from 2 through 8 are excluded by a finite, exhaustive exact search with a completeness proof. The supplementary archive contains the independently replayed standard-library Python verifier, its expected output, documentation and checksums. No sampled cases are used in the theorem.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the manuscript and its typeset edition. Compile paper.tex twice using pdfLaTeX with ordinary TeX Live (AMS, Latin Modern, geometry, graphicx, microtype, hyperref, xcolor).
- `figures/figure-1.pdf`, `figures/figure-1.png`, `figures/make_figure.py`: illustration of the sharp triangle. Run `python3 figures/make_figure.py` (Matplotlib) to reproduce it. The drawing is not a computational certificate.
- `verification.zip`: exact proof supplement. Extract it to a new directory, verify its SHA256SUMS.txt, then run `python3 -B verify.py`. Compare the ten PASS lines to the expected output while disregarding measured time. See the enclosed README.md for exact commands, test ordering, rationale and arithmetic requirements. A failed or interrupted run does not constitute a certificate.
- `card.json`, `citation.bib`, `index.html`, `reader.css`, `build_reader.py`: article metadata, native MathML reader and source converter. Compile TeX first, then run `python3 -B build_reader.py`.
- `ADAPTER-README.md`, `adapter-manifest.json`, `approved-payload-map.json`, and `integration/`: additive integration package for the existing verified OpenCombGeo renderer. See the adapter README for exact commands.
- Run `sha256sum -c SHA256SUMS.txt` to verify every delivered file. PDF generation metadata can differ on rebuild.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
