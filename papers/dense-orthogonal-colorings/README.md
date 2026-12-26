# Six colors are necessary for dense regular orthogonal colorings

Alexander Tolmachev, 25 December 2026.

This note improves the lower bound for proper orthogonality colorings
of the sphere and real projective plane with dense classes from five
to six under either Lebesgue measurability or the Baire property.
The previous bound of five, the upper bound of seven in the regular
case, the unrestricted upper bound of six, and the common-meridian
argument are due to the preprint contributed by Jonathan A. Noel,
Hexagon:2612.01332v1 (12 December 2026).
The original question is Holmsen and Lee (Mathematika 62, 2016,
Section 4.2). The proof uses their four-color characterization.

## Files
- paper.tex: complete analytical proof.
- opencombgeo-journal.sty: OpenCombGeo standard 11pt publication style.
- figure.py, figure-1.png: geometric illustration of the last step.
- build_reader.py, reader.css: native MathML reading edition generator.
- card.json, citation.bib: card and citation metadata.

Run `python figure.py` (Python 3 with numpy and matplotlib), then run
`pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice.
Run `python build_reader.py` with Pandoc and lxml installed to regenerate
the HTML at the relative reading-edition location within the same
site tree. The figure is illustrative; the proof requires no
computer search or numerical certification.

The theorem makes no claim to determine the exact regular minimum
of six versus seven or improve the unrestricted interval of four to
six. The original paper by Noel is AI-generated, not peer-reviewed;
the four-color rigidity argument is therefore included with the
credit and reduced to the published Holmsen--Lee theorem.
