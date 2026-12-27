# The affine chromatic number of the rational plane

Alexander Tolmachev · 27 December 2026.

**Statement.** For every positive squarefree d, the ordinary unit-distance chromatic number of Q × √d Q is three if d is three modulo four and two otherwise. In particular Sokolov's 2018 planar affine-rational chromatic question has answer three. This does not claim a result for the full quadratic field in both coordinates or for the three-dimensional affine question.

**Proof and reproduction.** The proof is completely symbolic in paper.tex; no computer search or finite decision procedure is required. The figure illustrates the explicit 11-step cycle whose three directions and multiplicities are specified in equations (3) and (4). To regenerate it, run `python3 make_figure.py` with Python and Matplotlib installed. This figure program is not a substitute for the proof, and its visual coordinate approximations are not used in the theorem.

**PDF and HTML.** The ready PDF and native MathML reader are included. Run `pdflatex -no-shell-escape paper.tex` twice with standard TeX Live, Latin Modern, AMS, graphicx, geometry, hyperref and microtype. With Pandoc and Python lxml installed, run `python3 build_reader.py` to recreate the mathematical HTML reader and citation. The reader uses the site's regular typography and Notes navigation. The package also includes the card, reader excerpt metadata, literal card math spans and exact SHA-256 manifest.
