# Optimal partial coverings in high dimensions

Alexander Tolmachev, 27 December 2026.

This manuscript proves the sharp limiting covered proportion one minus exp of minus the total density, for arbitrary congruent caps on a high-dimensional sphere with the number of caps tending to infinity at any rate, and for systems of congruent balls in Euclidean space with existing density and covered-proportion limits. It establishes the limiting-value assertion of Hoehner–Kur's conjecture, not the separate monotonicity assertion.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX inputs. Run `pdflatex -halt-on-error paper.tex` twice.
- `make_figure.py` reproduces the illustrative figure using NumPy, SciPy and Matplotlib. The earlier curve is computed from the scalar inequality in Erdős–Few–Rogers (1964); the mathematics is independent of these numerical approximations.
- Run `python3 build_reader.py` after the TeX passes (Pandoc and lxml), to regenerate the complete native-MathML reader `index.html`. The collection's shared MathML CSS and reflow script are linked at the standard site paths.
- `card.json` and the two `integration/` files supply article metadata, literal reviewed formula spans, and the overview excerpts pinned to the exact reader. In the collection the PDF belongs at `preprints/optimal-partial-covering-high-dimensions.pdf`, the reader and PNG at `reading/optimal-partial-covering-high-dimensions/`, and the sources at `papers/optimal-partial-covering-high-dimensions/`.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked folder to verify the distributed file bytes. There are no computational certificates or private dependencies.
