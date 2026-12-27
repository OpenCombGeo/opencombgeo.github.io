# A norm-independent list of optimal Steiner tree topologies

A complete analytical proof that a single-exponential candidate list contains
all reduced positive minimum Steiner tree topologies for a given finite
labeled point set, simultaneously over every norm. A constructive proof is
specified for rational terminal coordinates in fixed dimension. It enumerates
decodable words whose length has an explicit upper bound and uses rational
linear-programming feasibility to enumerate affine sign patterns. No
computation or finite numerical experiment is used as a certificate. The
proof does not claim that every decoded candidate is realizable or optimal,
or that exact minimum lengths can be compared in polynomial time.

## Files
- paper.tex: complete LaTeX source, proofs and candidate-list procedure.
- opencombgeo-journal.sty: shared typesetting style.
- figure-1.pdf and figure-1.png: illustrative separator and matched ports.
- make_figure.py: reproducible illustrative figure (Python 3, NumPy, Matplotlib), not a computational certificate.
- build_reader.py and reader.css: source-to-native-MathML reader generator and styles (Python 3, Pandoc, lxml); generated HTML is in the reading directory.
- card.json and citation.bib: public metadata.

To regenerate, run `python3 make_figure.py` followed by `pdflatex paper.tex`
two or three times, then `python3 build_reader.py` from the directory with
`paper.aux`. All references are public primary sources. The enormous
explicit enumeration bound is theoretical; no executable claim of a
practically efficient enumeration is made.
