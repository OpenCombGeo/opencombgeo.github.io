# Chromatic numbers and eventual Hilton–Milner families of balanced q-Kneser graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/balanced-q-kneser-eventual-chromatic.pdf) and [native MathML reader](../../reading/balanced-q-kneser-eventual-chromatic/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed prime power q >= 2 and all sufficiently large k (depending on q), this work proves the exact ordinary chromatic number q^k + q^(k-1) for the q-Kneser graph of k-subspaces in dimension 2k. This is the strict diameter partition count of the full Grassmannian in subspace distance. The chromatic formula for q >= 5 is prior; the new eventual chromatic regimes are q = 2, 3, and the finite regime q = 4 is established here at every positive rank (the cases k <= 3 are old or immediate). For q = 4 and k >= 4, every optimal coloring is contained classwise in distinct pencils; their full-pencil arrangement uses the old BBS classification. The weak nonpencil bound is (5/4)[k]G(2k-2,k-2), not an exact finite maximum. In the same range the exact maximum cardinality of an intersecting family contained in neither a point nor a hyperplane pencil is M - q^(k(k-1)) + q^k, where M is the Gaussian coefficient G(2k-1,k-1). Equality holds exactly for the classical Hilton–Milner families and their annihilator duals. Iarovikova's September 2026 seminar announced a balanced Hilton–Milner result for sufficiently large q without specifying the full theorem or exact threshold; we claim no priority within that unspecified large-field range.

Every intersecting family of at least a fixed positive fraction of M lies within one pencil apart from q^O(k) exceptions, with constants depending on the field and the fraction. For q >= 3, every intersecting family has an absolute exception bound of C q^(-c k) q^(k(k-1)). The proof combines the previously developed peeling procedure with complementary-rank and rank-metric mixing for q >= 3, and binary global hypercontractivity for q = 2. A common covariance and separated rank-ball argument strengthens a pencil of fixed positive density. The old pencil cover and neighborhood counting step then give the exact chromatic conclusion. The q = 2, 3 chromatic results and the exact Hilton–Milner result are eventual only. No finite rank cutoff for these, binary unconditional absolute quantitative rate, optimal exception exponent, general fractional chromatic result, or uniqueness of color-class allocations is claimed. The spectral, hypercontractive, and peeling machinery is explicitly credited. The figure illustrates the stages of the analytic proof, not a computational certificate.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, a native-MathML reader and source-exact integration sidecars. Generate the figure and compile three times in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the last LaTeX run for equation and statement labels. The integration step invokes the current public renderer and Notes extractor only to generate local sidecars. It does not publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
