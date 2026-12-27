# Full-weight words in ternary cyclic codes: two counterexamples and a general construction

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

The article source is paper.tex with the shared publication style in opencombgeo-journal.sty. The proofs are analytic except for a short explicit character-sum table at length 229. Run python3 verification/verify_orbit_table.py from this directory to reproduce the modular arithmetic, quotient table, and full sign-vector calculation with exact integers. The script does not use external data, optimization, or codeword search. See verification/README.md for the precise checks. Figure 1 is a schematic and can be regenerated with python make_figure.py (Matplotlib). Compile twice with pdflatex paper.tex, then use python build_reader.py (Pandoc and lxml) to regenerate the MathML reader. The integration records synchronize the card and Notes page with that reader.
