# The Sharp Two-Query Simplicial Depth in Convex Position

Alexander Tolmachev, 29 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The note determines the exact leading coefficient of the largest number of open triangles, spanned by convex-position data in general position, containing either of two query points. Every feasible grid is realized on a circle with rational coordinates, and a minimum cut computes the finite extremal value. The exact example and enumeration give F(10)=64, disproving the historical conjecture (60). The sharp asymptotic and universal upper bound are analytical. The finite ten-point value has an exhaustive exact certificate. There is no claim of a finite closed formula, of an unrestricted-data optimum, or of a result for more than two queries.

## Public checkout and reproduction

- [Compiled PDF](../../preprints/two-query-simplicial-depth-convex-position.pdf) and [native MathML reader](../../reading/two-query-simplicial-depth-convex-position/index.html).
- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the standalone LaTeX source. `make_figure.py` generates the figure in PDF and PNG.
- `verify.py` and `verification-output.txt`: pure Python exact checks of the optimizer arithmetic and ten-point enumeration, also bundled in the [verification archive](../../verification/two-query-simplicial-depth-convex-position.zip). See `VERIFICATION-README.md` for precise scope and instructions.
- `build_reader.py`, `reader.css`, `index.html`, `card.json`, and `citation.bib`: native reader and metadata.
- In the complete author archive, `build_integration.py` and `integration/` are local reader/Notes and card-rendering sidecars. `checks/paper.aux`, `SHA256SUMS.txt`, and `release-manifest.json` record the exact artifact assembly. These need not all appear in the public manuscript directory.

With Python 3, Matplotlib, NumPy, TeX Live, Pandoc, and lxml installed, run the following in a clean source directory:

```sh
export SOURCE_DATE_EPOCH=1798502400
export FORCE_SOURCE_DATE=1
python3 verify.py > fresh-verification.txt
cmp fresh-verification.txt verification-output.txt
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The exact mathematical verifier requires only the Python standard library. The reader needs the `paper.aux` produced by LaTeX. If generating catalogue integration sidecars, run `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the corresponding collection tools. No external service or catalogue needs to be changed for reproduction. Matplotlib and TeX versions can affect byte-level layout, but not the mathematical checks.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
