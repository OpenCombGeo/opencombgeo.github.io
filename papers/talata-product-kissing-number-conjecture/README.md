# Translative kissing numbers of products are not determined by the factor numbers

## Public checkout and reproduction

- [Compiled PDF](../../preprints/talata-product-kissing-number-conjecture.pdf) and [native MathML reader](../../reading/talata-product-kissing-number-conjecture/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/talata-product-kissing-number-conjecture.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 28 December 2026.

The paper resolves the original existential 2005 Conjecture 1.1 of Talata. Its finite strict-diameter fractional cover gives an upper bound on the packing numbers of powers of one specified truncated cylinder, with mass 2493/133. This is less than the rate supplied by Talata's old lower bound for sufficiently less truncated cylinders of the same individual kissing number. Comparison at power twenty and then at the first differing power proves the original conjecture. The paper does not settle the stronger every-pair-of-dimensions formulation in the later survey, the strict Hadwiger-number conjecture or the different simplex conjecture.

## Files
- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: complete LaTeX source and compiled manuscript.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustration and reproducible plotting script.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: standalone native-MathML reader, its build program, style and citation.
- `card.json` and `integration/`: exact metadata and source-derived public Notes excerpts/card math spans.
- `verification.zip`: exact rational certificate and reproduction instructions.
- `release-manifest.json` and `SHA256SUMS.txt`: integrity and integration inventory.

## Reproduction
Use Python 3 with NumPy and Matplotlib to run `python make_figure.py` and recreate the figure. It is an illustration, not a certificate. Compile the manuscript twice using `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` with a normal LaTeX installation containing the packages loaded by the style. For deterministic metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1`. Rebuild the reader after compilation by running `python build_reader.py` (Pandoc, Python and lxml). Rebuild Notes and card spans with `python build_integration.py /path/to/OpenCombGeo/tools`, supplying the current public renderer's tool directory.

For the exact finite inequalities extract `verification.zip` and run `python verify.py`. Only Python's standard library is needed; no optimizer or numerical tolerance is used. See the nested README for the scope of the exact checks and expected output. The supplied checksums cover the frozen payload, not subsequent locally generated auxiliary files.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
