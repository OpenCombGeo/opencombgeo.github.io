# Exponential diversity and the chromatic number of odd-dimensional binary q-Kneser graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/binary-odd-q-kneser-eventual-chromatic.pdf) and [native MathML reader](../../reading/binary-odd-q-kneser-eventual-chromatic/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript proves the exact ordinary chromatic number 2^(k+2)-1 for the binary q-Kneser graph of k-subspaces in dimension 2k+1 for every k >= 9. This is equivalently the strict diameter partition count of the full Grassmannian in subspace distance. For all k >= 8 it also bounds the diversity (number of members outside a largest point-pencil subfamily) of any intersecting family by 32*2^(k^2-k/4); above an explicit size threshold it gives an exponentially stronger relative diversity bound. The smaller chromatic ranks 4 through 8, the balanced case, the optimal diversity-bound exponent, uniqueness and general fractional coloring are not claimed.

The proof is analytic. It refines the highest layer of the prior peeling method (Ihringer–Kupavskii) via weighted quotient incidence and the classical full-rank matrix graph spectrum (Delsarte; Brouwer–Cioabă–Ihringer–McGinnis). It uses the classical Suda–Tanaka cross-product bound and Metsch point-deficit theorem for the exact coloring step. The old point-pencil upper construction, binary Hilton–Milner theorem, and related ordered point-degree bounds are explicitly credited. The new argument concerns the quotient projections and simultaneous restriction-fiber densities; it does not claim spectral or peeling machinery as new. The figure illustrates the stages of this exact argument and is not a computational certificate.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, a native-MathML reader and source-exact integration sidecars. Generate the figure and compile twice in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the second LaTeX run for equation and statement labels. The integration step invokes the current public renderer and Notes extractor only to generate local sidecars. It does not publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
