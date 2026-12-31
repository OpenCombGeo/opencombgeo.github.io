# Projective holes and islands in random point sets

For random points in a convex body, how many projective holes and islands can one expect? When does the answer differ from the usual Euclidean order? For every fixed dimension and tuple size, we determine the worst order up to constants, including the logarithmic factors. A cube attains it. The Euclidean order persists through dimension seven. In dimension eight the cube gives an extra logarithm for twelve or more vertices. The estimates also cover hulls containing a prescribed number or fewer additional sample points. For every fixed strongly convex window, including balls and smooth windows with everywhere positive curvature, the Euclidean order holds in every dimension. The planar results answer Problems 16 and 17 of Balko, Scheucher and Valtr.

## Second edition (31 December 2026)

Adds a proof that every fixed strongly convex affine window, including a Euclidean ball, has the Euclidean order in every dimension. The cube can have a larger order starting in dimension eight. The earlier uniform bounds, cube constructions, invariant sampling estimates and island minima are retained. The first edition remains available as [PDF](../../preprints/projective-holes-islands-random-point-sets.pdf), [HTML](../../reading/projective-holes-islands-random-point-sets/index.html), and [Notes](../../notes/projective-holes-islands-random-point-sets-v1-history/index.html).

## Scope and reproducibility

The arguments are analytic. Uniform sampling on the whole projective space and uniform sampling in a bounded affine window are different models. In the affine model the upper bound holds for every body and the matching order is achieved by a fixed cube. For each fixed strongly convex affine window, including Euclidean balls and positively curved smooth bodies, the Euclidean order instead holds in every dimension and all fixed tuple sizes, uniformly over the allowed occupancies. Constants may depend on the window, and no assertion is made for all smooth windows with vanishing curvature. No universal matching lower bound for each individual body is asserted in exceptional regimes. No deterministic seven-hole theorem is claimed. The diagram illustrates the two opposite facets and transverse scales in the cube construction.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

For HTML regeneration in a disposable copy of the version-specific source folder (with the original project folder beside it), copy the active card before running the reader generator:

    cp ../projective-holes-islands-random-point-sets/card.json .
    python3 -B build_reader.py

## Online edition

[PDF (v2)](../../preprints/projective-holes-islands-random-point-sets-v2.pdf) · [HTML (v2)](../../reading/projective-holes-islands-random-point-sets-v2/index.html) · [Notes (v2)](../../notes/projective-holes-islands-random-point-sets/index.html)
