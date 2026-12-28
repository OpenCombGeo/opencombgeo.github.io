# Orthogonality edges among real and complex subspaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/continuous-grassmann-orthogonality-edge-profile.pdf) and [native MathML reader](../../reading/continuous-grassmann-orthogonality-edge-profile/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For fixed dimensions over the real or complex field, the paper counts unordered mutually orthogonal pairs among N distinct k-dimensional subspaces. Writing d=m(k+1)+r, 0≤r≤k, the exact eventual count for k≥2 is the balanced Turán count t_m(N) when r≤k−2, and t_m(N)+floor(ceil(N/m)/2) when r=k−1. In the latter case the extremizing class spans are orthogonal with all cross edges, and exactly one class has internal matching edges. At r=k the excess has order N^(4/3), with no exact coefficient or finite structure claim. The even-dimensional line case is included as a boundary comparison. These are counts at the full ambient chordal diameter when d≥2k, not arbitrary smaller-diameter sets, ambient coloring or finite-field analogues.

The orthogonality graph and chordal metric are classical. The Erdős–Stone–Simonovits framework, the color-critical case of Simonovits (which directly gives the first regime), Swanepoel's Euclidean Lenz stability and the classical sphere order of Erdős–Hickerson–Pach are explicitly prior. Kalia–Sharir–Solomon–Yang prove the consecutive-flat incidence reduction and lower lift used here, including the underlying critical m=1 case through orthogonal complementation. The new residual is the multipartite matching correction and its rank structure, and the critical excess estimate when several factors interact.

## Reproduction

The complete analytical proof is in paper.tex, with the canonical journal style opencombgeo-journal.sty. Its compiled PDF is paper.pdf. No numerical optimization, exhaustive search or external solver certificate is required. The schematic figure displays three illustrative factors to explain the dimension-remainder cases and does not constitute a numerical construction or proof.

From the extracted archive, with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes figure-1.pdf and figure-1.png. The reader generator transfers the actual equations and references into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. None of these commands publishes or deploys anything. The card.json, citation.bib, reader.css and index.html files supply catalogue metadata, a citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
