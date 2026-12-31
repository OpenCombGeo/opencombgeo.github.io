# Diameter partitions of power balls: full and partial covering rates

Alexander Tolmachev, 31 December 2026 (v2).
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

This revision gives the exact asymptotic diameter-partition rate for all finite powers with logarithmic error, a finite approximation with explicit error control, and a classification of equality with ball-cover rates. It also determines the exact exponent of the covered volume fraction at a prescribed cardinality rate, the typical threshold for fixed or subexponentially varying fractions, and the strict comparisons between typical, full and translate rates. The v1 quantitative lower bound against the volume exponent is retained.

## Checking the argument

- Sections 2–4 derive the reflected conditional entropy deficit and Wasserstein estimate and apply the prior scalar classification.
- Sections 5–6 give the countermonotone crossing lemma, the product inequality and scalar test duality.
- Section 7 proves the full-cover rate using thin-shell and sampling arguments adapted from Eriksson, including the fractional-cover lower bound.
- Section 8 gives an effective finite approximation.
- Sections 9–10 establish the full-rate equality classification with translates by strict scalar improvement and the interval test for the ℓ₁ metric.
- Section 11 proves the partial-volume success exponent and threshold by coding, finite-alphabet tests, and sparse records.
- Section 12 establishes the strict comparisons of typical rates by first variation, rearrangement, and a periodic-support exclusion.
- The illustration is schematic; all conclusions are analytic. The paper does not determine the exact exponent of the missed fraction above the typical threshold.

## Reproduction

With Python, Matplotlib, Tectonic and an available populated bundle/cache, Pandoc and lxml, regenerate in a disposable copy of this version-specific source folder with the original project folder beside it:

    python3 -B make_figure.py
    sh compile.sh
    cp ../power-ball-diameter-volume-deficit/card.json .
    python3 -B build_reader.py

Set TECTONIC_BUNDLE and XDG_CACHE_HOME to the matching populated local bundle and cache as needed. Keep paper.aux from compilation for the reader cross-references.

The first edition remains available as [PDF](../../preprints/power-ball-diameter-volume-deficit.pdf), [HTML](../../reading/power-ball-diameter-volume-deficit/index.html), and [Notes](../../notes/power-ball-diameter-volume-deficit-v1-history/index.html).

## Online edition

[PDF (v2)](../../preprints/power-ball-diameter-volume-deficit-v2.pdf) · [HTML (v2)](../../reading/power-ball-diameter-volume-deficit-v2/index.html) · [Notes (v2)](../../notes/power-ball-diameter-volume-deficit/index.html)
