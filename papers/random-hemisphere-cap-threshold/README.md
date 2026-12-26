# A sharp threshold for random hemisphere coverings of a spherical cap

Alexander Tolmachev, 26 December 2026.

The paper establishes the sharp proportional coverage threshold for a prescribed fixed spherical cap by random hemispheres whose centers lie in another fixed hemisphere. The exact two-angle variational expression, exponential probability bounds away from the boundary, one-dimensional reduction for acute/right angle, and sequential angular endpoint laws are proved. The previously answered sample-dependent existential-radius problem and point-covering probability are distinguished. The Gaussian comparison, positive-part moment and projected-feasibility techniques are classical; no first general learning-theory or phase-retrieval theorem is asserted.

## Reproduction

- Run `python3 make_figure.py` (Matplotlib and NumPy) to reproduce the PDF schematic and PNG preview.
- Run `pdflatex paper.tex` twice, or until references stabilize, with the supplied style.
- Run `python3 build_reader.py` (Pandoc and lxml) after compilation to regenerate the native MathML reader `index.html` and canonical `citation.bib`.
- `card.json` contains collection metadata.

The plotted threshold curves are deterministic numerical illustrations of the elementary one-dimensional formula. All theorem proofs and angular limits are analytical, requiring no numerical certificate or external data. Bibliographic links refer to public literature, original public problem discussions and the associated formalization discussion.
