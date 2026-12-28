# Antipodal-free chamber families and diameter graphs of zonotopes

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For an essential central real hyperplane arrangement, the largest family of closed chambers whose union contains no two opposite nonzero vectors has size equal to the absolute constant term of its characteristic polynomial. The old generic strict-halfspace count supplies the lower bound. The upper bound uses the classical Varchenko–Gel'fand degree filtration and the impossibility of a nonzero periodic measurable function supported in finitely many translates of an antipodal-free closed cone union. This applies to arbitrary independent chamber families without a common strict halfspace assumption. The normal fan identification gives the maximum independent vertex class in the diameter graph of every zonotope in its own norm. With vertex transitivity, the fractional Borsuk and illumination numbers equal the ratio of the characteristic polynomial's absolute evaluations at −1 and 0. The numerical illumination ratio itself follows from older generic counts and symmetry. Explicit directions give ordinary own-ball Borsuk and illumination numbers d+1 for classical Coxeter types A, B, C and D. No weighted independence formula, exceptional-type ordinary determination or ambient-space Borsuk bound is claimed.

The figure depicts four central lines and the corresponding octagonal zonotope with exactly three chambers in the chosen strict halfspace and their three independent vertices. The coordinates and incidence test are explicit in make_figure.py. The figure is illustrative and not a computational proof of the general theorem.

## Reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The compiled note is paper.pdf. The script make_figure.py generates the figure PDF and PNG using Python 3, NumPy and Matplotlib.

From an extracted archive, run:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, which the reader generator uses to transfer statement, section and equation references. The reader generator requires Pandoc and lxml. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes the two local sidecars only and does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. Check payload integrity using SHA256SUMS.txt.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
