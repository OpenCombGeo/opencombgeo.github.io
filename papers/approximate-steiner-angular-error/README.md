# Sharp angular error bounds for approximate Euclidean Steiner trees

Alexander Tolmachev, 26 December 2026.

The worst relative length excess over the shortest realization of the same full topology is of sharp order ε in dimension two and ε^(2/3) in every dimension d≥3, uniformly over the number of terminals with absolute constants. The planar lower bound is due to Ras, Swanepoel and Thomas (2017); the nonplanar result uses new transverse displacement estimates and a mass-preserving comparison recursion. Rubinstein–Weng–Wormald's unrestricted conjecture is false, and Ras–Swanepoel–Thomas's unrestricted conjecture holds in the plane and fails in dimensions at least three. In higher dimensions we make no lower claim under the additional restriction that a globally minimum Steiner tree on the terminals has the assigned topology, or that a nondegenerate local minimum realizes that topology.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) for the deterministic schematic in PDF and PNG.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The proofs and the construction are analytic, including all constants and the generational recursion. The illustration uses deliberately exaggerated local angles to make the geometric mechanism visible; it is not a numerical or empirical proof. All references are published or openly accessible research literature.
