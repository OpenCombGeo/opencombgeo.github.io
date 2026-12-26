# A counterexample to the boundary-vertex conjecture for minimal lattice coverings

Alexander Tolmachev, 26 December 2026.

The paper disproves Lian–Xue Conjecture 3.4 in dimension three. The complete proof consists of a forced-region argument, an explicit table of integer residue intervals, rational convex combinations, and existence of an inclusion-minimal covering subbody. Neither the covering envelope nor the forced hull is claimed to be inclusion-minimal.

The standalone exact verifier uses only the Python standard library. Run:

~~~sh
python3 verify_certificate.py
~~~

It checks every entry in the residue table, coverage of all 95 residue classes, uniqueness of the five representatives, all convex combination identities, and the two determinants.

Build the figure, PDF and MathML reading edition:

~~~sh
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
~~~

The figure generator uses NumPy and Matplotlib; the reader generator uses Pandoc and lxml. The figure illustrates the two tetrahedra, rather than certifying geometric containment numerically. The article citation is in citation.bib.
