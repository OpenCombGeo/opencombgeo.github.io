# Realizing the symmetries of diameter quadrangulations

Alexander Tolmachev, 31 December 2026

[PDF](../../preprints/symmetries-diameter-quadrangulations.pdf) · [Reader](https://opencombgeo.github.io/reading/symmetries-diameter-quadrangulations/) · [Overview](https://opencombgeo.github.io/notes/symmetries-diameter-quadrangulations/)

Theorem 3 proves [Damásdi’s Conjectures 11.1 and 11.2](https://arxiv.org/abs/2610.06340) in one argument. The group consists of map automorphisms, not arbitrary permutations preserving adjacency. The conclusion is existence of a single realization carrying that group, not uniqueness of the realizing set.

## Checking the proof

No computed certificate or numerical approximation is used.

1. For a map without separating quadrangles, check the balance bounds in Section 2 and the linearization at the antipodally paired circle pattern in Section 3.
2. Sections 4 and 5 give different compactness arguments. The limiting defects detect collapses for positive limiting products and the flat limit. At zero product the degree and area of the spherical triangle map recover the full radial map.
3. Section 6 restricts the residual map to the fixed locus of the full action and uses degree modulo two.
4. Sections 7 and 8 reduce arbitrary fillings of square disks. Check the endpoint clusters and edge identifications for each boundary subgroup before inverting any splits.
5. Section 9 uses the pinned bar equations. In the case of two surviving one-sided contacts, the sign in the mixed distance identity must be checked separately. Section 10 gives a boundary-dependent construction for the cube and completes the induction.

Figure 1 is a combinatorial illustration, not a Euclidean distance diagram or a proof certificate.

## Rebuilding from the repository

In a fresh checkout, enter papers/symmetries-diameter-quadrangulations/. All commands below run in that directory. The supplied PDF and PNG of the figure permit skipping the first command. To regenerate both use Python 3, Matplotlib and DejaVu Serif. For offline compilation, Tectonic needs a populated default cache or a local bundle selected with the absolute path in TECTONIC_BUNDLE and a writable cache. To build the HTML use Pandoc and Python 3 with lxml.

    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

This creates paper.pdf, the label file paper.aux and a local index.html with native MathML. For the site's relative links, serve the HTML and figure-1.png under reading/symmetries-diameter-quadrangulations/ and the PDF as preprints/symmetries-diameter-quadrangulations.pdf. The shared reading assets live in assets/.

To regenerate proposed catalog excerpts and formula spans locally with the matching site tools, run:

    python3 -B build_integration.py ../../tools

This optional step writes sidecars in the current directory only. It does not update the site. These presentation files do not enter the proof.

## Online edition

[PDF](../../preprints/symmetries-diameter-quadrangulations.pdf) · [HTML](../../reading/symmetries-diameter-quadrangulations/index.html) · [Notes](../../notes/symmetries-diameter-quadrangulations/index.html)
