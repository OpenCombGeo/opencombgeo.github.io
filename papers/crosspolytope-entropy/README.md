# The covering entropy of the cross-polytope

Alexander Tolmachev, 25 December 2026. Category: Euclidean partitions (homothetic covering geometry). This paper gives the exact fixed-radius exponential covering rate of the cross-polytope, with a uniform quantitative error bound on compact intervals of radii, and deduces the asymptotically exact covering functional with 2^n translates. The proof uses the classical Laplace convolution identity but concerns worst-case covers, not average-distortion quantization. All proofs are analytic.

## Files
- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- figure.py: reproducible illustrative figure.
- card.json, build_reader.py, reader.css, citation.bib, figure-1.png: metadata and native MathML reader inputs.
- technical-check.json: technical checks.
- SHA256SUMS: integrity checks for source files in this directory.

## Verify the delivered files

From the source directory, run `sha256sum -c SHA256SUMS`.

The finished PDF and HTML are stored separately from this source directory. At the catalogue repository root, the expected final digests are:

    9a15a655be705f149fb72e056f4c84edac6d0c9208e0f918511ef98427a24c22  preprints/crosspolytope-entropy.pdf
    d198b09f0dab0743d2f1426ecaa770b101a578a5bf8027d598e784e247a55d1e  reading/crosspolytope-entropy/index.html
    11cec8232b9ed0b7f742dfdbde377bbd26e8885cf15ca55b0cd95acf88f61884  reading/crosspolytope-entropy/figure-1.png

If the private archive has another directory layout, compare the same digests with the corresponding finished files. There is one canonical website PDF.

## Reproduce

Requires Python 3, Matplotlib, NumPy, lxml, TeX Live (pdfLaTeX and standard packages), and Pandoc with its MathML writer. Run these commands in a writable copy of the source directory:

    export SOURCE_DATE_EPOCH=1798156800
    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

These commands generate paper.pdf and index.html locally. They do not overwrite the catalogue's separately stored finished files. Byte-identical rebuilt PDFs may also require the same installed TeX/fonts and Matplotlib versions.
