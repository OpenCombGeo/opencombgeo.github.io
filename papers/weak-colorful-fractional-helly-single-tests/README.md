# Single finite tests for weak colorful and fractional Helly numbers

[PDF](../../preprints/weak-colorful-fractional-helly-single-tests.pdf) · [Read online](../../reading/weak-colorful-fractional-helly-single-tests/index.html) · [Overview and history](../../notes/weak-colorful-fractional-helly-single-tests/index.html)

The source contains a self-contained English manuscript, a static figure for its reader/card, and an exact finite diagnostic. The arguments in the paper are analytical; no theorem relies on finite enumeration or floating-point optimization.

## Build and verification

- paper.tex — complete manuscript; uses the standard OpenCombGeo journal style.
- opencombgeo-journal.sty — the associated style.
- verify.py — standard-library Python 3 diagnostic.
- figure.svg — vector preview source; the released reader preview is a rasterization of this source.
- README.md — this file.

Compile paper.tex with Tectonic using the included style and an available TeX bundle (or a suitable LaTeX distribution). From the source directory run python3 -B verify.py. Expected output:

capacity=9997 stages=27204 grid_transversals=1780 binary_pairs=45760 star_pairs=11821
PASS: finite diagnostic checks; no general theorem inferred by enumeration

The checks verify the stage inequalities for a finite set of integer parameters, small p-ary grid transversal identities, binary words, and intersection and inclusion identities in finite restrictions of the star example. They are illustrative checks rather than a replacement for the proofs.

## Scope of the results

A fixed pair test forces finiteness via an exact sharp Radon transfer and an explicit O(k p^k log p) strong colorful estimate. A fixed total test determines the precise fractional Helly order. The results require closure under finite intersections for the forward implications from weak tests; no infinite-intersection completion is assumed. The paper does not establish a bound purely in terms of Radon number better than earlier work, nor does it determine the optimal logarithmic factor in the strong colorful estimate. The two boundary examples distinguish the hypotheses.

The manuscript credits the earlier Holmsen finiteness equivalence and binary grid construction, the finite restriction framework of Patáková, the Keller–Parvatikar–Tran rainbow witness method, and the classical colorful-to-fractional hypergraph/density arguments.

## Reproduce the article

Use Python 3, lxml, Inkscape, Pandoc, Latin Modern and a writable Tectonic cache containing the LaTeX dependencies. The preview does not enter the proof or PDF. 

```sh
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
python3 -B verify.py > verification.log
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
