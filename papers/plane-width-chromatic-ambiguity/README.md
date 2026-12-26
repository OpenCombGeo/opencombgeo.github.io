# Different chromatic numbers at the same plane-width

Alexander Tolmachev, 26 December 2026.

The paper answers the question of Kamiński, Medvedev and Milanič about determining the chromatic number from plane-width in the negative. It gives a linearly long interval of chromatic numbers at exactly the width of the complete graph for every sufficiently large clique, including connected finite geometric far-distance graphs and an infinite family with the same clique number. The finite packing and isodiametric bounds are classical. A supporting upper estimate uses translated regular hexagonal tilings, without asserting optimality.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the plot of the explicit continuous lower estimate and its leading term in PDF and PNG. The plot is illustrative; it does not report a numerical graph-coloring computation or an optimized diameter.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proofs are analytic. All literature references are published or openly accessible research literature.
