# A cubic transition for colorful Radon radii

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The diameter scale in the main theorem is the largest distance between points of different colors. The proof reduces the two-transversal hitting radius to a finite sign-moment problem, identifies its large-population limit using previously classified continuum energy minimizers, and compares finite populations on either side of the cubic exponent. The cutoff estimate determines its order, not its leading constant. The within-color problem has a different formula.

## Rebuild

Run `python3 make_figure.py` with NumPy, SciPy and Matplotlib to regenerate the figure. The plotted quantiles use the beta distribution of the squared absolute amplitude; no numerical calculation enters a proof. Compile `paper.tex` with `pdflatex -no-shell-escape paper.tex` twice, until references stabilize. The bundled style uses AMS, Latin Modern and hyperref. After compiling, run `python3 build_reader.py` with Pandoc and Python lxml installed to produce the reader and citation. The reader uses native MathML and the collection’s shared typography and navigation.

All mathematical arguments are analytic. The manifest and SHA256SUMS.txt identify the packaged files. The integration sidecars bind card typography and Notes selections to the final reader.
