# A trapezoidal cover for closed curves under quarter-turns

Alexander Tolmachev, 27 December 2026.

The article gives a four-sided counterexample to the conjectured minimum-area quarter-turn cover of Jung, Yoon, Ahn and Tokuyama. It uses their fixed half-turn placement result after first choosing a sufficiently narrow coordinate projection. An elementary finite-direction width bound treats all even rotation groups and is sharp for horizontal strips. The overall optimum is not asserted. The earlier theorem for triangular containers is credited rather than claimed as new.

Read **paper.pdf** or **index.html**. To rebuild with a standard TeX Live installation, keep **paper.tex**, **opencombgeo-journal.sty** and **figure-1.pdf** together and run `pdflatex paper.tex` twice (repeat once if cross-references have not stabilized). With a working TeX build, `python3 build_reader.py` regenerates the native MathML reader and BibTeX; it requires Pandoc and Python lxml. Run `python3 make_figure.py` with Matplotlib to reproduce the vector and PNG figure comparing both regions at the same scale. The derivation is analytic and no numerical search or verification archive is required.

**card.json** provides the question, answer and source history; **integration/** binds the Notes excerpts and formula spans to the current reader and card. **SHA256SUMS** covers all fourteen public payloads. The shared reader stylesheet and script are provided by the target site.
