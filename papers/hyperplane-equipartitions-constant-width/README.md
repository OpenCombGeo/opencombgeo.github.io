# Hyperplane equipartitions of bodies of constant width

Alexander Tolmachev, 31 December 2026  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Both volume and boundary area are unnormalized. We treat all-volume and all-area systems separately, not mixtures. The main result concerns constant width two and positive curvature, including analytic counterexamples arbitrarily close to the ball. Soberón's four-dimensional tensor obstruction is used exactly as in his arXiv v2 Theorem 2, with its analytic proof (Theorem 3). Chen's first-variation volume transfer and Musin's orthogonal dimension count are prior work; our contribution is to realize the obstruction at constant width, where the direct first variation cannot test the even moments.

## Checking the argument

- Section 2 translates equipartition and partial equipartitions into exact sign-moment equations. The necessary dimension bound is not asserted to suffice.
- Section 3 fixes the small amplitude parameter, then the frequency, then the support perturbation parameter. Check weak convergence against the compact family of sign tests and the two radial weights. The analytic bodies have exactly constant width for the entire small-parameter ray. The figure is illustrative; no numerical approximations enter the proof.
- Section 4 controls the reference measure and the perturbed shell separately, retaining the quadratic error for higher moments and orthogonal pairs. For pairs not constrained to be orthogonal, the reference terms must be subtracted instead.
- Section 5 uses the common frame of the first body, and a separate contradiction for each type of measure. Polynomial test functions yield the stated rank, and the strict dimension inequality permits Sard's theorem. No independence of arbitrary mass equations at every hyperplane arrangement is assumed.

## Reproduction

The proofs are analytic. No solver, external data or numerical certificate is required. With Python, NumPy, Matplotlib, Pandoc, lxml, the supplied journal style and the matching populated Tectonic bundle and cache:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The plot is schematic. The native MathML reader uses the labels from paper.aux. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/hyperplane-equipartitions-constant-width.pdf) · [HTML](../../reading/hyperplane-equipartitions-constant-width/index.html) · [Notes](../../notes/hyperplane-equipartitions-constant-width/index.html)
