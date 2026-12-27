# Three-point piercing of all but one color for planar bodies of constant width

Alexander Tolmachev, 27 December 2026. Three points suffice for the union outside one color for all planar constant-width bodies; the statement extends to the specified neighborhood of an elliptic difference body, not to all convex bodies.

## Verify the geometric certificate

Extract `verification.zip` and run `python3 verify.py --exact` with Python 3.9 or later. No third-party packages are needed. The reference computation checks 30 strip windows, 91 polygons and 193 rotation stations for each polygon using integer comparisons; the included README explains the output. The paper proves why these finite checks cover all positions, all orientations and all bodies of the claimed class.

## Reproduce the article

With Matplotlib and NumPy installed, run `python3 make_figure.py` next to `verification.zip` for the vector and PNG versions of the figure. The center panel uses a row from the certificate. Run `pdflatex paper.tex` until cross-references stabilize. Run `python3 build_reader.py` (Pandoc and lxml required) in that directory for the native-MathML reader and BibTeX. The completed site serves `verification.zip` at the archive path given in the card, provides the shared typography assets, and uses the two integration records for the public note and article card.
