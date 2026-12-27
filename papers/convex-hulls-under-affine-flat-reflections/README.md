# Convex hulls of a body and its reflections in affine flats

Alexander Tolmachev, 27 December 2026.

The main theorem concerns the maximum hull under a single orthogonal reflection fixing an affine flat pointwise. It solves the intermediate-dimension conjecture and compares this maximum with the translative one. The final corollary gives a strict mixed-volume correction for two equal-volume bodies. The basic two-ball lower bound without that correction is classical. All arguments are analytic; there is no numerical certificate or external data dependency.

Read **paper.pdf** or **index.html**. Regenerate the illustration with **python3 make_figure.py** (NumPy and Matplotlib). Run **pdflatex paper.tex** twice to resolve cross-references, keeping **opencombgeo-journal.sty** and **figure-1.pdf** alongside the source. Regenerate the native-MathML reader with **python3 build_reader.py**, with Pandoc, Python lxml, **paper.aux** and **card.json** present.

**SHA256SUMS** covers the fourteen payloads. The card and two files in **integration/** supply the site metadata, reviewed formula spans and excerpts from this edition.
