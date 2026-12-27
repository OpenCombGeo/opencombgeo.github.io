# Exact volumetric Helly numbers of truncated balls and planar bodies with smooth support

Alexander Tolmachev, 27 December 2026.

This article resolves the isometric exact volumetric Helly question for truncated balls in all dimensions (new range 0<a<1), and proves that among planar bodies with C² angular support functions, disks alone have a finite exact isometric Helly number. The previously known measure-zero contact result of Messina and Soberón is credited. The general classification for arbitrary nonsmooth planar bodies, higher-dimensional smooth bodies, and affine copies is not asserted.

## Files and reproduction

- The complete LaTeX inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice (standard LaTeX, Latin Modern, AMS and hyperref packages).
- Run python3 make_figure.py with NumPy and Matplotlib to regenerate the illustrative plot. The support function is explicit in the text, and the proofs are analytic; no numerical certificate is required.
- Run python3 build_reader.py after the TeX passes (Pandoc and lxml) to build the complete native-MathML reader index.html and citation.bib.
- The public card and exact reader-bound result-overview excerpts are in card.json and integration/. Collection paths: preprints/exact-isometric-helly-truncated-balls-planar.pdf, reading/exact-isometric-helly-truncated-balls-planar/, papers/exact-isometric-helly-truncated-balls-planar/.
- Verify the file integrity with sha256sum -c SHA256SUMS.txt.
