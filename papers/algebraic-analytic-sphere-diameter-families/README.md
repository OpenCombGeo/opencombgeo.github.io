# Full spherical parts in diameter graphs of algebraic norms

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

For every D≥5 and 2≤s≤floor((D−1)/2), one positively curved norm in R^D with a compact connected nonsingular algebraic unit-sphere component has at least 2^(D−s−1)+1 congruent full affine Euclidean (s−1)-sphere parts with all cross distances one and all within-part distances less than one. In any strictly convex norm, two full spherical parts of affine dimensions s_i and s_j with all cross distances one in a diameter-one set require s_i+s_j+1≤D. The maximum possible common affine dimension is exactly floor((D−1)/2), and the number of full circle parts has optimal exponential base two. No exact count or multiplicative constant, universal graph realization, arbitrary given analytic-norm bound, or Euclidean Borsuk claim is made.

The proof is analytical: it uses the skew or graph lift of antipodal centers, a smooth strongly convex level, relative polynomial approximation preserving the entire closed difference products, and the affine dimension obstruction. Earlier acute and strict antipodal family bounds, the public base-two smooth arc construction, whole-affine-flat lifts, smooth convex interpolation and relative algebraic approximation are credited. The figure is only a schematic of two full circle parts and the product S^1×S^1, represented as a torus for illustration; it is not a three-dimensional realization or computational evidence.

## Contents and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled seven-page manuscript.
- `code/figure.py`, `figure-1.png`: reproducible illustration and preview image.
- `index.html`, `reader.css`, `build_reader.py`: full reading edition with native MathML and its generator.
- `card.json`, `citation.bib`: collection card metadata and citation.
- `integration/`, `build_integration.py`: literal math spans and exact reader-derived Notes excerpts.
- `release-manifest.json`, `SHA256SUMS.txt`: release metadata and payload hashes.

First verify the distributed files with `sha256sum -c SHA256SUMS.txt`. To regenerate, run the following from the extracted directory with Python 3, NumPy, Matplotlib, lxml, Pandoc, and a standard TeX Live installation (including the Latin Modern fonts and AMS, hyperref, geometry, microtype and graphics packages):

```sh
python3 code/figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/compatible/OpenCombGeo/site/tools
```

The paper and illustration are self-contained; the reading edition uses shared site assets. The integration generator additionally needs the canonical collection tools from a compatible site checkout, supplied as its command-line argument. This archive does not deploy the site. PDF metadata and compression can differ with the TeX distribution; the checked appearance and content matter.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
