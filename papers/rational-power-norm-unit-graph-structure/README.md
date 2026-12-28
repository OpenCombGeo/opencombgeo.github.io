# Arithmetic structure of rational power-norm unit-distance graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/rational-power-norm-unit-graph-structure.pdf) and [native MathML reader](../../reading/rational-power-norm-unit-graph-structure/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript studies the ordinary unit-distance graph on rational-coordinate points in the inherited ℓ_p norm, p>1. It describes the additive component subgroup by prime-denominator bounds and a binary parity subspace. For a reduced rational p=a/b, positivity and a Galois argument reduce units to rational a-th power representations. Connectivity and bipartiteness depend only on a; they are determined exactly for numerator 3 and numerator 4 in every dimension. The component subgroup for numerator 4 in dimensions 12–15 is precisely the odd-denominator lattice Z_(2)^d, but its full odd-prime spectrum in dimensions 3–11 remains undetermined.

The isomorphism theorem uses only source coordinate-two-circle closure. It gives exponent identification and signed-coordinate-permutation rigidity on each component, with no across-component affine claim. This condition is verified for the cubic and quartic numerator cases in dimension at least three, and in sufficiently large dimensions for every reduced rational p≠2. The old affine mechanism and finite-dimensional norm embedding theorems are cited explicitly.

For denominator b≥3, rational unit cliques are weighted binary equidistant codes. The exact d+1 equality criterion combines a Hadamard matrix of order d+1 with the integer a-th-power condition on (d+1)/2. The asymptotic clique number is d(1+o(1)), and the first triangle dimension is 3s_a(1/2), where s_a(c) is the smallest number of nonnegative rational a-th powers with sum c. For p=4/3 the first triangle is in dimension 24. Below dimension 32 the clique problem reduces exactly to binary codes at Hamming distance 16 (taking the maximum with two). All clique assertions concern rational unit distance, or another specified positive rational common distance after scaling; arbitrary irrational common distances and real ambient clique bounds are not claimed. A final corollary gives the countable-exceptional exponent contrast using the classical Frankl–Wilson construction. It does not determine all exceptional irrational exponents or exact chromatic numbers.

The classical Waring, Fermat, rational cubic parametrization, Elkies density, Hadamard, power-norm embedding, Frankl–Wilson, and existing affine/Galois methods are fully credited. The note makes no new number-theory, Hadamard-construction, or general real-space Borsuk claim.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `figure-1.png`, `make_figure.py`: schematic of quartic arithmetic phases and a rational unit triangle. No computational certificate is required for the proofs.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and generator.
- `card.json`, `citation.bib`: result card and citation.
- `integration/`, `build_integration.py`: reviewed literal spans and exact reader-derived Notes excerpts.

Rebuild the figure using `SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py` (Matplotlib). Compile the LaTeX source twice using `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`. Set `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` for deterministic PDF metadata. Build the reader with `python3 build_reader.py` (Pandoc and lxml), then regenerate the reviewed sidecars using `python3 build_integration.py PATH_TO_SITE_TOOLS` with the canonical OpenCombGeo site tools. Verify the payload by `sha256sum -c SHA256SUMS.txt`. This package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
