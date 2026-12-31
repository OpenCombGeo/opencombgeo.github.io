# Maximum Jacobian rank of embedded quadrilateral grid tori

[PDF](../../preprints/quad-torus-legendre-max-rank.pdf) · [Read online](../../reading/quad-torus-legendre-max-rank/index.html) · [Overview and history](../../notes/quad-torus-legendre-max-rank/index.html)

Which Cartesian quadrilateral grid tori admit an embedded realization with independent face-coplanarity equations? Every p by q grid with p,q at least three, except the 3 by 3 grid. The maximum rank is pq in the nonexceptional cases and eight in the classical exceptional case. A simultaneous strip subdivision creates full rank from the deficient base and can be perturbed into an embedding with strictly convex planar quadrilaterals and distinct adjacent planes. The result determines maximum rank, not generic rank on every algebraic component or a historical parameter count.

## Scope and reproducibility

The argument is analytic. No numerical certificate or external solver is needed. The three by three closure is classical. Our focus is the simultaneous subdivision that creates full rank and genuine creases. The proof does not classify generic rank on every algebraic component, general skew periods, arbitrary genera, or edge lengths.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
