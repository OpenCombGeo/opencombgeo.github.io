# Chromatic numbers of hyperbolic interval distance graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/hyperbolic-interval-chromatic-transition.pdf) and [native MathML reader](../../reading/hyperbolic-interval-chromatic-transition/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, OpenCombGeo, 28 December 2026.

This note proves uniform ordinary lower and Borel upper bounds for the graph on the real hyperbolic plane with forbidden closed interval `[d,d+f]`, for `d>=4` and `f>0`. The first-order logarithmic clique/chromatic comparability transition follows, with the second-order window explicitly unresolved. The sharp clique benchmark is an old consequence of the cited hyperbolic diameter covering theorem. The note does not claim a new single-distance result, exact chromatic asymptotics throughout, or equality of ordinary and Borel chromatic numbers.

The archive contains the manuscript (`paper.tex` and `paper.pdf`), standard journal style, deterministic illustrative figure and its generation script, native MathML reader (`index.html`), citation, result card, and exact integration sidecars. No mathematical claim depends on numerical computations or an external solver. The figure illustrates the centered grid boundary test for `b=2`, `eta=1.1`, `x0=32`, at row indices 5, 6, 7; it is not numerical evidence for the bounds.

## Reproduction

A standard TeX Live installation with `article`, `amsmath`, `amssymb`, `amsthm`, `geometry`, `lmodern`, `microtype`, `graphicx`, `xcolor`, and `hyperref` can compile the manuscript. To reproduce the schematic first, from the extracted archive directory run:

```sh
python3 make_figure.py
SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex
SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The figure script needs matplotlib. The reader script needs Pandoc with LaTeX input and MathML output and Python's `lxml`; it takes the equation and theorem numbers from the twice-compiled auxiliary file. The reader uses source-native MathML, rather than a rendered bitmap or manual substitution, and shares the public math-typography assets. The frozen reader can be viewed without a TeX installation. `citation.bib` is generated with the reader.

The two JSON integration sidecars contain reviewed literal card-math spans and source-native Notes excerpts. To regenerate them using the actual public renderer, run `python3 build_integration.py PATH_TO_PUBLIC/site/tools` after building the reader; use the OpenCombGeo public source tools corresponding to the 608-result collection on the manuscript date. The tool files themselves are not modified by this archive. The publication workflow integrates the card, reader, PDF and sidecars into the collection without altering older scientific manuscripts. The figure source and PDF/PNG are included so the graphic can be independently reproduced. Verify the archive payload with `sha256sum -c SHA256SUMS.txt`; `release-manifest.json` records its scientific and integration payload hashes. No upload or deployment is performed by these commands.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
