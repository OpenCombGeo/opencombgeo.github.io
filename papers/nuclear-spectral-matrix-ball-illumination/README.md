# Illumination of nuclear and spectral matrix balls

## Public checkout and reproduction

- [Compiled PDF](../../preprints/nuclear-spectral-matrix-ball-illumination.pdf) and [native MathML reader](../../reading/nuclear-spectral-matrix-ball-illumination/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, OpenCombGeo, 28 December 2026.

This is a complete candidate publication package for an individual real matrix-ball theorem, not an ambient Borsuk-number assertion. For rectangular nuclear norm balls, the main reduction replaces arbitrary illuminating directions by rank-one directions associated with a leading singular pair. For square real spectral balls it replaces them by orthogonal polar factors. The exact reciprocal invariant probabilities give the fractional illumination numbers (finite weighted infima); ordinary bounds and the fixed-width nuclear exponent are proved. The nuclear diameter clique cardinality and strict cover reduction to projective rank-one lifts are separate from illumination. No exact nontrivial ordinary count, general Hadwiger or Borsuk theorem, rectangular spectral theorem, or complex/symmetric matrix variant is claimed. The 2×2 small cases are not claimed as separate novelty.

The classical orthogonal-matrix gap probability and sharper asymptotics are explicitly attributed to Claeys, Glesner, Minakov and Yang (IMRN 2022). The prior norming-matrix, extreme-point covering, fractional covering, invariant-measure and finite-net, forbidden-intersection and Selberg tools are likewise credited. The two independent reviews checked the complete exact proof and a separate bounded worldwide primary/AI priority supplement. No absolute novelty claim is made. The final package itself requires a separate independent scientific-transfer and artifact review before release.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`: full self-contained mathematical argument, with author, date, linked references and exact AI Usage statement.
- `paper.pdf`: compiled paper.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: reproducible geometric illustration of the two exact directional criteria. It is an illustration, not a numerical or formal proof certificate.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader rendered from the TeX source. `citation.bib`: standalone citation.
- `card.json`, `integration/card_math_spans.json`, `integration/note_public_excerpts.json`, `build_integration.py`: card, literal formula spans for the canonical renderer, exact reader-derived overview excerpts and integration script. The `integration` files are merge inputs, not replacements of the existing site-wide JSON registries.
- `release-manifest.json`, `SHA256SUMS.txt`: exact payload checksums and installation map.

In a clean extracted directory with Python 3, NumPy, Matplotlib, lxml, Pandoc, and a standard LaTeX installation containing the packages loaded by `opencombgeo-journal.sty`:

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
export MPLCONFIGDIR="$PWD/.mpl-cache"
python make_figure.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
python build_reader.py
python build_integration.py /path/to/actual-current-opencombgeo-site/tools
sha256sum -c SHA256SUMS.txt
```

The epoch is 28 December 2026, 00:00 UTC. Depending on the local TeX distribution, PDF byte hashes may differ even when the rendered pages and extracted text are identical; mathematical verification does not depend on a particular toolchain. The reader builder uses equation and statement labels from `paper.aux`, and generates native MathML via Pandoc. The integration builder uses the existing site's `math_markup.py` and `collect_note_public_excerpts.py`, not a substitute renderer. Rebuild the figure in the same software version for byte-identical hashes. All mathematical results are analytic and need no computation or external data to check. The package is scoped to the complete local proof; the primary literature and priority search inform attribution, not an unverified computation.

Install the source and card in `papers/nuclear-spectral-matrix-ball-illumination/`, the PDF in `preprints/nuclear-spectral-matrix-ball-illumination.pdf`, and the reader and PNG in `reading/nuclear-spectral-matrix-ball-illumination/`. Merge the single-slug exact excerpt entry and the supplied literal-span list into their existing canonical sidecar structures; do not overwrite unrelated records. A one-card canonical fixture was built locally for verification only, not a replacement site. No public writing or upload was performed in package creation.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
