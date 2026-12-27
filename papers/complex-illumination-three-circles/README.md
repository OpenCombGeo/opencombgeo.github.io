# Illumination numbers of a three-disc complex body and its products

Alexander Tolmachev, 27 December 2026.

This note proves ill(K)=6, ill(K×D)=14, and a one-direction-wide interval for higher products. Compile paper.tex twice alongside opencombgeo-journal.sty with pdfLaTeX. The exact fourteen-direction table is stated in the paper. Run python check_fourteen.py (standard-library Python 3 only) for the rational/integer certificate: each of the 18,18,20 distinct circle endpoints has at least three active disc-center phases and maximum cyclic gap 14/30, strictly less than 1/2. The manuscript explains why this suffices for all phases, including endpoints, and why the rational lower arc widths correspond to actual illuminating directions.

Run python make_figure.py with NumPy and Matplotlib to reproduce the catalogue illustration (PNG and PDF). This raster plot illustrates the sufficient-arc cover; it is not the certificate. The exact checker is authoritative.
