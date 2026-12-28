# Exact saturation thresholds for Steiner degrees in the Manhattan–Euclidean norm

## Public checkout and reproduction

- [Compiled PDF](../../preprints/manhattan-euclidean-steiner-degree-saturation.pdf) and [native MathML reader](../../reading/manhattan-euclidean-steiner-degree-saturation/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

## Result and scope

For the norm on real d-dimensional space defined by the Manhattan norm plus a positive multiple λ of the Euclidean norm (d at least two), the maximum possible degree in a geometric Steiner minimal tree is at most 2d. Equality requires exactly the signed coordinate axes.

The theorem determines when the **upper bound 2d is attained**, not all smaller degrees. For prescribed terminals the exact threshold is λ = 2 + √2 in every dimension d at least two. The same threshold holds for unprescribed Steiner points except in dimension three, where it is the unique root λ* in (3, 2 + √2) of

    4 (λ - 1)^2 [λ^2 - 2 (λ - 1)^2] = 1.

The root is between 3.3987 and 3.3988. In the interval λ* < λ ≤ 2 + √2 the maximum terminal degree is six, but no nonterminal degree six is possible. The theorem does not determine the maximum nonterminal degree there beyond it being strictly smaller than six.

The exact planar threshold, the axis stars for small λ, and the topology-by-topology dual characterization are prior work. The closest earlier norm-specific bounds are Swanepoel (2007), Theorem 7. The grouped first variation is related to Swanepoel (2005), Theorem 2 and the signed-support treatment in Swanepoel (2007), Section 7; Lawlor–Morgan and Swanepoel's dual characterization are credited. Recent general Conger and Morgan conjecture refutations by Ziegler involve different norms; no new general refutation or general exponential growth improvement is claimed.

The construction in the proof is symbolic and covers every binary topology. It does not depend on enumerating topologies, numerical optimization, or a common dual-vector assignment for all topologies. The exact rational bracket calculation is reproduced by the optional small arithmetic script.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the manuscript source, standard format and compiled PDF.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: reproducible topological schematic, not a numerical geometric witness.
- `verify_thresholds.py`: exact rational signs and constants used for the displayed bracket; the proof itself is analytic.
- `index.html`, `build_reader.py`, `reader.css`: native MathML reading edition and source conversion.
- `card.json`, `citation.bib`, `build_integration.py`, `integration/`: result card, citation and verified native-math/excerpt integration with the canonical public renderer.
- `build_fixture.py`, `local_qa.py`: canonical public-fixture generation and source-exact structural checks.
- `checks/paper.aux`, `checks/notes.html`, `checks/results.html`, `checks/author-qa.txt`: reference numbering and one-card canonical fixture QA.
- `SHA256SUMS.txt`, `release-manifest.json`: hashes of the frozen files and release metadata.

For the figure and the manuscript, use Python 3, Matplotlib, and a standard LaTeX distribution with Latin Modern, amsmath, amssymb, amsthm, microtype, hyperref, xcolor, geometry and graphicx:

    SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
    python3 verify_thresholds.py
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -halt-on-error -interaction=nonstopmode paper.tex

The native reading edition generator uses Python with lxml and Pandoc (MathML output). Run `python3 build_reader.py` after the two passes. The integration generator accepts the canonical public site's tools directory as its only argument: `python3 build_integration.py /path/to/public/site/tools`. To replay the canonical one-card Notes and result-list fixture, use the public site's exact renderer, assets and tool metadata at the pinned 608-entry baseline. Run `python3 build_fixture.py /path/to/public/site` and `python3 local_qa.py /path/to/public/site` after rebuilding the integration sidecars. A standalone manuscript build does not depend on that site. `sha256sum -c SHA256SUMS.txt` verifies the frozen payloads.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
