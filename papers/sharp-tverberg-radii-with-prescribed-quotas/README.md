# Sharp radii for Tverberg partitions with prescribed quotas

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The paper proves a dimension-free Hilbert-space partition theorem with prescribed color quotas and individual radius allowances. In particular it determines the exact radius with arbitrary prescribed uncolored sizes and with unspecified sizes, including a nonintegral average. The final section proves the proportional-quota result for closed geodesic convex hulls in complete CAT(0) spaces. The argument is analytic. No data or numerical certificate is required for the theorem.

## Rebuild

- Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate the explanatory vector figure and PNG. The dots are the integer part sizes; the connecting curves show their continuous formulas.
- Compile `paper.tex` with `pdflatex -no-shell-escape paper.tex` twice, until references stabilize. The bundled project style uses the standard AMS and Latin Modern packages and hyperref.
- After compiling, run `python3 build_reader.py` with Pandoc and Python lxml installed. The reader contains native MathML and uses the collection's shared typography and navigation.
- `release-manifest.json` and `SHA256SUMS.txt` record the original files. The two integration sidecars bind card typography and Notes selections to the reviewed reader.
