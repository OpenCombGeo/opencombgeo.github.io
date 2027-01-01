# Diameter Partitions and Half-Diameter Balls in Powers of Finite Metric Spaces

Alexander Tolmachev · 1 January 2027

The source is in paper.tex and uses the OpenCombGeo journal style. The sharp interval refers to covering by balls whose centers are words over the original alphabet. The equality result also applies to balls centered in an extension, but the obstruction beyond the endpoint is for intrinsic centers only.

## Exact coefficient check

The proof of the distance-weighted estimate ends with eight homogeneous polynomials, one for each cone and choice of factor. The following self-contained Python 3 listing expands them by integer convolution. Copy the code block into a Python file and run it without optimization so that assertions remain active. No packages, data, or network access are required. The output columns are cone, factor, degree, count of nonzero coefficients, least nonzero coefficient, and coefficient sum.

This version keeps all three exponents rather than setting the third variable to one. The polynomial variables in the listing correspond to i, j and k in the paper. Each nonzero dictionary entry is a coefficient; cancellation can leave explicit zeros, which are removed for the summary. Every missing coefficient is zero.

~~~python
class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        for key, value in other.items():
            out[key] = out.get(key, 0) + value
        return out

    def __rmul__(self, n):
        return Poly({key: n * val for key, val in self.items()})

    def __sub__(self, other):
        return self + (-1) * other

    def __mul__(self, other):
        out = Poly()
        for (a, b, c), f in self.items():
            for (e, h, l), g in other.items():
                key = (a + e, b + h, c + l)
                out[key] = out.get(key, 0) + f * g
        return out

i = Poly({(1, 0, 0): 1})
j = Poly({(0, 1, 0): 1})
k = Poly({(0, 0, 1): 1})
cones = [(j+k, i+j+k, j), (i+j+k, j+k, j),
         (i+2*j+k, k, j+k), (i+2*j+k, k, i+j+k)]
for cone, (R, H, V) in enumerate(cones):
    d = H + 3*R
    g = H*H + 3*V*V
    if cone >= 2:
        g = g - 3*(V-H)*(2*R-V+H)
    P = H+V
    Q = d+R+V
    Y = 2*d*d - 6*R*R - 6*V*V
    U = 3*((d+R)*(d+R) - V*V)
    for factor in ('L', 'M'):
        alt = factor == 'M' and cone in (1, 2)
        X, B = (Y, U) if alt else (P, Q)
        if factor == 'L':
            A = P*(d-2*R)
            C = 2*R*Q + A
        else:
            A = X*(2*d-R) - R*B
            C = X*(2*d-R) + R*B
        F = 24*R*(d-R-V)*X*B*A - g*(B*B-X*X)*C
        degree = 9 if alt else 6
        assert all(sum(key) == degree for key in F)
        assert all(value >= 0 for value in F.values())
        vals = [value for value in F.values() if value]
        print(cone, factor, degree, len(vals), min(vals), sum(vals))
~~~

Expected output:

~~~text
0 L 6 27 16 172032
0 M 6 27 32 417792
1 L 6 25 64 181440
1 M 9 55 331776 80105074049
2 L 6 26 256 1044832
2 M 9 55 331776 217274767808
3 L 6 28 120 1474560
3 M 6 27 720 884736
~~~

## Reading the argument

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

- In the sum metric on words of length n, the diameter budget is 2nD and the ball radius is nD. The minimum letter distance is one. Theorem 2 bounds the difference between the logarithms of the two counts by O_q(log(n+1)) throughout the common initial interval.
- Theorem 4 gives its sharp universal endpoint for q ≥ 3: 2/[3(q−1)] for arbitrary metrics and 1/q when the distance multiset is the same at every point. The two endpoints coincide for q = 3. For binary words the rates agree at every budget.
- Theorem 5 gives the weighted inequality for pairs of functions. Sections 4–6 locate the maximizing scale using the distance-weighted estimate of Lemma 9. Section 7 proves the covering bound, and Section 9 constructs an obstruction with a ternary equilateral cluster.
- The reader illustration shows the two exact endpoints multiplied by q−1. It is separate from the typeset manuscript.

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

[PDF](../../preprints/diameter-partitions-finite-metric-powers.pdf) · [HTML](../../reading/diameter-partitions-finite-metric-powers/index.html) · [Notes](../../notes/diameter-partitions-finite-metric-powers/index.html)
