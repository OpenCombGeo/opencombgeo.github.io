# Exact diameter-pair profiles in polyhedral norms

Alexander Tolmachev, OpenCombGeo, 28 December 2026.

This manuscript proves a finite geometric template representation and an
exact eventual shifted balanced Turán profile plus a single integer
constant for diameter-pair counts for every fixed polyhedral norm. The explicit rational
three-dimensional example has equilateral-family parameter 3 and at
least one universal singleton type, so the linear coefficient is at
least 1/3. It does not determine the example's exact coefficients, the least threshold, or unrestricted unit-distance counts.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`, `paper.pdf`:
  standalone scientific source and compiled PDF.
- `verify_positive_linear.py`, `VERIFICATION.md`: exact rational
  certificate replay for the example in Section 5. This is separate from
  the analytic proof of the general theorem.
- `make_figure.py`: reproducible schematic (Python 3, Matplotlib, NumPy);
  the picture is explanatory, not the proof certificate.
- `index.html`, `reader.css`, `citation.bib`, `card.json`,
  `history-labels.json`, `build_reader.py`, `build_integration.py`:
  reader with native MathML, card and exact excerpt regeneration.
- `integration/`: exact reviewed-answer math spans and reader-derived
  Notes sections for the usual OpenCombGeo integration.
- polyhedral-diameter-pair-profiles.zip: standalone reproducibility
  package with the exact script and verification guide.
- `release-manifest.json`, `SHA256SUMS.txt`: content checksums and scope.

With Python 3 (assertions enabled), run:

    python3 verify_positive_linear.py

No external data, LP solver or third-party package is required for this
certificate. Every one of the 90 possible four-clique patterns is checked
with exact rational Farkas multipliers reconstructed from the indicated
sparse row support. The same script checks the integer row determinants
and the exact rational witness's active bits, inactive strict margin and
pair adjacencies. See VERIFICATION.md for the complete encoding and
exhaustiveness explanation.

To regenerate the figure and manuscript in a standard LaTeX environment:

    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

The native reader and integration use Pandoc and Python lxml:

    python3 build_reader.py
    python3 build_integration.py

The manuscripts cite the established leading asymptotic due to
Swanepoel, planar exact counts due to Brass, earlier ternary subcube graph
coding and symmetrization, prior antipodal segment geometries and graph
neighborhood diversity. The new conclusions concern geometric feasibility
and multiplicity capacities, exact diameter-pair optimization and the
eventual profile, with an explicit positive-linear example. The exact
proof, shifted-profile refinement and all 90 certificate systems were mathematically reviewed
independently by two AI reviewers. Bounded literature searches were
conducted, not an absolute priority claim.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
