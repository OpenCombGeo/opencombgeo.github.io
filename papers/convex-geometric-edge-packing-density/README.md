# Sharp cyclic geometric graph packings and their variational density

## Public checkout and reproduction

- [Compiled PDF](../../preprints/convex-geometric-edge-packing-density.pdf) and [native MathML reader](../../reading/convex-geometric-edge-packing-density/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/convex-geometric-edge-packing-density.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note proves the sharp universal asymptotic cyclic convex geometric graph packing fraction 4/k for k ≥ 5, and gives a general finite linear-program approximation and an attained continuous primal characterization with an exact dual. It uses no numerical solver or unverified optimization result.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the standalone LaTeX source.
- `paper.pdf`: the compiled manuscript.
- `index.html`, `reader.css`, `figure-1.png`: native MathML reader.
- `make_figure.py`: reproducible schematic (NumPy and Matplotlib).
- `verify.py`, `verification-output.txt`, `VERIFICATION-README.md`: exact rational verification of all small cyclic-gap mixtures.
- `verification.zip`: the same small standalone certificate.
- `card.json`, `citation.bib`, `build_reader.py`, `build_integration.py`, `integration/`: metadata and reader integration.

With a standard TeX Live installation, run `pdflatex -halt-on-error paper.tex` twice. To recreate the schematic, run `python3 make_figure.py`. The reader is produced with `python3 build_reader.py` (Pandoc and lxml; a fresh paper.aux from compilation is required). To reproduce the certificate, follow VERIFICATION-README.md. The website integration helper takes the public collection's tools directory as its argument and creates excerpt and literal-span sidecars from the reader. These steps do not modify or publish the collection.

The mathematical certificate concerns the finite mixtures for k=5,6,7 only; the general theorem is proved analytically in the manuscript. The fixed-size graph approximation does not claim an explicit finite-host convergence rate or a solution for nonconvex geometric graphs.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
