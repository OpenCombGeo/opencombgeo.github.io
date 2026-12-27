# Real-analytic five-chromatic normed planes

Alexander Tolmachev, 21 December 2026. Revised 27 December 2026.

One five-coloring works for continuum many affinely inequivalent, strictly nested analytic unit balls with positive curvature. The ordinary chromatic number of each is five, and the measurable chromatic number is at least six. Each neighborhood of the disk in any fixed finite differentiability norm contains continuum many of the balls. The analytic construction is existential. The separate octagonal and rounded examples have an explicit common Borel five-coloring.

## Manuscript

Compile from this directory using a standard TeX Live installation with TikZ, Latin Modern and the packages in opencombgeo-journal.sty. The vector artwork for the first figure is included. The remaining PDF illustrations are drawn in the manuscript.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

The [published PDF](../../preprints/five-chromatic-normed-plane.pdf) is available in the preprints directory. To regenerate the first illustration, run the following in figures with the standalone class and Poppler.

    pdflatex patch.tex
    pdftocairo -svg patch.pdf patch.svg
    pdftocairo -png -singlefile -scale-to 1200 patch.pdf patch

After compiling the manuscript, run the following from the paper directory with Python, lxml and Pandoc installed. Keep paper.aux until this step finishes. Inside the collection the script writes the MathML article and figures into [the reader directory](../../reading/five-chromatic-normed-plane/). When run in the standalone package it writes these files next to paper.tex. It uses the project’s shared assets for formula reflow. The overview excerpts are tied to the exact reader hash.

    python3 build_reader.py

## Reproducibility

Extract [the verification package](../../verification/five-chromatic-normed-plane.zip) and run the following inside it.

    python3 verify.py --case wheel
    python3 verify.py

The wheel case verifies the finite steps in the analytic construction. The full run adds the graph for the rounded bodies and the six graphs for the octagonal intervals. Use the --python option to avoid compilation. The exact geometric reductions and the analytic argument are in the paper. These computations do not constitute a formal proof of the continuous statements.

The alternative using the Heule–Przybocki graph and Fang’s character appears at the end of Section 4. Its two upstream files are optional and excluded from this package. The main proof uses the independently checked 102 directions.
