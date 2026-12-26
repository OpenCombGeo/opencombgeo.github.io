# Diameter partitions of Euclidean cones and Hadamard surfaces

Alexander Tolmachev, 26 December 2026.

The paper proves two exact invariants for every Euclidean CAT(0) cone of finite angle at least 2π: the sharp strict smaller-diameter covering count and the supremum of ordinary diameter-graph chromatic numbers. The proof uses a geometric equality analysis for crossing chords, careful boundary-arc trimming, and the classical angular calculation for the apex disk. The same crossing argument gives a strict three-part cover of every bounded subset of a smooth Hadamard surface. No claims are made about multiple cone singularities, arbitrary CAT(0) spaces, or uniform diameter contraction ratios.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the schematic vector PDF and preview PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, on a LaTeX installation with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are fully analytical; the figure illustrates the arc cover and exact functions but is not a computational certificate. All literature references are to public sources.
