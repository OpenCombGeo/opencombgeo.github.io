# Isodiametry and rigidity in products of round spheres

[PDF](../../preprints/isodiametry-products-round-spheres.pdf) · [Read online](../../reading/isodiametry-products-round-spheres/index.html) · [Overview and history](../../notes/isodiametry-products-round-spheres/index.html)

How much of a product of round spheres can a set occupy if the sum of the weighted angular distances between any two points is bounded? A ball of half the prescribed diameter maximizes product measure for every bound below the diameter of the product. If all spheres have dimension at least two, every compact maximizer is a ball. If one circle has half-circumference greater than the diameter of the remaining product, we classify all compact maximizers for bounds at least twice that remaining diameter. They include cylinders and sets whose arc sections have moving centers.

## Scope and reproducibility

All proofs are analytic. The metric is a weighted sum of angular distances, not the Riemannian product distance. The figure illustrates the long-circle classification on a torus with circumferences six and two at diameter three; the dashed lines mark the section centers. No classification outside the stated ranges is claimed.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Regenerate the figure and card preview before compilation with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
