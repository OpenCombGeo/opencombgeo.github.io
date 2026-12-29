# The hardness of recognizing unit-ball contact graphs in dimensions five, six and seven

## Public checkout and reproduction

- [Compiled PDF](../../preprints/unit-ball-contact-recognition-dimensions-five-seven.pdf) and [native MathML reader](../../reading/unit-ball-contact-recognition-dimensions-five-seven/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The paper proves NP-hardness of exact contact recognition for equal-radius balls in each fixed dimension 5, 6 and 7, filling three missing dimensions of the 1997/2001 Hliněný–Kratochvíl conjecture. The new geometric result is global labeled contact rigidity of each closed D-type root star under strict noncontact constraints. The classical rigidity-propagation and logic-engine comb reduction are credited and used with explicit lattice configurations. Together with the previously known cases the result gives NP-hardness throughout dimensions 2 through 8. This does not establish hardness in all dimensions or hardness for the existential theory of the reals in the three new dimensions, and says nothing about overlap-permitting unit-ball intersection recognition, arbitrary radii, weak nonedge representations or unrestricted global bar rigidity.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: complete proof, local style and compiled article. The four residual trace comparisons are exact fractions. No computer search, numerical geometric solver or external data is needed for the proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: reproducible schematic coordinate projection, not a substitute for the full-dimensional geometric argument.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: native MathML reader generated from the same LaTeX source.
- `card.json`, `build_integration.py`, `integration/`: result card, exact manuscript-derived Notes excerpts and literal card math spans for the public project's canonical renderer.
- `compile.sh`, `SHA256SUMS.txt`, `release-manifest.json`: fixed build script, exact payload checksums and manifest.

Use TeX Live with the usual article, amsmath, amssymb, amsthm, Latin Modern, geometry, microtype, graphics and hyperref packages, Python 3 with matplotlib/lxml, and Pandoc. Recreate the figure using `MPLCONFIGDIR=./mpl SOURCE_DATE_EPOCH=1798502400 python3 make_figure.py`. Compile the paper with pdflatex four times (the checked compiler used `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1`); the included script accepts the checked TeX format directory as `OCG_TEX_COMPILER`. Then run `python3 build_reader.py`. Regenerate the Notes and card sidecars with `python3 -B build_integration.py /path/to/canonical/site/tools`. The checked integration used the pinned 648-card public-core renderer in an isolated add-only 649-card fixture. This is not a public-site update. Verify archive payloads with `sha256sum -c SHA256SUMS.txt`.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
