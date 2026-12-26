# Exact verification

These are the fixed data used in Theorem 1 of The sharp reverse isodiametric inequality for planar bisections. The paper proves the reduction to six-vertex envelopes and the convex interpolation between nodes, as well as both analytic corner cases.

Run in this directory:

    sha256sum -c SHA256SUMS
    node verify.js certificate.json
    python3 verify-independent.py certificate.json

Both verifier commands use only the language standard library. The Node checker uses exact BigInt, clips consecutive polygon edges and walks the dyadic prefix tree. The separately implemented Python checker enumerates all feasible pairs of active boundary lines, and proves coverage by disjoint counting of all ordered depth-ten signatures. Python's decimal output only reports relative margin after every strict integer test has passed.

The required common counts are 9195 leaves (maximum depth 10), 9140 metric leaves, 7 triangle-neighborhood leaves, 48 impossible leaves, and 73120 parameter nodes. The Python checker also counts 179481600 ordered depth-ten signatures and 146240 clipped half-polygons. The computations test the data and the two analytic-region inequalities, not the mathematical reductions in the paper.

The JSON consists of rows [[j0,j1,j2,k],[i,selector,intercept,U,V,W]] and analytic rows [[j0,j1,j2,k]]. A box uses intervals [j_r/2^k,(j_r+1)/2^k]. The frame index i makes c=d_i, a=d_(i+1), b=d_(i+2) cyclically. Selector 0 means x=q and selector 1 t=q; q=intercept/10^6 and the symmetric matrix is [[U,V],[V,W]]. The data are fixed witnesses, not a discovery search.
