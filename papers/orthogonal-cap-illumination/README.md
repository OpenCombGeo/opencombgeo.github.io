# Orthogonal illumination of cap bodies

Alexander Tolmachev, 27 December 2026.

This manuscript resolves Conjecture 10 of Bezdek, Ivanov and Strachan (2023): the maximum illumination number of unconditional cap bodies is exactly twice the dimension. The stronger coordinate-deletion theorem supplies a single rotated basis and an explicit uniform positive shrink factor for a larger class. The same balancing principle gives a reflection-frame criterion and a linear upper bound of twice the number of ambient coordinates for permutation-symmetric cap bodies in a sum-zero hyperplane. This latter bound is not claimed to be sharp. Neither the general illumination conjecture nor the best homothety ratios are claimed solved.

## Files and reproduction

- Run `pdflatex -halt-on-error paper.tex` twice, using `opencombgeo-journal.sty` and the supplied `figure-1.pdf` inputs. The supplied `paper.pdf` is the typeset article; rebuilding can change PDF creation metadata.
- To regenerate the original schematic run `python3 make_figure.py` (NumPy, SciPy, Matplotlib). The mathematical arguments are analytic; they do not depend on the picture coordinates or on numerical computations.
- Run `python3 build_reader.py` (Pandoc and Python 3 with lxml) after compilation to regenerate the native-MathML reader `index.html` and `citation.bib`; the source `reader.css` is embedded. The local PNG is its only image. Collection-wide MathML typography and reflow assets are linked at their established site paths; a modern browser also renders native MathML without them.
- `card.json` and the two files in `integration/` supply the article metadata, literal reviewed formula spans, and the overview excerpts linked to the final reader. For integration the article PDF belongs at `preprints/orthogonal-cap-illumination.pdf`, the reader and PNG at `reading/orthogonal-cap-illumination/`, and the sources at `papers/orthogonal-cap-illumination/`.
- The complete proof requires no verifier code, private source, or search certificate. `sha256sum -c SHA256SUMS.txt` checks the distributed file bytes.
