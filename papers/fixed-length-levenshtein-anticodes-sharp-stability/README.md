# Sharp asymptotic size and stability of fixed-length Levenshtein anticodes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/fixed-length-levenshtein-anticodes-sharp-stability.pdf) and [native MathML reader](../../reading/fixed-length-levenshtein-anticodes-sharp-stability/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For fixed alphabet size q ≥ 2 and fixed diameter k ≥ 1, the largest anticode of length-n words for the fixed-length Levenshtein metric has size (C_{q,k}+o(1)) n^k, where C_{q,k}=max_{a+b=k}(q−1)^b/(a!b!). Cullina's 2014 thesis (repository deposit 2015), Section 4.1, Lemma 16, already gives the matching general q-ary lower bound with this coefficient. We prove the upper bound and uniform single-center stability: all but o(n^k) members of every such anticode lie in a single ordinary insertion-deletion ball of radius k with possibly unequal center length. Asymptotically largest families differ from an asymptotically largest such ball in o(n^k) words. No exact finite cardinality or finite extremizer classification is claimed. This concerns repeated-symbol words over a fixed alphabet, not the Ulam metric on permutations. The synchronization, periodic decomposition, separated alternating-segment lower construction and earlier radius-one ball estimates are credited to their prior sources.

## Reproduction

The proof is analytic. There is no computational certificate or numerical inference. The figure illustrates the two one-edit repairs of a doubled letter in an alternating word and a schematic intersection of finite parity intervals; the plotted boxes are explanatory, not data used for the proof.

The source is `paper.tex` with `opencombgeo-journal.sty`. This archive includes the compiled PDF, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper; it only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. Publication is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
