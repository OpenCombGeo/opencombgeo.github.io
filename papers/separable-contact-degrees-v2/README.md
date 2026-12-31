# Minimum and maximum degrees in totally separable packings

Alexander Tolmachev · OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry

## Edition history

The [first edition](https://opencombgeo.github.io/preprints/separable-contact-degrees.pdf), 21 December 2026, proves the sharp minimum-degree result, its contact-count consequence and a uniform Chebyshev bound on the maximum degree. This second edition (31 December 2026) retains these proofs. It adds a relative rank inequality for nonpositive off-diagonal entries and two exact contact constructions. The old upper bound of 40 from the Chebyshev estimate in dimension seven is replaced by 27.

## What is settled

The packing condition concerns every pair of translates. Each pair must admit a separating plane that misses the interior of every member of the packing. For a fixed smooth **or** strictly convex body, the largest minimum degree of a nonempty finite packing is exactly the dimension d. The maximum degree is a different parameter: one copy can have many more neighbors.

* Through dimension five, 2d is the largest possible star and every such star is of Auerbach type.
* In dimension six the maximum over the class is between 12 and 15. The twelve-contact example has no opposite pair. It need not be a maximum star for its body.
* In dimension seven the maximum over the class is between 17 and 27. Adding paired directions gives at least 2d+3 in all dimensions from seven onward. This improves the published lower bound of 18 in dimension eight to 19, but is not a record from dimension nine onward: already the 29-contact construction of Naszódi and Swanepoel in dimension nine extends to 2d+11.

These statements use Bezdek and Naszódi's reduction (Lemma 2.1 and Note 2.2). The interpolation result is Lemma 9 in the [published article](https://jocg.org/index.php/jocg/article/view/3655) by Naszódi and Swanepoel. Their Question 23 remains open: it is not known here whether thirteen contacts are possible in dimension six. The order-sixteen Clebsch example illustrates equality for a closed matrix interval and does **not** give a star.

## Exact reproducibility

Run from the source directory with Python 3.9 or later, standard library only:

    python3 -B verify.py

There are no downloads or random inputs. All data are printed in paper.tex. The script reads the three labeled verbatim blocks there, so no transcription is needed. It constructs the circulants, checks the zero Schur complement by rational multiplication, and forms the seventeen-by-seventeen product from its two integer factors. It computes ranks by exact Gaussian elimination and checks every off-diagonal entry against its own row's diagonal before division. A failed check raises an exception. Expected output:

    12 contacts; rank 6 diagonal range 1198/47 26 off-diagonal maximum 0 minimum row margin 23/47
    17 contacts; rank 7 diagonal range 2499972607 2500044109 off-diagonal maximum -71862 minimum row margin 64369
    Exact checks passed.

The minimum row margin is the least sum of a diagonal element and an off-diagonal element in its row. The script also verifies nonsymmetry after normalizing the second matrix, the Clebsch rank and the numerical exponential-rate comparisons. It does not certify the analytic arguments or conduct an exhaustive search in dimension six.

## Typesetting and reader

The PDF uses paper.tex, opencombgeo-journal.sty and figure-1.png (the first edition's geometric illustration). Use a complete LaTeX installation with Latin Modern, or run sh compile.sh with TECTONIC_BUNDLE pointing to a populated local Tectonic bundle and XDG_CACHE_HOME to a writable populated cache. Keep paper.aux. From the same directory run python3 -B build_reader.py with Pandoc and lxml installed, the current project card.json beside the source, and the included citation.bib and reader.css. The resulting index.html uses native MathML. The integration script is for collection maintainers only; neither it nor the reader is needed for the exact checks.

For HTML regeneration in a disposable copy of the version-specific source folder (with the original project folder beside it), copy the active card before running the reader generator:

    cp ../separable-contact-degrees/card.json .
    python3 -B build_reader.py

## Online edition

[PDF (v2)](../../preprints/separable-contact-degrees-v2.pdf) · [HTML (v2)](../../reading/separable-contact-degrees-v2/index.html) · [Notes (v2)](../../notes/separable-contact-degrees/index.html)
