# Diameter partitions of planar Hilbert geometries

Alexander Tolmachev, 26 December 2026.

The paper establishes the sharp three-versus-four dichotomy for strict diameter partitions in arbitrary properly convex planar Hilbert domains, the associated quadrilateral configuration and compact convex covers, and the corresponding ordinary diameter-graph dichotomy. The strict exception concerns the closure of the set, while the ordinary exception concerns membership in the set. The planar Minkowski classification, noncrossing supporting-block argument in Minkowski complete bodies and compact boundary extension strategies are prior, as are the Hilbert metric support-ratio potentials. No novelty is claimed for the classical Minkowski or hyperbolic cases, and no assertion is made for whole unit-distance graphs or for distinguishing two versus three parts.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the schematic PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The results are analytical. The diagram is illustrative, not a numerical certificate. References are published or openly accessible research literature.
