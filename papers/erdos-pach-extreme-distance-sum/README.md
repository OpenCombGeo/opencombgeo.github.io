# Sharp asymptotics of extreme distance multiplicity sums in strictly convex normed planes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/erdos-pach-extreme-distance-sum.pdf) and [native MathML reader](../../reading/erdos-pach-extreme-distance-sum/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026  
OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry

This note determines the sharp leading square-root deficit in the Erdős–Pach maximum sum of minimum-distance and diameter-pair multiplicities. In every strictly convex normed plane the maximum is (3n-\sqrt{12n}+O(n^{3/8})), with an absolute error constant independent of the norm. The main theorem bounds the number of minimum-distance pairs plus the number of extreme hull vertices by this expression. The exact finite maximum and analogous statements for nonstrict norms are not claimed. Classical separate contact and diameter bounds and the affine lattice lower construction are attributed to Harborth and Brass; the face-defect and two-contact lattice methods are also explicitly credited.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the complete LaTeX source.
- `paper.pdf`: the compiled article.
- `make_figure.py`: generates both figure files; the figure is a plane-incidence schematic, not a purported unit-distance configuration.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: source-derived article reader with native MathML and standalone citation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`: the result card and source-derived Notes integration files.
- `release-manifest.json` and `SHA256SUMS.txt`: the exact manuscript and integration file inventory and checksums.

To reproduce the figure, use Python 3 with NumPy and Matplotlib:

```sh
SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
```

With a standard LaTeX installation supporting the packages in the local journal style, compile twice:

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
```

Then run `python3 build_reader.py` (requires Pandoc and Python lxml). The integration generator uses the established public OpenCombGeo source-derived MathML and Notes tools:

```sh
python3 build_integration.py /path/to/OpenCombGeo/site/tools
sha256sum -c SHA256SUMS.txt
```

The manuscript is an analytic proof. No computational certificate is needed for either theorem. Differences in LaTeX, fonts, or renderer versions may change regenerated file bytes; the checksums identify the distributed version.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
