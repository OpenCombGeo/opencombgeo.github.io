# Illumination of signed matroid and real polymatroid independence bodies

Alexander Tolmachev · 1 January 2027 · v2 (first published 30 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/) · [Article](https://opencombgeo.github.io/reading/signed-matroid-polymatroid-illumination-v2/) · [PDF](https://opencombgeo.github.io/preprints/signed-matroid-polymatroid-illumination-v2.pdf) · [Verification](https://opencombgeo.github.io/verification/signed-matroid-polymatroid-illumination-v2.zip) · [History](https://opencombgeo.github.io/notes/signed-matroid-polymatroid-illumination/#history)

The first edition treated all loopless matroids and normalized real polymatroids satisfying half-density. This edition removes the density assumption. It also gives a quantitative bound for simple functions.

## Building the paper

The PDF figure is included. To regenerate both the PDF and PNG figure, run `python3 make_figure.py` with Matplotlib installed. Use Tectonic with a populated local cache and set `TECTONIC_BUNDLE` to the absolute path of the local bundle. Run these commands from the source directory:

    sh compile.sh
    python3 build_reader.py

The second command requires Python with lxml, Pandoc, and the auxiliary file from the first command. The reader uses native MathML. Its navigation links assume the OpenCombGeo site layout.

## Checking the finite estimates

Extract the verification archive separately and follow its README. This computation checks the finite comparisons only. The arguments reducing the geometric assertions to these estimates are in the paper.

## First edition

[Article](https://opencombgeo.github.io/reading/signed-matroid-polymatroid-illumination/) · [PDF](https://opencombgeo.github.io/preprints/signed-matroid-polymatroid-illumination.pdf) · [Verification](https://opencombgeo.github.io/verification/signed-matroid-polymatroid-illumination.zip)
