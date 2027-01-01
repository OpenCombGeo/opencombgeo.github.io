# Minimum Vertex Dilation on the Boundaries of Squares and Nearly Square Rectangles

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Theorem 3 gives the minimum vertex dilation on the perimeter of a square or a rectangle of aspect ratio at most 1.01. Chords may not cross, and there are no interior vertices. The square optimum is approximately 1.42293134. The finite estimate assumes a sample containing all four corners.

## Guide to the proof

- Section 2 locates the maximizing height difference. The integer check below reproduces the square bracket.
- Sections 3–5 keep both extreme chords of the central strip. Balancing the detours in both orientations gives the lower bound and the stability of the contacts (Theorem 5).
- Sections 6–7 give the two-fan completion and pass between finite samples and the whole boundary. The limiting contacts do not determine the entire chord system.

The midpoint pattern and opposite terminal orientations are credited to [Galant's presentation](https://orbi.umons.ac.be/bitstream/20.500.12907/48115/1/slides.pdf). The left diagram illustrates the separators, not a complete triangulation. The right shows a finite selection of the chords, not a numerical optimization.

## Checking the square value

Run the following Python 3 code with exact integer and rational operations. The two derivative signs enclose the optimizer; monotonicity on the bracket bounds the numerator and denominator separately.

```python
from fractions import Fraction as F
from math import isqrt
s = 10**15
def root(x):
    j = isqrt(x * s**2 // 1)
    return F(j, s), F(j + 1, s)
lo, hi = F('0.12012748993'), F('0.12012748994')
g, G = root(2)
f, _ = root(1 + (1-hi)**2)
_, H = root(1 + (1-lo)**2)
assert 1 - G*lo + (lo**2-lo-1)/root(1+(1-lo)**2)[0] > 0
assert 1 - g*hi + (hi**2-hi-1)/root(1+(1-hi)**2)[1] < 0
assert F('1.42293133') < (f+g+lo)/(2*root(1+hi**2)[1])
assert (H+G+hi)/(2*root(1+lo**2)[0]) < F('1.42293134')
```

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/square-boundary-vertex-dilation.pdf) · [HTML](../../reading/square-boundary-vertex-dilation/index.html) · [Notes](../../notes/square-boundary-vertex-dilation/index.html)
