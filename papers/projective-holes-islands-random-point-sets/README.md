# Projective holes and islands in random point sets

[PDF](../../preprints/projective-holes-islands-random-point-sets.pdf) · [Read online](../../reading/projective-holes-islands-random-point-sets/index.html) · [Overview and history](../../notes/projective-holes-islands-random-point-sets/index.html)

For random points in a convex body, how many projective holes and islands can one expect? When does the answer differ from the usual Euclidean order? For every fixed dimension and tuple size, we determine the worst order up to constants, including the logarithmic factors. A cube attains it. The Euclidean order persists through dimension seven. In dimension eight the cube gives an extra logarithm for twelve or more vertices. The estimates also cover hulls containing a prescribed number or fewer additional sample points. The planar results answer Problems 16 and 17 of Balko, Scheucher and Valtr.

## Scope and reproducibility

The arguments are analytic. Uniform sampling on the whole projective space and uniform sampling in a bounded affine window are different models. In the affine model the upper bound holds for every body and the matching order is achieved by a fixed cube. No universal matching lower bound for each individual body is asserted in exceptional regimes. No deterministic seven-hole theorem is claimed. The diagram illustrates the two opposite facets and transverse scales in the cube construction.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
