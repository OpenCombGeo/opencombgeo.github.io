# Extremizing laws for Grünbaum’s symmetric ball-covering exponent

## Public checkout and reproduction

- [Compiled PDF](../../preprints/symmetric-grunbaum-extremizing-laws.pdf) and [native MathML reader](../../reading/symmetric-grunbaum-extremizing-laws/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry. Alexander Tolmachev, 28 December 2026.

This note proves compactness and quantitative Gaussian second-moment tails of normalized extremizing sequences for the symmetric ball-covering exponent of Arman, Bondarenko, Prymak and Radchenko (arXiv:2607.22032v1, Open problem 1). The maximum exists in the enlarged finite-second-moment class; all exact maximizers have unbounded support. The tail bound gives a uniform finite-source grid approximation; a joint Gaussian packing variational characterization eliminates source probabilities and the rate-distortion scale. The exact exponent and uniqueness remain open. The finite-support perturbation, Fix's fixed-source Gaussian dual, opposite quantile rearrangement and ordinary rate-distortion facts are prior and credited. The unbounded-support result extends ABPR's finite-support argument. All statements are analytical, not numerical certificates.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: complete English manuscript and standard project template. Compile with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` three times (LaTeX with AMS, Latin Modern and standard graphicx/hyperref/microtype support). For deterministic timestamp use `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`.
- `code/make_figure.py`: deterministic schematic generator (Python 3, NumPy, Matplotlib), not a computed extremizer. Run `python3 code/make_figure.py` to regenerate the PDF illustration in `figures/` and `figure-1.png`.
- `card.json`, `index.html`, `reader.css`, `citation.bib`: metadata, native MathML reader and citation. After compiling TeX, run `python3 build_reader.py` (Pandoc and lxml) in this directory; the script uses the TeX `.aux` for exact labels.
- `integration/card_math_spans.json` and `integration/note_public_excerpts.json`: literal card formula spans and exact reader-derived Notes excerpts. To regenerate against the current public shell, run `python3 build_integration.py PATH/TO/PUBLIC/SITE/tools` with the public project tools and lxml. Install only the entries for this slug into the existing generated sidecars, preserving other entries.
- `release-manifest.json`, `SHA256SUMS.txt`: exact payload inventory and integrity checks. Run `sha256sum -c SHA256SUMS.txt` after extraction. The manifest excludes itself from the payload checksum table and records review scope.

The reader is intended for `/reading/symmetric-grunbaum-extremizing-laws/`; place source and its figure/code under `/papers/symmetric-grunbaum-extremizing-laws/` and the PDF at `/preprints/symmetric-grunbaum-extremizing-laws.pdf`. No independent publication claim is implied by these paths.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
