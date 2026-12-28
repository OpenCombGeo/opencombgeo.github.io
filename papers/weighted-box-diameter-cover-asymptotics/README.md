# Sharp diameter-cover asymptotics for weighted Cartesian boxes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/weighted-box-diameter-cover-asymptotics.pdf) and [native MathML reader](../../reading/weighted-box-diameter-cover-asymptotics/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry  
Alexander Tolmachev, 28 December 2026  
Primary subject: Diameter partitions. Significance: 3/5.

## Result and scope

For a high-dimensional Cartesian box with continuous nonnegative coordinate costs bounded by their endpoint chords, let W be the total endpoint cost, V the sum of squares of endpoint costs, A their maximum, and r a deficit from the full diameter. In the regime r/√V → ∞ and Ar/V → 0, the logarithm of the fractional cover number is asymptotic to r²/(2V). The ordinary count has the same logarithmic asymptotic if r²/(V log d) → ∞ also. For unit weights and r/√d → t ≥ 0, r > 0, the fractional count tends to 1/(1−Φ(t)). Both limiting statements are valid for strict cost diameter bounds.

The discrete anticode theorem of Kleitman, bounded differences, exponential tilting, Berry–Esseen, and the random sign-hull containment theorem of Gatzouras and Giannopoulos are classical. Section 7 explains explicitly how the old random-hull result gives the ordinary upper estimate even in the weighted case after the continuum geometric reduction. The manuscript makes no assertion of an ordinary critical-scale profile, a weighted critical fractional equality, a fixed-relative-deficit result, or an ambient universal partition theorem.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete mathematical note and PDF.
- `figures/box-sign-caps.pdf`, `figure-1.png`, `code/make_figure.py`: the illustration and its reproducible source. The figure illustrates the geometry and Gaussian limiting function; it is not a computational certificate.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: a native MathML article reader and bibliography.
- `card.json`, `build_integration.py`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`: the catalog card and site integration excerpts. All excerpts come from the manuscript reader.
- `checks/paper.aux`: stable LaTeX labels for reader regeneration.
- `SHA256SUMS.txt`, `release-manifest.json`: file integrity records.

The proofs are self-contained except for explicitly cited classical inequalities and theorems; no external computation is needed to verify them. To rebuild with Python, NumPy, Matplotlib, TeX Live, Pandoc and lxml installed, run from the archive directory:

```sh
python3 code/make_figure.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/opencombgeo/tools
```

The publication PDF uses `SOURCE_DATE_EPOCH=1798416000` (28 December 2026 UTC) and `FORCE_SOURCE_DATE=1`; setting those variables with the same tool versions ensures stable PDF metadata. The native reader expects the project's shared math typography resources at their usual paths. The integration script expects the public project's current `math_markup.py` and `collect_note_public_excerpts.py`. Test the distributed files before regeneration with `sha256sum -c SHA256SUMS.txt`.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
