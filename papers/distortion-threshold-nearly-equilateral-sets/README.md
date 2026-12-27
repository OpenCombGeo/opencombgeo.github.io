# A distortion threshold for nearly equilateral sets

This paper concerns nearly equilateral subsets of real power-norm spaces with a tolerance going to zero as the dimension grows. It characterizes polynomial growth in every logarithmic equilateral regime and contrasts this with the known even-exponent rank benchmark. It does not characterize all the other exponents. The proof is analytical: no data, certificate, or search output is required.

## Reproducing the materials

1. Run `python3 make_figure.py` with Matplotlib to recreate the vector illustration and its PNG preview. It compares two explicit polynomial evaluation words on the five-element field; the three disagreements give the distance to the power of the norm exponent.
2. With pdfLaTeX, Latin Modern and standard AMS, graphics and hyperlink packages, run `pdflatex -no-shell-escape paper.tex` twice, keeping the style and vector figure next to the source.
3. Run `python3 build_reader.py` using Pandoc and Python lxml to regenerate the native-MathML reader and citation. The site supplies its shared typography and reader script.

The two integration sidecars bind card typography and Notes excerpts to the accepted materials. The manifest and checksum list bind the publication files.
