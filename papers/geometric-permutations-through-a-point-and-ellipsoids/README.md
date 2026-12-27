# Geometric permutations through a point and a characterization of ellipsoids

This paper proves the sharp count of orders induced by lines through one fixed point, as well as a characterization of ellipsoids via three disjoint homothets. In the plane the characterization requires a twice continuously differentiable boundary of positive curvature; in higher dimensions central symmetry is also assumed. The mathematical arguments are analytical. No external dataset, search, or numerical certificate is required.

## Reproducing the documents

1. Run `python3 make_figure.py` with NumPy and Matplotlib. The construction draws two circles and a linearly transformed circle in three adjacent sectors. The contact locations and shapes are computed from the coordinates in the script. It depicts the initial tangent construction, before the small enlargement in the proof.
2. Keep the provided style file and vector figure next to `paper.tex` and run `pdflatex -no-shell-escape paper.tex` twice, using normal pdfLaTeX, Latin Modern and standard AMS, hyperlink and graphics packages.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The native-MathML reader and BibTeX citation are generated directly from the manuscript. The reader uses the site's shared typography and reading script.

The two integration sidecars bind the literal card text and reviewed Notes excerpts to the accepted materials. The manifest and checksum list bind all publication files.
