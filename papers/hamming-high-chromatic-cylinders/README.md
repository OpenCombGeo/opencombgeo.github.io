# High-chromatic diameter graphs of Hamming anticodes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/hamming-high-chromatic-cylinders.pdf) and [native MathML reader](../../reading/hamming-high-chromatic-cylinders/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For integer alphabet size q ≥ 2, length n ≥ D ≥ 1 and exact Hamming diameter D, either the diameter graph has ordinary chromatic number at most C_D = D² 3ᴰ, or the family is contained in the product of a full subcube of w free coordinates and a radius-s ball in complementary coordinates, w+2s=D. If either ordinary or fractional chromatic number exceeds the cutoff, every inclusion-maximal family equals such a cylinder. These cylinders are the classical size-extremal anticode shapes; the criterion here is chromatic and does not assume large cardinality.

For odd D both extremal chromatic numbers equal q when q ≥ C_D. For even D=2k the ordinary and fractional maxima equal max(q,n−2k+2) and max(q,n/k), respectively, whenever the indicated expression is at least C_D. The proof provides matching clique and Kneser-shell examples. The sufficient cutoff is independent of alphabet size, allowing simultaneous variation of q and n. The classical binary and fixed-alphabet eventual results and elementary small-diameter cases are explicitly credited or treated as consistency checks. No optimal cutoff, exact value in the uncovered bounded regime, new cylinder construction, general metric-product projection result, or classification of all inclusion-maximal anticodes is asserted.

The proof uses coarse ternary labels on the coordinates of a diameter pair. In balanced pattern classes, adjacency is disjointness of feature sets, consisting of tagged outside support indices and free-coordinate symbol pairs. A bounded clique gives a bounded palette by the classical clique-union argument. A sufficiently large clique forces a cylinder by simultaneous avoidance of outside supports and free-coordinate symbol matches. The prior sunflower and diameter-pair fiber methods of Bukh–Saatashvili, support/clique method of McCammond–Ziegler, Hamming-ball localization of Alon–Jin–Sudakov, anticode shape and cardinality stability literature, enumeration of Horlemann–Ravi, and the previous public OpenCombGeo projection theorem are identified in the paper.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `figure-1.png`, `make_figure.py`: illustrative balanced pattern with three full words. This is a schematic, not a computational certificate or an extra theorem. The proof is analytic.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and generator.
- `card.json`, `citation.bib`: card metadata and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `python3 make_figure.py` (Matplotlib). Compile `paper.tex` twice using `pdflatex -interaction=nonstopmode -halt-on-error`. To reproduce deterministic PDF metadata use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1`. Run `python3 build_reader.py` (Pandoc and lxml), then `python3 build_integration.py PATH_TO_SITE_TOOLS` using the canonical OpenCombGeo site tools. Verify the distributed payload using `SHA256SUMS.txt`. The package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
