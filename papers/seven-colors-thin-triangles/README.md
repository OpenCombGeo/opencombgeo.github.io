# Coloring the plane to avoid thin triangles

Alexander Tolmachev, 31 December 2026

[PDF](../../preprints/seven-colors-thin-triangles.pdf) · [Reader](https://opencombgeo.github.io/reading/seven-colors-thin-triangles/) · [Overview](https://opencombgeo.github.io/notes/seven-colors-thin-triangles/)

The article concerns colorings avoiding monochromatic copies of a triangle with a short side of length t and a side of length one.

- For measurable three-colorings in the full plane, sufficiently few monochromatic placements anchored in a given disk of radius six force a positive amount of color variation under some displacement of order at most t², and the sum of the perimeters in the concentric disk of radius nine is at least a constant times 1/t². An avoiding coloring has this perimeter bound in every disk of radius nine. For arbitrary colorings the finite test either finds a monochromatic triangle or a common translation of order t² that changes a positive fraction of sampled grid values.
- Measurable colorings depending only on height require exactly seven colors for sufficiently thin, nearly isosceles triangles as specified in Theorem 2. Equal strips with cyclic labels require asymptotically 1/√(2t) colors in the isosceles case.

Neither result resolves [Graham’s question](https://topp.openproblem.net/p58), nor the unrestricted six-color question.

## Checking the mathematics

There is no computer-assisted proof or numerical certificate. Sections 2–6 prove the stripe construction, its sharpness for the indicated family, and the cyclic asymptotic. Figure 1 illustrates the stripe construction, using exact integer labels. Sections 7–8 establish the quadratic-scale obstruction and the finite alternative. The argument separates two intermediate averaging scales by a circle-arc Fourier estimate, applies a local spectral bound, and uses the Moser spindle at two distinct scales. The finite formulation samples and extends an arbitrary coloring on a grid; it does not assert that every coloring has a monochromatic copy.

## Rebuilding from the repository

In a fresh checkout, enter `papers/seven-colors-thin-triangles/`. All commands below run in that directory. The supplied PDF and PNG of the figure permit skipping the first command. To regenerate them use Python 3, Matplotlib and DejaVu Sans. To build the article use Tectonic with a populated default cache. An optional `TECTONIC_BUNDLE` environment variable selects a local bundle by absolute path. Compilation is offline; prepare the TeX resources first. To build the HTML use Pandoc and Python 3 with lxml.

    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

This creates paper.pdf, the label file paper.aux and a local index.html with native MathML. For the site's relative links, serve the HTML and figure-1.png under reading/seven-colors-thin-triangles/ and the PDF as preprints/seven-colors-thin-triangles.pdf. The shared reading assets live in assets/.

To regenerate proposed catalog excerpts and formula spans locally with the matching site tools, run:

    python3 -B build_integration.py ../../tools

This optional step writes sidecars in the current directory only. It does not update the site. These presentation files are not used in the proofs.

## Online edition

[PDF](../../preprints/seven-colors-thin-triangles.pdf) · [HTML](../../reading/seven-colors-thin-triangles/index.html) · [Notes](../../notes/seven-colors-thin-triangles/index.html)
