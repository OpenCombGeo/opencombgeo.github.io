# Exterior-centered larger homothetic coverings of unbounded convex sets

## Public checkout and reproduction

- [Compiled PDF](../../preprints/soltan-exterior-center-larger-homothets.pdf) and [native MathML reader](../../reading/soltan-exterior-center-larger-homothets/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For every prescribed ratio greater than one, a full-dimensional closed convex set in dimension d that is neither a translated convex cone nor a compact simplex can be covered by the interiors of at most d larger homothetic copies with centers strictly outside the set. This establishes the unbounded exterior-center covering conjecture of V. P. Soltan (1988) in general dimension. The proof uses a dichotomy for independent regular supporting hyperplanes and a finite compact core modulo the recession cone. The unbounded bound is sharp. The compact case, lower-dimensional closed-copy results, the all-compact-face case, and the general interior-cover theorem allowing boundary centers belong to the earlier theory. The centers may depend on the prescribed ratio; smaller homothets and a comparison of the two exterior-center invariants are not asserted.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` until cross-references stabilize (four passes suffice with TeX Live, Latin Modern and standard AMS, microtype, graphics and hyperref packages). For deterministic dates, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`.
- `make_figure.py` generates the two illustrative planar schematics in PDF and PNG formats using Python 3, Matplotlib and NumPy. Their geometry illustrates the proof dichotomy; no measured diagram feature is used in the proof. Set `SOURCE_DATE_EPOCH=1798416000` before reproducing them.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using the public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, visual preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The theorem and all auxiliary results are proved analytically in the manuscript. No experiment or computational certificate is required.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
