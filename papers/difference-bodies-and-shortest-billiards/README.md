# Difference bodies and the lengths of shortest billiards

Alexander Tolmachev, 27 December 2026.

The paper proves the sharp all-dimensional Euclidean ratio, a rational linear program for the unrestricted asymmetric ratio, the exact values through dimension seven (with attaining simplex pairs), the dimension-one-through-four sharpness threshold for the linear bound, and logarithmic high-dimensional growth with explicit lower and upper coefficient estimates. The optimal asymptotic coefficient is not asserted. The reversible comparison is credited to earlier work. The universal reduction and asymptotic estimates are analytic; six values have complete finite rational certificates.

## Reproduction

- Unzip verification.zip into a separate directory and run python3 verify.py there. This checks all six exact values and full-rank witnesses using only the Python standard library. The enclosed README documents the file format, primal and dual certificates, rank checks, expected output and optional numerical regeneration. On the site the complete reproducibility archive is linked from the result card and manuscript.

- Run pdflatex paper.tex three times with opencombgeo-journal.sty and the supplied figure-1.pdf. A standard TeX Live installation with Latin Modern, AMS-LaTeX, microtype, graphicx and hyperref suffices.
- Run python3 make_figure.py with Matplotlib to regenerate the vector figure and the matching PNG. The planar construction has the face midpoints of a regular triangle as its three vertices. The second panel draws the n=12 cyclic cotangent increments and their partial sums, on one common vertical scale. The illustrative calculations are not a numerical certificate.
- Run python3 build_reader.py after LaTeX with Pandoc and Python lxml installed. The reader and citation use the same source, labels from paper.aux, reader.css and card.json.
- card.json and integration/ give the metadata, reviewed card spans and Notes data tied to this exact public reader. Relative reader assets and collection routes resolve on the website.
- SHA256SUMS and release-manifest.json record the payload identities and technical checks.
