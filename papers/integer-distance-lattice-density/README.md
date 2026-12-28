# Integer-distance sets in normed spaces: sharp lattice density and rigidity

Alexander Tolmachev, 28 December 2026. OpenCombGeo technical manuscript.

For a fixed finite-dimensional norm, the note determines the exact limit of
the maximum number of points with positive integer pairwise distances at
most k, divided by k to the dimension. The positive coefficient occurs
precisely for a norm integral on a full-rank lattice. For a polyhedral
unit ball the normalized facet forms define the canonical lattice subgroup.
The full-rank coefficient has a surface-order additive error and
asymptotically extremal sets are within o(k^d) points of a coset-ball
intersection. In deficient lattice rank r, the upper bound is O(k^(d-1))
when r <= d-2 and O(k^(d-1) log(2k)) when r=d-1; the constants may depend
on the fixed norm. The rank-zero planar order is linear. For nonpolyhedral
norms the leading coefficient vanishes, by a credited application of
Kolountzakis's theorem. The relatively dense integer-distance case is a
short application of Kolountzakis and the Iosevich-Laba facet-witness
principle. No solution for arbitrary k-distance sets, general separated
distance spectra, exact finite extremizers, or optimal general deficient
rank exponent is claimed.

The entire proof is analytic. The schematic figure is illustrative,
not a computational proof or certificate.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`, `paper.pdf`:
  complete source and compiled seven-page PDF.
- `make_figure.py`: reproducible figure in PDF and PNG format; requires
  Python 3, Matplotlib, and NumPy.
- `index.html`, `reader.css`, `citation.bib`, `card.json`,
  `history-labels.json`, `build_reader.py`, `build_integration.py`:
  native MathML reader, card, references, and exact Notes regeneration.
- `integration/`: exact literal card math spans and reader-derived
  Notes excerpts for the usual public-site integration.
- `release-manifest.json`, `SHA256SUMS.txt`: checksums and scope.

In a standard LaTeX environment:

    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

The native reader and integration additionally require Pandoc and Python lxml:

    python3 build_reader.py
    python3 build_integration.py

Two independent cold mathematical and bounded primary/AI literature
reviews passed for the exact core and both all-norm corollaries;
two further targeted independent reviews passed for the stronger
dyadic deficient-rank refinement. The older common-facet witness,
Brunn-Minkowski inequality, integer norms, lattice checkerboard lower
coefficient, and nonpolyhedral distance-density theorem are credited
in the text. No absolute historical priority or external journal
review is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
