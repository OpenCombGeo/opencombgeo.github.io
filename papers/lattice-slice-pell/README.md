# A dimension threshold for counting maximal lattice sections

Alexander Tolmachev, 25 December 2026. Category: Euclidean partitions (lattice section geometry). All proofs are analytic. The note establishes eventual quasipolynomial counting of maximizing plane sections, of degree at most the ambient dimension minus two. It refutes Conjecture 4.8 of Averkov et al. (2026) in its stated exact-degree form for planes and refutes even unrestricted eventual quasipolynomiality for every pair of ambient and section dimensions with d > ℓ ≥ 3. It credits the existing line theorem and the integer quadratic optimization branching strategy. It does not modify Euclidean or discrete lattice Borsuk partition-number results.

## Files
- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete LaTeX source.
- figure.py: reproducible illustrative figure.
- check_witness.py: optional exact-integer check of the illustrative tie and initial Pell equation iterates; no computation is required for the general proof.
- card.json, build_reader.py, reader.css, citation.bib, figure-1.png: metadata and native MathML reader inputs.
- technical-check.json: technical checks.
- SHA256SUMS: integrity checks for source files in this directory.

## Verify the delivered files

From the source directory, run sha256sum -c SHA256SUMS.

The finished PDF and HTML are stored separately from this source directory. At the catalogue repository root, the expected final digests are:

    60ffe80ac7ceefdc63501573050ad86f70694a71fbaaa6f2eda8d52509d53a88  preprints/lattice-slice-pell.pdf
    67ae2d190dbb9169d7146f884b89e12c312f7be3f829d20dbcf295e8d5ceced6  reading/lattice-slice-pell/index.html
    935d4a9423739ec25320cb1711230580c5fbdbd0ddae238f4675620d92345d51  reading/lattice-slice-pell/figure-1.png


If the private archive has another directory layout, compare the same digests with the corresponding finished files. There is one canonical website PDF.

## Reproduce

Requires Python 3, Matplotlib, NumPy, lxml, TeX Live (pdfLaTeX and standard packages), and Pandoc with its MathML writer. Run these commands in a writable copy of the source directory:

    export SOURCE_DATE_EPOCH=1798156800
    python3 check_witness.py
    python3 figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py

These commands generate paper.pdf and index.html locally. They do not overwrite the catalogue's separately stored finished files. Byte-identical rebuilt PDFs may also require the same installed TeX/fonts and Matplotlib versions.
