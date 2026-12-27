# Belt directions and extremal X-ray numbers

Alexander Tolmachev, 27 December 2026.

The paper proves a dimension reduction for direction illumination and X-raying along a prescribed collection of independent belt directions. It obtains sharp bounds at codimension two and identifies the triangle times a cube as the unique general extremizer up to affine maps. Neither the general X-ray conjecture nor the centrally symmetric problem without a belt-rank assumption is asserted. The proofs are analytic; no numerical certificate is used.

To reproduce the files:

1. Compile paper.tex three times with pdfLaTeX, with opencombgeo-journal.sty and figure-1.pdf in the same folder. A standard TeX Live installation with Latin Modern, amsthm, geometry, graphicx, hyperref and microtype suffices.
2. To regenerate the original vector and raster illustrations, run python3 make_figure.py with Matplotlib and NumPy installed. The first is a planar section through two vertical fibers. The second is an oblique projection of a triangular prism whose rim points require opposite vertical signs. The drawing is explanatory, not a proof by measurement.
3. After compiling, run python3 build_reader.py with Pandoc and Python lxml installed. It reads paper.tex, the document labels in paper.aux, reader.css and card.json and writes index.html and citation.bib. The public reader is designed for the collection layout: it uses the shared mathematics styles and links back to the corresponding Notes page.
4. Integration sidecars match card text and Notes excerpts to the included reader. SHA256SUMS gives the digest of each deliverable; release-manifest.json records the scope and local checks.
