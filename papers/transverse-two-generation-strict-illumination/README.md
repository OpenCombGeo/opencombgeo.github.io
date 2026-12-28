# Strict illumination of unconditional bodies with transverse two-generation

## Public checkout and reproduction

- [Compiled PDF](../../preprints/transverse-two-generation-strict-illumination.pdf) and [native MathML reader](../../reading/transverse-two-generation-strict-illumination/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The theorem settles the strict equality question for the real transverse two-generation class (TT2) explicitly left open in the AUREOLE manuscript, SERAPH-5 v2.0.0, October 2, 2026, Sections 8 and 12.3. Every nonparallelotope in TT2 of dimension d ≥ 3 admits at most 2^d − 2 directions in opposite pairs; equality at 2^d holds exactly for parallelotopes. The new generality is d ≥ 5 and the full TT2 strict/equality conclusion. AUREOLE's nonstrict bound, critical-contact graph and selector are established prior inputs; its stronger 24-direction result in dimension five for a nonmatching graph, the old unconditional low-dimensional and other symmetric special cases, and SERAPH-5 v1's interval/diamond normal form for unconditional parallelotopes are explicitly credited. No unrestricted unconditional or general Hadwiger conjecture, optimal nonparallelotope ordinary number, or new fractional illumination bound is asserted.

## Reproduction

The mathematical proof is analytic; numerical experiments or certificates are not used. Figure 1 is a schematic of the two graph mechanisms, not a computed extremal example. The archive contains the complete LaTeX source (`paper.tex` with `opencombgeo-journal.sty`), deterministic figure generator, compiled PDF, PDF and PNG figure, source-exact native MathML reader (`index.html`, `reader.css`), article metadata and BibTeX citation, and integration sidecars for the current renderer.

To reproduce using Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The final command uses the collection's current public math parser and Notes excerpt helper; it only writes local sidecar files. All reader formulas come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. Publication is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
