# Fractional illumination of complex unconditional bodies: sharp bounds and equality cases

Alexander Tolmachev · OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry

## History

[First edition, 28 December 2026](https://opencombgeo.github.io/reading/complex-unconditional-fractional-illumination-four/) ([PDF](https://opencombgeo.github.io/preprints/complex-unconditional-fractional-illumination-four.pdf), [verification](https://opencombgeo.github.io/verification/complex-unconditional-fractional-illumination-four.zip)). It proves the sharp fractional upper bound through dimension four without equality classification.

Second edition, 31 December 2026: extends the bound through dimension six, classifies equality, proves the full sufficient direction of Schejter's conjecture in every dimension and proves necessity under the two hypotheses specified in the paper, including ordered blocks whose support-normal tests need hold only at real extreme points and arbitrary convex constraints on coordinate pairs. Replaces the old all-active-phase test and dimension-four certificate by a free-phase test and a certificate on intervals of hereditary families. The general upper bound and necessity beyond the stated scope remain open. No ordinary illumination assertion is made.

## Reproducibility

Use Python 3.10 or later (standard library only). With verify.py and corners-six.json in the same folder, run:

    python3 -B verify.py

Expected output:

    PASS 32768 156 196 4

The four numbers count labeled graphs, representatives used for graph coverage, checked intervals of hereditary families, and exceptional matching cases. The program checks strict integer score inequalities in the 192 nonexceptional intervals and coverage of all families. The four matching cases are treated analytically. The analytical lemmas, including duality and equality rigidity, are proved in the paper, not checked by the script. Neither the old dimension-four verifier nor any solver or download is required.

## PDF and native MathML reader

Use a complete LaTeX installation with Latin Modern, or run `sh compile.sh` twice, setting TECTONIC_BUNDLE to an absolute path to a populated local Tectonic bundle and XDG_CACHE_HOME to a writable populated cache. Keep paper.aux. The included figure-1.png is the input image; optional regeneration uses `python3 make_figure.py` with Matplotlib and NumPy installed and a writable MPLCONFIGDIR. For the native MathML reader, run `python3 -B build_reader.py` with Pandoc and lxml installed, the project card.json beside the source, and the included citation.bib and reader.css. All scripts are to be run from the source directory.

For HTML regeneration in a disposable copy of the version-specific source folder (with the original project folder beside it), copy the active card before running the reader generator:

    cp ../complex-unconditional-fractional-illumination-four/card.json .
    python3 -B build_reader.py

## Online edition

[PDF (v2)](../../preprints/complex-unconditional-fractional-illumination-four-v2.pdf) · [HTML (v2)](../../reading/complex-unconditional-fractional-illumination-four-v2/index.html) · [Notes (v2)](../../notes/complex-unconditional-fractional-illumination-four/index.html) · [Verification package](../../verification/complex-unconditional-fractional-illumination-four-v2.zip)
