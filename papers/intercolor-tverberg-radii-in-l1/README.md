# Inter-color Tverberg radii in the Manhattan norm

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note proves a row-sensitive upper bound for complete colorful partitions in real Manhattan spaces. Together with a previously published lower bound it gives the uniform order of the inter-color radius excess. An exact finite optimization for the separate within-color problem implies a strict decrease from one to two colors at odd class sizes at least five. Neither the finite inter-color constant nor its optimal first-order coefficient is claimed.

## Rebuild

Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate the two-panel figure (the connecting curves on the right join the integer color counts). Compile `paper.tex` with `pdflatex -no-shell-escape paper.tex` twice, until references stabilize. The bundled style uses AMS, Latin Modern and hyperref. After compiling, run `python3 build_reader.py` with Pandoc and Python lxml installed to produce the reader and citation. The reader uses native MathML and the collection’s shared typography and navigation.

All mathematical arguments are analytic; there is no numerical proof certificate. SHA256SUMS.txt and release-manifest.json identify the packaged files. The integration sidecars bind card typography and Notes selections to the final reader.
