# Near-optimal geodesic partitions of binary cubes

Alexander Tolmachev, 25 December 2026. Category: Euclidean partitions. The argument is fully analytic. The illustration script checks the small illustrative partition, not a premise of the general theorem.

## Files

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- figure.py: reproducible illustrative partition and figure.
- card.json, build_reader.py, reader.css, citation.bib, figure-1.png: catalogue metadata and inputs for the native MathML reader.
- technical-check.json: technical verification results.
- SHA256SUMS: integrity checks for the source files stored in this directory.

The finished PDF and HTML are stored separately from the sources. In the catalogue tree, the canonical PDF is at preprints/geodesic-cube-partitions.pdf and the reader is at reading/geodesic-cube-partitions/index.html. The reader's illustration is alongside the HTML.

## Verify the delivered files

From the source directory, run:

    sha256sum -c SHA256SUMS

From the catalogue repository root, the expected SHA-256 values for the finished files are:

    35594a708fdc35fd0145bd77f21449d55e9288371b8f8570da5b15de25b8b999  preprints/geodesic-cube-partitions.pdf
    6c14bfa69a01dd729efa167b0ffb6aacb906803e24dcc879cb8e07e27abfd301  reading/geodesic-cube-partitions/index.html
    800bbaef558b3c1a0714ceb52809845dcb17ba224d5a2a200350962c610f5589  reading/geodesic-cube-partitions/figure-1.png

The PDF at the reader's PDF path, if present, must have the same digest as the canonical PDF. For any archive using a different directory layout, compare these same digests with the corresponding finished files wherever they are stored.

## Reproduce

Requires Python 3, matplotlib, lxml, TeX Live (pdfLaTeX, Latin Modern and standard packages), and Pandoc with its MathML writer. Run the following in a writable copy of this source directory:

    export SOURCE_DATE_EPOCH=1798156800
    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

These commands generate paper.pdf and index.html locally; they do not overwrite the catalogue's separately stored finished files. Byte-identical rebuilt PDFs may also require the same installed TeX/fonts and Matplotlib versions.

## Scope

The manuscript proves a constructive, all-dimensional asymptotic bound for disjoint isometric path partitions and a multiplicative lift. It does not claim exact partition numbers in every dimension, a new counterexample to Kiss's equality conjecture, or the first asymptotics for ordinary path covers.
