# Near-linear bounds for equilateral sets in smooth norm products

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed p ≥ 1 and every finite family of nonzero finite-dimensional normed spaces whose norms are smooth off the origin, the largest equilateral set in an ℓ_p sum of n factors is O(n log(2n)), with a constant allowed to depend on the family. The theorem applies more generally for blocks of bounded dimension with uniformly bounded signed directional representations of the powered norm. It includes factors whose distance powers are not of negative type. The proof uses a signed Fourier moment form and simultaneous relative approximations on dyadic shells; at even exponents, the frequency cutoff correction is a polynomial span included exactly at each scale. In the intervals 4j < p < 4j+2 the order is sharp by the known scalar lower bound. No sharp order outside these ranges, uniformity over all smooth norms, or general dual equilateral conjecture claim is made.

The scalar growth results, signed Blaschke–Levy representations, logarithmic Fourier forms, dyadic approximations and earlier negative-type product bound are prior and credited. The new scope is the extension to signed smooth finite-dimensional normed blocks for every fixed product exponent. The figure is illustrative, not a numerical certificate.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `make_figure.py`, `figure-1.png`: reproducible illustration.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition and generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: reviewed card math spans and exact reader-derived Notes excerpts.

Rebuild: run `python3 make_figure.py` (Matplotlib and NumPy), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). For deterministic PDF metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` (28 December 2026 00:00 UTC). The reading edition uses shared site assets; this package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
