# Edge density and boundary ties in maximum-norm sphere-of-influence graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/maximum-norm-sphere-of-influence-edge-density.pdf) and [native MathML reader](../../reading/maximum-norm-sphere-of-influence-edge-density/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a finite list of n labels in the d-dimensional maximum norm, let r_i be the distance to the kth nearest other label, counted with multiplicity, and assume every r_i is positive. Write c, o for closed and open cube-intersection edge counts, and u for closed edges with different endpoint radii. The paper proves 2c−u ≤ (k·5^d−1)n and u ≤ (k·4^d−2^d)n. Combining the old Naszódi–Pach–Swanepoel auxiliary coloring with Soss's open corner count also gives o ≤ (k·4^d−2^d)n/2. The new boundary-sensitive refinement of radial projection distinguishes unequal-radius edges. In a specific dense open set of distinct positions, every closed-only edge occurs precisely via a common kth witness, the same dominant coordinate in both witness distances, and the witness coordinate lying strictly between those of the endpoints on that axis. Closed-only edges there have count at most k·2^(d−2)n.

The unrestricted closed density has order k·5^d, while the open, generic closed, and unequal-radius density constants have order k·4^d. A direct proof gives the leading coefficient 1/2 on the k·5^d scale for positive-radius labelled lists, and for distinct points when k=1. Michael–Quint's 2003 Problem 25 asks for exact density constants; Swanepoel's later survey already states a bound implying the leading closed coefficient for distinct points. This manuscript supplies only a direct restricted proof at that scale and the unequal-radius and generic boundary refinements, not a first known leading coefficient, a correction of the survey, or an exact finite-dimensional solution. The old open bounds at k=1 and lower lattice are Soss's. No leading coefficient for general k distinct-point configurations, optimal base-4 coefficient, arbitrary-radius arrangement, or other norm claim is made.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `figure-1.png`, `make_figure.py`: schematic of the projected coordinate bins and the common witness boundary case; the proof uses no computational certificate.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and generator.
- `card.json`, `citation.bib`: card metadata and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py` (Matplotlib). Compile `paper.tex` twice with `pdflatex -interaction=nonstopmode -halt-on-error`. Use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` for deterministic PDF metadata. Run `python3 build_reader.py` (Pandoc and lxml), then `python3 build_integration.py PATH_TO_SITE_TOOLS` using the canonical OpenCombGeo site tools. Verify the payload using `SHA256SUMS.txt`. This package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
