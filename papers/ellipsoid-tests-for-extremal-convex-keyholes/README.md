# Ellipsoid tests for extremal convex keyholes

Alexander Tolmachev, 27 December 2026.

This package contains a proof that a compact Euclidean key admits a nonball minimum-mean-width keyhole precisely when it fits inside a prolate ellipsoid whose major semiaxis is the key's circumradius. The inverse oblate-ellipsoid characterization assumes that the fixed container is a Minkowski summand of a ball; the example of a triangular container shows why it is not asserted in general. No claim concerns minimal volume or area. Neither theorem uses a computational certificate.

To reproduce the files:

1. Compile paper.tex three times with pdfLaTeX, with opencombgeo-journal.sty and figure-1.pdf alongside it. The standard TeX Live packages Latin Modern, amsthm, geometry, graphicx, hyperref and microtype suffice.
2. To regenerate Figure 1 from its support functions, run python3 make_figure.py with NumPy and Matplotlib installed. The dashed circles show the circumcircles; the graph is the normalized support deficit. The diagrams are illustrative, not numerical evidence for the equivalences.
3. After compiling the PDF, run python3 build_reader.py with Pandoc and Python lxml installed. It takes paper.tex, the labels in paper.aux, reader.css and card.json and produces index.html and citation.bib. The public reader uses the collection's shared mathematics assets and includes its Notes backlink.
4. Integration sidecars match card text and Notes excerpts to the exact reader. SHA256SUMS lists the digest of each payload, and release-manifest.json records scope and technical checks.
