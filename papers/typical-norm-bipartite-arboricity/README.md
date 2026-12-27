# Bipartite unit-distance graphs in typical norms

Alexander Tolmachev · 27 December 2026.

**Statement.** For a typical norm in dimension d ≥ 3, a finite simple bipartite graph has an induced unit-distance realization with distinct edge directions exactly when it has arboricity at most d. Sufficiency is stable on an open dense set of norms for each such graph. The maximum number of common unit neighbors of d+1 distinct points is d² for even d or d = 3 and d(d+1) for odd d ≥ 5. The second assertion permits repeated directions and has induced extremizers. The first is not a classification of arbitrary repeated-direction realizations.

**Proof and reproduction.** The proof is fully analytic, with ordinary and signed incidence-matroid partition used in the distance-constraint rank argument. All inequalities, matroid hypotheses, perturbation and stability details, and the three-dimensional projected-cone exception are given in paper.tex. No optimization, search or computer-assisted decision is required. The supplied make_figure.py illustrates horizontal grid arguments and signed transverse nodes; run it with NumPy and Matplotlib to regenerate figure-1.pdf and figure-1.png. The illustration is not part of the proof.

**PDF and HTML.** Compile paper.tex with pdflatex -no-shell-escape paper.tex twice using standard TeX Live, Latin Modern, AMS, graphicx, geometry, hyperref and microtype. With Pandoc and Python lxml installed, run python3 build_reader.py to regenerate the native MathML reader and citation. The reader uses the site's regular typography and Notes navigation. The package includes an exact SHA-256 manifest, card, reader excerpt metadata and literal mathematical card spans.
