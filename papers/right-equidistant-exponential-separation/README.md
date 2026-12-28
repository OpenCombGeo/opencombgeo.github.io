# Right-equidistant sequences can be exponentially larger than equilateral sets

## Public checkout and reproduction

- [Compiled PDF](../../preprints/right-equidistant-exponential-separation.pdf) and [native MathML reader](../../reading/right-equidistant-exponential-separation/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


**Alexander Tolmachev, 28 December 2026.** OpenCombGeo.

## Mathematical scope
Golovanov, Kupavskii and Sagdeev, *Odd-distance and right-equidistant sets in the maximum and Manhattan metrics* (Eur. J. Combin. 107 (2023), 103603), Question 1, ask whether every right-equidistant sequence has length at most twice the equilateral number minus one. For each dimension d=2m+ε≥2 (ε=0 or 1) and each λ in (1/2,1), this note constructs a norm equal to the maximum-norm sum of m clipped-square planes and ε normed lines. Its exact equilateral and global Borsuk numbers are both 3^m·2^ε. It contains a right-equidistant sequence of length 2^(d+1)−1, so the ratio (L+1)/(2e(X)) is (4/3)^m, and the norms can be chosen arbitrarily close to the maximum norm. The explicit two-dimensional example has seven ordered points. The note does not determine the maximum length in the new norms or settle the growth problem in the Manhattan norm.

The scaled-support/doubling lower construction in the maximum norm is **old**, from GKS §3.2. The new observation is its preservation under blockwise clipping while the ordinary equilateral/Borsuk numbers drop exponentially. The factor and product bounds are classical, with precise attribution to Boltyanskii–Soltan (original Russian p623), Grünbaum, and Swanepoel (Proposition 1 and Corollary 2). The proof is elementary and does not rely on computer searches.

## Contents and reproducibility
- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: article and standard layout.
- `figures/clipped-square-sequence.pdf`, `figure-1.png`, `code/make_figure.py`: exact schematic illustration, with source. Run `SOURCE_DATE_EPOCH=1798416000 python3 code/make_figure.py` from the package root (Python 3, Matplotlib, NumPy). The figure uses the explicit coordinates from the proof; it is not computational evidence.
- `index.html`, `reader.css`, `build_reader.py`, `checks/paper.aux`, `citation.bib`: native MathML accessible reader and citation. Run LaTeX to obtain page/statement numbering, then `python3 build_reader.py` (Pandoc and lxml); if the build auxiliary file is absent, the saved one is used. LaTeX compilation requires a normal TeX Live installation with the packages listed in the standard style. For byte reproducibility use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` three times with the same TeX installation.
- `card.json` and `integration/`: exact metadata and two native public-site integration sidecars. Rebuild using `python3 build_integration.py PATH/TO/PUBLIC/SITE/tools` (the site’s current `math_markup.py` and `collect_note_public_excerpts.py`), then merge the single-slug entries into the canonical public registries rather than overwriting them.
- `release-manifest.json` and `SHA256SUMS.txt`: identities of the delivered files. Run `sha256sum -c SHA256SUMS.txt`.

Independent AI-based reviewers checked the complete exact proof and its mathematical scope and undertook bounded current worldwide primary-literature searches. The final package was locally built and inspected, and the same exact archive is intended for independent final science-transfer and artifact verification. No absolute novelty guarantee is claimed.

## AI Usage
An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
