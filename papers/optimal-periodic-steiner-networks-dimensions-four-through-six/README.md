# Optimal periodic Steiner networks in dimensions four through six

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This package contains the six-page manuscript, its LaTeX source and style, a vector schematic of the three quotient graphs, and two independent exact certificate replays. The mathematical statement concerns the minimum of the Euclidean length–covolume ratio when the lattice can vary. It gives exact values only in dimensions four, five and six, not for each prescribed period lattice or in every dimension.

## Read and build

Open paper.pdf. To reproduce the PDF from its source with an ordinary TeX Live installation (including AMS, Latin Modern, geometry, graphicx, microtype, booktabs, and hyperref), run from this directory:

    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex

The existing vector figure is sufficient. To regenerate it and its raster preview, optionally run 'python3 figures/make_figure.py' with NumPy and Matplotlib installed. This figure only illustrates abstract quotient graphs; no numerical figure data is used in the proof.

## Verify the finite step

Extract verification.zip; its README describes all files, their formats, the exact counting procedures and the winning/losing distinctions. Run both methods in the extracted verification directory:

    python3 -B verify.py
    python3 -B recheck.py

Python 3.8+ and a C++17 compiler named g++ suffice; the second method only requires Python. Both use exact arithmetic. Expected logs are supplied. The source archive includes no precompiled programs or exploratory scripts.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
