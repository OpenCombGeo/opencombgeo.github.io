# Three-direction totally separable disk packings

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note proves a new density bound for uniformly bounded disks with arbitrary spacings in three separating directions, the sharp Fejes Tóth density for three equispaced line families, and two further exact or sharp subcases with variable spacings, including finite periodic gap patterns. The unrestricted unequal-disk conjecture and the dual covering problem remain open. All estimates in this note are analytic; the figure is illustrative and no numerical experiment supplies a mathematical proof.

## Reproduce the manuscript and reader

The existing vector figure is sufficient. To regenerate the PDF/PNG figure, run 'python3 make_figure.py' with NumPy and Matplotlib installed. Build the manuscript using a standard TeX Live installation with geometry, Latin Modern, AMS, microtype, graphicx and hyperref:

    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex

Then run 'python3 build_reader.py' with Pandoc and Python lxml installed. It generates an HTML reader with native MathML and the article's citation. The collection's current shared typography and navigation accompany the deployed reader; both registry sidecars in integration/ are bound to the reviewed edition. A fresh copy of the exact manuscript and source archive can be checked against SHA256SUMS.txt.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
