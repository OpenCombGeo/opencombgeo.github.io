# Distance incidences and list colorings for analytic norms in three dimensions

Alexander Tolmachev, 26 December 2026.

The first theorem improves the incidence estimate for fixed analytic norms on R³, without claiming a new bound in the Euclidean or smooth algebraic-surface special cases. The second determines both countable list and greedy coloring numbers via a geometric condition, which reduces to a distance-set condition for all even-power norms. The earlier uniform triple-intersection theorem, Komjáth's Euclidean coloring classification, and all general incidence results are explicitly credited. The proof is analytical; no computational certificate is required.

## Reproduction

Run these commands from this directory:

1. `python3 make_figure.py` (NumPy and Matplotlib).
2. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
3. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
