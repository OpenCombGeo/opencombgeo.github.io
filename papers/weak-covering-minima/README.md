# Weak covering minima under rotations

Alexander Tolmachev, 25 December 2026. Category: Euclidean partitions (lattice covering geometry). This paper gives an exact relation between the weak covering minima introduced by Bezdek and Lángi and ordinary covering minima, a generic dimension shift with failure of threshold attainment, a continuity characterization and a density-infimum reduction. It cites the established quotient theorem, subtorus compactness machinery and the prior ordinary non-separable density bounds; the density reduction itself is unconditional. All proofs are analytic.

## Files
- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- figure.py: reproducible illustrative figure.
- card.json, build_reader.py, reader.css, citation.bib, figure-1.png: metadata and native MathML reader inputs.
- technical-check.json: technical checks.
- SHA256SUMS: integrity checks for source files in this directory.

## Verify the delivered files

From the source directory, run sha256sum -c SHA256SUMS.

The finished PDF and HTML are stored separately from this source directory. At the catalogue repository root, the expected final digests are:

    3f15a34750f8ed3a332dc28f7ce75d19276ff75b792b2c1e75c00e263cac82ca  preprints/weak-covering-minima.pdf
    dd897528047a905f00ed40793676da750862062d0d7fd63e29b25d3a8e20e076  reading/weak-covering-minima/index.html
    77b8647fbc079a0cf6d040005d33256536cb662b0294af1c956aba5b1f47494e  reading/weak-covering-minima/figure-1.png

If the private archive has another directory layout, compare the same digests with the corresponding finished files. There is one canonical website PDF.

## Reproduce

Requires Python 3, Matplotlib, NumPy, lxml, TeX Live (pdfLaTeX and standard packages), and Pandoc with its MathML writer. Run these commands in a writable copy of the source directory:

    export SOURCE_DATE_EPOCH=1798156800
    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

These commands generate paper.pdf and index.html locally. They do not overwrite the catalogue's separately stored finished files. Byte-identical rebuilt PDFs may also require the same installed TeX/fonts and Matplotlib versions.
