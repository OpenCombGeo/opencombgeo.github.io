# Tverberg partitions for disjoint unions of convex sets

[PDF](../../preprints/disjoint-union-tverberg-partitions.pdf) · [Read online](../../reading/disjoint-union-tverberg-partitions/index.html) · [Overview and history](../../notes/disjoint-union-tverberg-partitions/index.html)

Is the Tverberg number for disjoint unions of convex sets jointly polynomial, and what is its fixed-dimensional order? No: two components per part already force exponential growth in the number of parts. For at least three parts, the fixed-parameter power is determined in every off-diagonal dimension: it equals the smaller of the dimension and the number of parts. The lower constructions use exposed products, slab-preserving saddle lifts and balanced quadratic levels; compatible membership classes give the matching upper bound.

## Scope and reproducibility

The proofs are analytic. Disjointness is imposed within each color, not across different colors. The upper-bound constants are for fixed dimension and number of parts. The equal-component diagonal d=r≥3 and the two-part logarithmic gap in dimensions d≥3 remain open. No classification of arbitrary forbidden subhypergraphs is claimed.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
