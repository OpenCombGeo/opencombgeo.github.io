# Equilateral sets in the four-dimensional tropical norm

Alexander Tolmachev · 27 December 2026.

**Statement.** The maximum size of an equilateral set in the four-dimensional tropical variation norm is ten. Every equilateral set of at least eight points lies on a sphere whose radius is half the common distance; a seven-point example fails this property. The general finite parameter reduction does not assert the Sperner equality in dimensions greater than four.

**Exact verification.** The public verification archive contains `verify_tropical4.cpp`, `verify_tropical4.log`, `README-verification.md` and their SHA-256 manifest. The program generates all 37 path/cycle directions of the four nonbase coordinates, checks 2,324,784 determinants, examines 184,819 rational parameter tuples (2,503 pass the primitive and exact rank conditions), enumerates each vertex graph and calculates its maximum clique exactly. It also checks the seven-point witness. See the accompanying reproducibility instructions for the full expected output. No numerical optimization or floating-point arithmetic is used.

**PDF and HTML.** Compile `paper.tex` with `pdflatex -no-shell-escape paper.tex` three times using standard TeX Live, Latin Modern and AMS packages. With Pandoc and Python lxml installed, run `python3 build_reader.py` to recreate the native MathML reader and citation. The supplied `make_figure.py` reproduces the coordinate matrix illustration using NumPy and Matplotlib; this is not part of the exact verifier. Card and Notes integration metadata and the complete release SHA-256 manifest are included.
