# Forbidden rank intervals in rectangular matrix spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/forbidden-rank-interval-rectangular-matrices.pdf) and [native MathML reader](../../reading/forbidden-rank-interval-rectangular-matrices/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, OpenCombGeo, 28 December 2026.

Let q be a prime power, 3 ≤ d ≤ m < n, and join distinct m-by-n matrices when the rank of their difference is one of 2,...,d−1. The manuscript proves the exact independence number q^((m−d+1)n+d−1), the exact chromatic number q^((d−1)(n−1)), an intrinsic characterization of all (including nonlinear) maximum independent families, and quantitative stability. In particular every maximum family splits into full rank-one cliques of the smaller ruling type; an explicit pairwise rank test determines compatibility. A quantitative deficit inequality gives an edit bound to a union of such cliques and a smaller bound to an extremizer when the additive deficit is sufficiently small.

For square matrices, the note proves upper and lower bounds, the exact affine maximum, and the exact binary d=m endpoint. For q>2 the example at d=m shows that the affine maximum can be exceeded by nonlinear families; no exact general nonlinear square value is asserted. The usual minimum-distance MRD codes, rank-one ruling classification and projection argument are classical; they are credited with precise references. The theorem is not a new general MRD construction or a resolution of a named conjecture.

## Reproduction

The proofs are entirely analytic; no numerical search or solver certificate is required. Figure 1 illustrates the quotient mechanisms schematically and is not numerical evidence for any claim. The archive includes English TeX and compiled PDF, the standard style, deterministic illustrative figure PDF and PNG with its generation script, native MathML reader, result card, citation, integration sidecars, and reproduction scripts.

From the extracted archive directory, use Python 3 and matplotlib for the schematic and TeX Live with article, amsmath, amssymb, amsthm, geometry, lmodern, microtype, graphicx, xcolor and hyperref for the manuscript. To reproduce the PDF and reader:

```sh
SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex
SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

The reader script uses Pandoc with LaTeX input and MathML output and Python's lxml. Twice-compiling TeX supplies the equation and statement labels via the auxiliary file. The reader is produced from the exact mathematical source, not a bitmap of its formulas. The frozen reader can be viewed without a TeX installation. The citation is generated with the reader.

The two JSON integration sidecars contain reviewed literal card-math spans and source-native Notes excerpts. To regenerate them using the public renderer, run `python3 build_integration.py PATH_TO_PUBLIC/site/tools` after building the reader; use the OpenCombGeo public source tools corresponding to the 618-result collection on the manuscript date. The tool files themselves are not modified by this archive. Verify payload integrity with `sha256sum -c SHA256SUMS.txt`; the release manifest records scientific and integration payload hashes. No upload or deployment is performed by these commands.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
