# Critical windows for random convex coverings

Alexander Tolmachev, 27 December 2026.

This manuscript refines the published leading random-covering theorem. It determines the mean-density critical window up to an additive error of order n for arbitrary convex grains in a packing torus, with no upper restriction on torus volume. The general Poisson lower-tail criterion applies to multiplicities bounded away from the mean proportionally; an explicit formula covers all 0≤k≤n. Fixed-dimensional Gumbel results of Janson and later works are credited. No deterministic lower bound or exact limiting law is claimed.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX inputs. Run `pdflatex -halt-on-error paper.tex` twice.
- `make_figure.py` reproduces the schematic using NumPy and Matplotlib. The proof does not depend on any numerical computation.
- Run `python3 build_reader.py` after the TeX passes (Pandoc and lxml), to regenerate the complete native-MathML reader `index.html`. The reader uses shared collection math typography/reflow assets.
- `card.json` and two `integration/` sidecars provide article metadata, literal reviewed formula spans, and result-overview excerpts pinned to the exact reader. In the collection the PDF belongs at `preprints/critical-windows-random-convex-coverings.pdf`, the reader and PNG at `reading/critical-windows-random-convex-coverings/`, and the sources at `papers/critical-windows-random-convex-coverings/`.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked folder to verify file integrity.
