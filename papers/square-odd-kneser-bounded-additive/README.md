# A constant additive bound for coloring squares of odd Kneser graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/square-odd-kneser-bounded-additive.pdf) and [native MathML reader](../../reading/square-odd-kneser-bounded-additive/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

Let G_k denote the square of K(2k+1,k), k≥1. The theorem gives a chromatic upper bound of 2k+2 for every odd k, 2k+4 for even k when 2k+4 is not a power of two, and 2k+6 otherwise. It replaces the previous logarithmic additive loss by a constant and establishes the conjectural upper threshold for all odd k. It does not settle the eventual conjecture for even k, give exact chromatic numbers or a lower bound, or claim a complexity guarantee for computing a coloring.

The older group-sum colorings and product groups (Kim–Park), the folded Johnson graph (van Dam–Koolen–Tanaka), the finite nine-code k=5 coloring and append-point-and-complement transfer (Brouwer–Etzion), the old power-of-two family, and Sokolová’s identical four-color construction for odd folded cubes are fully credited. The new argument pairs residue components, excludes complement paths by signed-flow parity or an intact odd cycle, and isolates one exceptional folded cube. The previously reported general upper bound 2(k+1)+2 floor(log_2 k) is attributed to Kang–Kaul. The published abstract and author overview support that exact bound; this project does not claim reading their inaccessible full version.

## Reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the LaTeX source. `python3 make_figure.py` creates the illustrative PDF and PNG; no numerical evidence from the figure is used by the theorem. `bash compile.sh` reproduces the four-pass build using the declared OpenCombGeo TeX compiler environment. For a standard TeX installation, use `pdflatex paper.tex` until references stabilize. Set `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `python3 -B build_reader.py` regenerates `index.html` (native MathML) and `citation.bib`, using Python 3, Pandoc, lxml, the actual LaTeX auxiliary file and the included reader CSS. `python3 -B build_integration.py PATH_TO_SITE_TOOLS` regenerates the manuscript-derived Notes excerpts and literal card math spans using the standard public OpenCombGeo rendering tools.
- The proof is entirely analytic. The optional `check_coloring.py` constructs the described colorings on the full balanced Johnson layer for k=1 through 9 and checks every one-exchange edge and every complementary pair. It reports color counts of these constructions, not optimized chromatic numbers. The expected output is `checks/coloring-output.txt`. Run `python3 check_coloring.py`; the final instance contains 184,756 subsets and about nine million edges, so the complete check may take time depending on the machine. No solver or external data is required.

The archive includes the compiled PDF, exact figure PDF and PNG, native MathML reader, source and site integration sidecars. `SHA256SUMS.txt` identifies the frozen members. The mathematical proof does not depend on the optional finite check.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
