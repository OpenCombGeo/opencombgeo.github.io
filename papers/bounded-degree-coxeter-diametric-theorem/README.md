# A large-rank diametric theorem for Coxeter groups of bounded diagram degree

## Public checkout and reproduction

- [Compiled PDF](../../preprints/bounded-degree-coxeter-diametric-theorem.pdf) and [native MathML reader](../../reading/bounded-degree-coxeter-diametric-theorem/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed integer diameter budget and fixed bound on Coxeter diagram degree, the paper determines the maximum size and all extremizers of bounded-diameter subsets at sufficiently large rank, uniformly over edge labels and finite or infinite groups. Even budgets have complete word balls as extremizers; odd budgets have complete double balls about adjacent centers. The centers are unique. Explicit sufficient rank thresholds and structural containment estimates are proved. The result answers the Kendall tau anticode questions of Buzaglo and Etzion in the eventual fixed-diameter regime, not the entire simultaneous rank-and-diameter range.

The classical Hamming diametric theorem, usual diameter-pair localization, finite biclosed set characterization, and old double-ball recurrence are credited explicitly. The earlier product theorem already covers direct products of finite Coxeter factors of uniformly bounded order. The new structural step is the validity of the sunflower core in the Coxeter inversion-set image, together with a uniform local root count. No new Hamming theorem or minimum-distance code bound is claimed.

## Reproduction

The analytical proof is complete in `paper.tex` with `opencombgeo-journal.sty`; no computational certificate or numerical optimization is involved. The figure is illustrative, not empirical. With Python 3, Matplotlib, lxml, Pandoc, and a standard LaTeX installation, run from the extracted archive:

    SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes both figure-1.pdf and figure-1.png. The reader generator uses the actual source and LaTeX labels to generate native MathML and the citation file. The last command builds local integration sidecars with the public math parser and Notes excerpt sanitizer. None of these commands publishes or deploys anything. File integrity is recorded in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.

