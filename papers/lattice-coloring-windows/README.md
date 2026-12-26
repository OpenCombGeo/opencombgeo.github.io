# When does a lattice proximity graph need only its clique number of colors?

Alexander Tolmachev · 2026-12-18

The publication sources and figures are here. Compile using pdfLaTeX with a standard TeX Live installation (including AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx, TikZ, booktabs, fvextra and needspace). Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times. The ready publication PDF is in `../../preprints/lattice-coloring-windows.pdf`.

This manuscript preserves its 18 December 2026 revision 8 date. Run `python3 -B check-example.py`, `python3 -B check-rotated-square.py`, `python3 -B check-crossed-phases.py`, and `python3 -B check-affine-examples.py` from this directory (Python 3.12.16 standard library; assertions enabled). The scripts check the exact illustrative finite claims; the general theorems are analytic. All original diagram assets are included. Optional original renderers are provided for figure provenance: `render-rotated-square.py` needs Matplotlib, `render-cover.py` needs lxml and writes a cover SVG (it also updates a legacy paper.html if one is present), and the draw/adapt scripts use the standard library. Run optional renderers on a copy if needed; they are not required for compilation or proof verification. The existing publication figures and their mobile companions are included.
