# Piercing Helly numbers of triangle and quadrilateral translates

[PDF](../../preprints/planar-triangle-quadrilateral-piercing-helly.pdf) · [Read online](../../reading/planar-triangle-quadrilateral-piercing-helly/index.html) · [Overview and history](../../notes/planar-triangle-quadrilateral-piercing-helly/index.html)

Which triangles and quadrilaterals have a finite Helly number for piercing their translates with a prescribed number of points? For triangles a finite test exists only for one or two points. For two-point piercing of translates of a fixed quadrilateral, a finite test exists exactly when two opposite sides are parallel. In the case of one parallel pair, testing up to eleven members suffices; optimality is not asserted.

## Scope and reproducibility

This is an analytic proof. Run python3 -B verify.py to reproduce verification.log with the Python standard library. The rational checks cover finite instances and are not a proof of the classification. The source SVG of the diagram is embedded in make_figure.py. Render figure-1.png before compiling the paper.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
