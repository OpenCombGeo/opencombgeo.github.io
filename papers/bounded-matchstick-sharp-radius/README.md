# Sharp radius dependence for the edge deficit of bounded matchstick graphs

Alexander Tolmachev, 26 December 2026.

For every radius r ≥ 1, an n-vertex matchstick graph in a closed radius-r disk has at most (2 − 1/(723r))n + 10r² edges. The asymptotic edge deficit from 2n has sharp radius order 1/r by combining this bound with the compressed-grid lower construction of Gehér, Pach, Swanepoel and Tóth. This answers their Section 4, item 3 question (arXiv:2506.01589v2). The proof combines angular-sector reduction, a bounded-cost augmentation of a narrow rhombus patch to a plane acyclic graph with one source and sink, and a monotone sweep with a bounded number of active train-track labels.

The bound applies to all matchstick graphs, including triangle faces and disconnected graphs. It is not a determination of the exact leading coefficient, and makes no claim about the unrestricted triangle-free or penny-graph problems. General train-track, plane source-sink graph and topological sweeping machinery are credited to the prior literature.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to generate the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, using the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The result is analytical, and the figure illustrates the proof rather than serving as a numerical certificate.
