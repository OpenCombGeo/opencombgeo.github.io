# Optimal L₁ distortion of the Hilbert simplex

[PDF](../../preprints/hilbert-simplex-variation-l1-distortion.pdf) · [Read online](../../reading/hilbert-simplex-variation-l1-distortion/index.html) · [Overview and history](../../notes/hilbert-simplex-variation-l1-distortion/index.html)

What is the least L₁ distortion of a Hilbert simplex, or equivalently the tropical variation norm? For a simplex with n positive coordinates (dimension n−1), the exact optimum is attained by a single permutation orbit of a linear functional and is computable by a finite rational linear program. Its sharp leading asymptotic is √(3n/(2π)). This also gives the multiplicative distance of the regular simplex difference body from the class of zonoids. The L₁ target dimension is unrestricted.

## Scope and reproducibility

Run python3 -B verify.py with NumPy and SciPy (HiGHS) to reproduce verification.log. The solver supplies candidate vectors only; exact rational primal and dual feasibility and equality of costs certify each table entry. The table is not needed for the asymptotic proof. The figure plots the exact values, the arithmetic-progression bound computed by subset counting, and the leading term. Render figure-1.png before compiling.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Matplotlib). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
