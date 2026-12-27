# Exact diameter partitions and plateaus of probability simplices

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note determines the exact m- and (m+1)-piece diameter partition values for the probability simplex on m coordinates, in the inherited ℓ_p metric for every finite p>1. A general formula holds for separations that sum a common continuous strictly increasing convex coordinate cost. The nonlinear clipped-vertex reduction and explicit packed-vector extremum yield exact scalar formulas; Kneser graph witnesses give a long plateau for every fixed p>1 in all sufficiently large dimensions. For p≥2 the plateau is exact from m+1 through 2m−5 pieces for m≥6 and ends strictly at 2m−4. Euclidean ratios are normalized by the original diameter √2, so the plateau for unit-edge simplices is 1/√3. The next exact value and the sharp plateau endpoint for 1<p<2 are not asserted.

The scope is the individual probability simplex, not arbitrary ambient sets, Euclidean spheres, or an arbitrary affine copy in a standard ℓ_p space. The earlier total-variation (p=1) cap reduction and exact formulas, Graham's classical planar triangle cases, and the related numerical six-point tetrahedral packing scale of Birgin and Sobral are explicitly credited. The new theorem is analytic: convex vertex clipping, reverse-sorted extreme vectors of capped simplices, and a Kneser lower bound plus compactness at the first strict decrease. No numerical certificate or proof-kernel artifact is needed.

## Build and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source. Run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, using a standard TeX Live installation.
- `paper.pdf`: complete six-page analytic proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustrative Euclidean scalar functions and exact plateau; regenerate with `python3 make_figure.py` using NumPy and Matplotlib. The arrow shows strict decrease only, not a numerically estimated value. The figure is illustrative, not evidence for the proof.
- `build_reader.py`, `reader.css`, `index.html`: exact native MathML reader. Run `python3 build_reader.py` with Pandoc and lxml after the two TeX passes.
- `card.json`, `citation.bib`, `integration/`: exact metadata and canonical Notes adapter. Run `python3 build_integration.py PATH_TO_PUBLIC_SITE_TOOLS` with the current public renderer tools directory to regenerate literal formula spans and exact reader-derived Notes excerpts.
- `release-manifest.json` and `SHA256SUMS.txt`: exact payload identity. The archive is complete for the manuscript; the public site's existing assets and tools are external dependencies for its integrated preview, not copied here.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
