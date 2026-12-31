# Relative lower shadows and polychromatic tuple colorings for balls and halfspaces

[PDF](../../preprints/higher-ball-tuple-shadow-polychromatic.pdf) · [Read online](../../reading/higher-ball-tuple-shadow-polychromatic/index.html) · [Overview and history](../../notes/higher-ball-tuple-shadow-polychromatic/index.html)

Does the relative shadow criterion for polychromatic tuple colorings apply to Euclidean balls in every dimension? Yes. For any finite point set in dimension D and fixed tuple size t greater than s=floor((D+1)/2), an arbitrary family of t-point ball traces has size at most a constant times the number of s-subsets in its lower shadow. This gives a polynomial threshold in the number of colors at the tuple size asked about by Smorodinsky. The halfspace extension gives a simultaneous coloring for balls, exteriors and halfspaces. The optimal exponent is not claimed.

## Scope and reproducibility

This is an analytic proof. The illustration shows signs and contacts, not an optimal separating function. The coloring implication is due to Smorodinsky; the contribution is the relative estimate for arbitrary subfamilies.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
