# Flag-rank weight enumeration and sharp algebraic code dimensions

## Public checkout and reproduction

- [Compiled PDF](../../preprints/flag-rank-weight-profile-enumeration.pdf) and [native MathML reader](../../reading/flag-rank-weight-profile-enumeration/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Verification archive](../../verification/flag-rank-weight-profile-enumeration.zip). Download and extract it into a clean directory, then follow its included README.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo research note, dated 29 December 2026.

## Files and reproducibility

- paper.tex, opencombgeo-journal.sty and paper.pdf: the complete analytic argument, local LaTeX style and PDF. Run pdfLaTeX three times for settled cross-references.
- figure-1.pdf, figure-1.png and make_figure.py: illustrative combined and ordinary rank profiles. Reproduce using Python 3 and Matplotlib.
- verify.py, verification-output.txt, VERIFICATION-README.md and verification.zip: pure Python finite sanity checks and exact expected output; the ZIP is a standalone verification annex. See the annex README for commands and coverage. The proof does not depend on these computations.
- index.html, reader.css, build_reader.py and citation.bib: native MathML reader, local stylesheet, conversion helper and citation. Run python3 build_reader.py after compilation (requires Pandoc and lxml).
- card.json, integration/note_public_excerpts.json, integration/card_math_spans.json and build_integration.py: manuscript-derived catalogue and Notes metadata. Run the integration helper with the pinned OpenCombGeo tools directory as argument.
- SHA256SUMS.txt: payload integrity checks.

For deterministic figure and PDF rendering use SOURCE_DATE_EPOCH=1798502400 and FORCE_SOURCE_DATE=1.

## Scope

The refined half-step enumeration follows directly from the general weighted RREF/Motzkin theorem of Farley and Srinivasan (2025); the all-radius formula is its explicit flag-rank specialization and aggregation. The sharp degree and the dimension of the associated low-weight affine locus are proved in every radius; exact maximum linear-code dimension is asserted only over algebraically closed fields. The large-field nonlinear perfect-code obstruction has a sufficient uniform threshold q >= 2n^2, not an optimal one. The old puncturing, path, ordinary-rank and geometric avoidance methods are credited. No irreducibility, finite-field code-dimension attainment, or small-field classification is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
