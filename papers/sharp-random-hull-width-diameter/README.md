# Sharp widths and diameters of random convex hulls

Alexander Tolmachev, 27 December 2026.

This manuscript proves exact all-sample-size expectation bounds for the first intrinsic volume of random convex hulls, a strict sharp stochastic upper bound for all one-dimensional log-concave sample ranges on a fixed interval, an upper increasing-convex comparison for the hull under compact log-concave sampling, a stochastic directional and diameter lower comparison under uniform sampling, and a finite positive-concavity-power extension with effective parameter d + alpha. The first-moment width bounds for two points are due to Bonnet et al.; the three-point expectations follow by semiperimeter. The lower increasing-concave comparison gives sharp lower moments of order at most one; both ordinary stochastic comparisons for the normalized first intrinsic volume fail in general, as the ball examples demonstrate, and no sharp lower moment of order above one is asserted.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX inputs. Run `pdflatex -halt-on-error paper.tex` twice.
- `make_figure.py` reproduces the figure with SciPy, NumPy and Matplotlib using the explicit integral. The proof does not depend on numerical integration.
- Run `python3 build_reader.py` after the TeX passes (Pandoc and lxml), to regenerate the complete native-MathML reader `index.html`. The reader uses shared collection math typography/reflow assets.
- `card.json` and two `integration/` sidecars provide article metadata, literal reviewed formula spans, and result-overview excerpts pinned to the exact reader. In the collection the PDF belongs at `preprints/sharp-random-hull-width-diameter.pdf`, the reader and PNG at `reading/sharp-random-hull-width-diameter/`, and the sources at `papers/sharp-random-hull-width-diameter/`.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked folder to verify file integrity.
