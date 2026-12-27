# Exact three-piece diameter partitions of Cartesian boxes

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note determines the least maximum diameter of a three-piece partition of an axis-aligned Cartesian box in every finite ℓ_p metric (1 ≤ p < ∞), in all dimensions. The phase boundary is B = 2A/3 for the two largest side lengths A, B; three equal slabs or a two-direction rectangular cut attain the optimum. The lower bound works for arbitrary subsets, with no regularity requirement. A general theorem gives the exact value for continuous strictly increasing separable coordinate costs, which need not themselves define a metric. The classical Euclidean square case of Wenceslas and Lipman (1958) and the elementary two-piece formula are included with attribution and comparison, not as novelty claims.

The proof is analytic: finite corner and edge witnesses, a six-cycle of ordered colors, three possible nonzero square-winding patterns, and an integer lift on the cube graph. It does not depend on a solver, numerical data, a computer-assisted bound, or a formal proof kernel. The scope is fixed Cartesian boxes only, not universal partitions in arbitrary normed spaces, torus partitions, four or more parts, or uniqueness of optimizers.

## Build and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source. Run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, using a standard TeX Live installation.
- `paper.pdf`: full proof in six pages. All formulas and the three square cases are proved in the text.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustrative projected slabs and T-cut. Regenerate with `python3 make_figure.py` using Matplotlib. The second illustration uses an example planar rectangle with A=1, B=0.9 and p=2, with the displayed thickness computed from the exact equation; the figure is not a certificate.
- `build_reader.py`, `reader.css`, `index.html`: reader source and final native MathML page. Run `python3 build_reader.py` using Pandoc and lxml after the two TeX passes, so the exact equation/theorem numbers can be recovered from the auxiliary file.
- `card.json`, `citation.bib`, `integration/`: exact metadata and canonical Notes adapter. Run `python3 build_integration.py PATH_TO_PUBLIC_SITE_TOOLS` with the current public renderer tools directory to regenerate literal formula spans and exact reader-derived Notes excerpts.
- `release-manifest.json` and `SHA256SUMS.txt`: exact payload identity. The archive is complete for the manuscript; the public site's existing assets and tools are external dependencies for its integrated preview, not copied here.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
