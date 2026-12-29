# Bounded-degree approximate Gram completion and local Euclidean dimension reduction

## Public checkout and reproduction

- [Compiled PDF](../../preprints/graphically-local-approximate-gram-dimension.pdf) and [native MathML reader](../../reading/graphically-local-approximate-gram-dimension/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note answers Question 3.8 of Jain and Tu on graphically local Euclidean dimension reduction for arbitrary graphs of bounded degree on bounded-aspect Euclidean metrics. It proves a uniform approximate Gram realization bound for feasible prescribed correlations, with exact diagonal, and applies it to global and edge-only aspect constraints. The second-variation method is explicitly an adaptation of Liu, Ma and Zhang's 24 December 2026 closed-neighborhood projection, derivative annihilation and trace covariance, and the earlier projected witness method of Mei, Misiakiewicz, Montanari and Oliveira. The new argument uses a nonlinear even-power soft loss for arbitrary target correlations and compactness to obtain one uniformly approximating Gram realization. The combined sharp joint dimension–precision order uses the earlier degree-nineteen lower bound and Barvinok's rank bound; no new lower construction, exact Gram dimension, or sharp degree-three exponent is claimed. A deterministic construction given an explicit feasible witness is proved for fixed degree and tolerance, in the real arithmetic/comparison/positive-square-root model, without a bit complexity or generic matrix completion algorithm claim.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the complete LaTeX source. Run `pdflatex paper.tex` until cross-references stabilize (four passes suffice with TeX Live, Latin Modern and standard AMS, microtype, graphics and hyperref). Set `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `make_figure.py` reproduces the error-guarantee illustration in PDF and PNG formats using Python 3, Matplotlib and NumPy. Its plot evaluates the explicit upper-bound formula (not an optimal-error claim or proof certificate). Set `SOURCE_DATE_EPOCH=1798502400` before generating it.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates the reviewed literal card math spans and exact reader-derived Notes excerpts using public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The proof is analytical and does not rely on any software search, numerical certification, or optimization solver. The finite arithmetic construction is specified with explicit direction family, step and iteration bound in Section 4. The proof does not claim that a feasible witness can itself be recovered in polynomial time from arbitrary partial input without one.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
