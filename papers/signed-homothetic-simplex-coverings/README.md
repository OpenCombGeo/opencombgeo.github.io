# Signed homothetic coverings of simplices

Alexander Tolmachev, 27 December 2026.

The theorem establishes the mixed-sign simplex case of Fejes Tóth's extension of Soltan's inequality, allowing arbitrary negative magnitudes while restricting positive ratios to be less than one. The product consequence is only for absolute ratios below one. It includes the exact tetrahedral infimum for the question in Kim's 2012 problem list. The argument is analytic and uses no computational certificate.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX inputs. Run `pdflatex -halt-on-error paper.tex` twice.
- `make_figure.py` reproduces the illustrative figure using NumPy and Matplotlib.
- Run `python3 build_reader.py` after the TeX passes (Pandoc and lxml) to reproduce `index.html`. The reader uses native MathML and the collection's shared math typography assets.
- `card.json` and the two `integration/` sidecars provide article metadata, literal reviewed formula spans, and result-overview excerpts pinned to the exact reader. In the collection the PDF belongs at `preprints/signed-homothetic-simplex-coverings.pdf`, the reader and PNG at `reading/signed-homothetic-simplex-coverings/`, and the sources at `papers/signed-homothetic-simplex-coverings/`.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked folder to verify file integrity.
