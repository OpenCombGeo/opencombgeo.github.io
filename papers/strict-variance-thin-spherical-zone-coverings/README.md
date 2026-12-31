# A strict variance bound for multiple coverings by thin spherical zones

[PDF](../../preprints/strict-variance-thin-spherical-zone-coverings.pdf) · [Read online](../../reading/strict-variance-thin-spherical-zone-coverings/index.html) · [Overview and history](../../notes/strict-variance-thin-spherical-zone-coverings/index.html)

How large must the maximum multiplicity of a thin m-fold covering by spherical zones be, when their widths may differ? For each fixed multiplicity m and dimension at least three, sufficiently thin zones in an m-fold cover must overlap in their interiors at some point with multiplicity at least m plus the integer part of twice its square root, plus two. In particular, five interiors must overlap for a single cover. The proof allows unequal widths.

## Scope and reproducibility

The proof is analytic. It gives a strict limiting variance obstruction and separate quantitative estimates in specified growing-multiplicity regimes. The figure illustrates the boundary argument; it is not a computational certificate. No divergence theorem for single covers is asserted.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
