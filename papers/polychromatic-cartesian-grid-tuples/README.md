# Sharp-order polychromatic coloring of tuples on Cartesian grids

[PDF](../../preprints/polychromatic-cartesian-grid-tuples.pdf) · [Read online](../../reading/polychromatic-cartesian-grid-tuples/index.html) · [Overview and history](../../notes/polychromatic-cartesian-grid-tuples/index.html)

How many grid points force a box or a ball to contain a tuple of every color under an optimal coloring? On complete Cartesian grids in any fixed dimension, one coloring works simultaneously for boxes and balls. The threshold is of order the tuple size times the corresponding root of the number of colors. For pairs on a planar grid this gives a square-root threshold, resolving the logarithmic gap asked about by Biniaz and coauthors.

## Scope and reproducibility

The proof is analytic. The figure script also checks every relevant aligned box in the illustrated period and inclusion of the highlighted inner box in the ball. It is not a computational certificate for the general theorem. Arbitrary sparse grids and optimal multiplicative constants are outside the claim.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
