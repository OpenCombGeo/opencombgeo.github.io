# Random convex coverings: thresholds and multiplicities

Alexander Tolmachev, 27 December 2026.

This manuscript proves the sharp leading lower and upper thresholds and the two extreme-multiplicity limits for random translates in a packing torus. The threshold is defined by a volume ratio involving the normalized polar projection body, for arbitrary varying convex bodies. Its Euclidean-ball consequence is a periodic covering at the known leading density coefficient one-half and improved maximum multiplicity coefficient e/2. Neither a deterministic lower bound nor a sharp second-order random threshold is claimed.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX inputs. Run `pdflatex -halt-on-error paper.tex` twice. Rebuilding can change PDF creation metadata.
- `make_figure.py` recreates the illustrative phase-curve graph in PDF and PNG format with NumPy, SciPy, and Matplotlib. The curves are computed for illustration by solving the two explicit scalar rate-function equations. The proof does not depend on these numerical approximations or any code certificate.
- Run `python3 build_reader.py` after the TeX passes (Pandoc and lxml), to regenerate the complete native-MathML reader `index.html` with reader CSS and both citation records. The collection's shared MathML CSS and reflow script are linked at the standard site paths and loaded by its article reader. The PNG is its only local image.
- `card.json` and the two `integration/` files supply article metadata, literal reviewed formula spans, and the overview excerpts pinned to the exact reader. In the collection the PDF belongs at `preprints/random-convex-covering-thresholds.pdf`, the reader and PNG at `reading/random-convex-covering-thresholds/`, and the sources at `papers/random-convex-covering-thresholds/`.
- Run `sha256sum -c SHA256SUMS.txt` in the unpacked folder to verify the distributed file bytes. There are no private dependencies or computational certificates.
