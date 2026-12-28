# Fractional Borsuk and illumination numbers can differ for zonotopes

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

An explicit 3-dimensional zonotope with eight integer generators has own-ball fractional Borsuk number at most 37/13 and fractional illumination number at least 578/203. The exact gap is certified using 41 independent vertex classes of the 58-vertex diameter graph and a dual weight vector checked on all 516 generic illumination sign patterns. Cartesian powers amplify the gap exponentially in the fractional and ordinary values. General centrally symmetric cap-body exponential separation and the product identities are credited as prior; the new assertion is specific to zonotopes. Neither exact base optimum nor an optimal ratio is claimed.

## Exact verification

Extract verification.zip into a clean directory and read its README.md. It contains certificate.json, verify.py, expected-output.txt and SHA256SUMS.txt. The verification needs only Python 3.8+ and integer arithmetic. Run:

    python3 verify.py

The expected output states 58 chambers, 56 signed rays, 516 generic illumination sign cells and sets, 41 independent classes, minimum cover 1950, maximum illuminating weight 203 and the strict rational separation. The proof of completeness of the sign enumeration, the vertex transfer and the ordinary product consequence are in the manuscript. The certificate and verifier have been independently replayed using alternative exact enumeration approaches. No human or Lean verification is claimed.

## Manuscript reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The compiled note is paper.pdf. The figure is illustrative, drawing the same 58-vertex zonotope with the second view colored by its dual vertex weights. It is not a geometric approximation used in the proof. To reproduce it, extract the exact certificate and verify.py next to make_figure.py. The figure generator uses Python 3, NumPy, SciPy and Matplotlib (these are needed only for the figure, not the proof certificate).

From an extracted manuscript archive, run:

    unzip -q verification.zip certificate.json verify.py
    python3 verify.py
    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, which the reader generator uses to transfer statement, section and equation references. The reader generator requires Pandoc and lxml. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes the two local sidecars only and does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. Check payload integrity using SHA256SUMS.txt. The separate verification archive is exposed from the article's catalogue and reader.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
