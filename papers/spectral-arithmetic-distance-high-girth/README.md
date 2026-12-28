# A stochastic Hoffman criterion for degree-controlled high-girth arithmetic distance graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/spectral-arithmetic-distance-high-girth.pdf) and [native MathML reader](../../reading/spectral-arithmetic-distance-high-girth/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev · OpenCombGeo · 28 December 2026

This note proves a sufficient condition for extracting a finite subgraph of prescribed full girth, inverse independence ratio greater than a target Q, and maximum degree at most (2+o(1))Q log Q from a graph supporting a symmetric nonnegative zero-diagonal stochastic kernel with sufficiently small negative least eigenvalue. The degree estimate is uniform in the host and the girth. Finite lattice Fourier kernels of Davies and Davies–McCarty–Pilipczuk imply the same degree estimate for graphs represented injectively in the Euclidean plane with edges of lengths in a prescribed positive integer arithmetic progression, the primes, or positive values of a nonconstant integer polynomial of positive leading coefficient. Finite initial segments can be omitted. The representations are not required to be induced, and the graph drawing need not be noncrossing. The degree order is sharp for girth at least four by Shearer's classical triangle-free bound; the leading constant is not claimed to be optimal. No new arithmetic Fourier estimate, general high-girth extraction conjecture, or faithful/unit-distance representation result is claimed.

The older qualitative results are not claimed as new. In particular Tomon's Cartesian-power extraction and the generic rotation construction imply qualitative full-girth arithmetic examples, with qualitative inverse-independence preservation obtainable by the same container argument. Elementary Cartesian edge thinning also gives some degree bound independent of girth for a fixed base. The novelty is the direct stochastic in-host criterion and the universal near-Ramsey-order degree bound.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete manuscript, its typesetting style, and rendered PDF.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: deterministic vector and raster versions of the explanatory schematic. This is a schematic, not a computed arithmetic-distance witness.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: the source-to-native-MathML reading edition, styling and citation record.
- `card.json` and `integration/`: exact metadata and source-anchored Notes and formula spans for the public collection.
- `release-manifest.json` and `SHA256SUMS.txt`: payload integrity records.

The mathematical proof is analytic and has no finite search or numerical certificate. To regenerate the figure, use Python 3 with Matplotlib and NumPy:

```sh
python3 make_figure.py
```

Compile the TeX source twice with pdfLaTeX (standard LaTeX fonts, AMS packages, geometry, graphicx, hyperref and microtype):

```sh
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
```

The native reader builder requires Python 3, lxml, Pandoc, and the resulting `paper.aux`:

```sh
python3 build_reader.py
```

The integration builder consumes the public OpenCombGeo renderer's `tools` directory at the 598-entry snapshot:

```sh
python3 build_integration.py /path/to/opencombgeo.github.io/tools
```

The generated integration sidecars are included already, so this is optional for reading the manuscript offline. Use the SHA manifest to check the distributed bytes rather than the bytes of a non-deterministic TeX installation's rebuild.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
