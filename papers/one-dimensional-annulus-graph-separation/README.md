# Separation of one-dimensional annulus graph classes

[PDF](../../preprints/one-dimensional-annulus-graph-separation.pdf) · [Read online](../../reading/one-dimensional-annulus-graph-separation/index.html) · [Overview and history](../../notes/one-dimensional-annulus-graph-separation/index.html)

Can two different annulus ratios greater than one define comparable graph classes on the line? No. Each class contains a finite graph absent from the other. The minimum size of such a separator is comparable to the least height of a rational between the two ratios, with different endpoint conventions in the two directions.

## Scope and reproducibility

All proofs are analytical. The diagram shows two rational comparisons at ratio two. It omits the anchors used to force the order, and does not display every edge of the graph. Use python3 -B make_figure.py before compilation to regenerate figure-1.pdf, figure-1.svg and figure-1.png. The result is specific to one dimension.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
