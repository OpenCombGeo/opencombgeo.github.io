# Positive linear diameter-pair correction in a rational polyhedral norm

This is an exact certificate for the example in the proof of the polyhedral
diameter-pair profile theorem. It does not enumerate every norm or face
template and does not compute the exact value of the linear coefficient in
this example.

## Replay

Run `python3 verify_positive_linear.py` with assertions enabled (the default).
It requires no third-party packages, network access, LP solver or input
files. On ordinary hardware the replay takes substantially less than a
second. Expected output:

    PASS: all 90 four-positive-face candidates exactly infeasible
    PASS: row determinants min 80 ; three positive faces and singleton, inactive exact margin 17/1000

Everything used for certification is computed with integers and
`fractions.Fraction`. Floating-point linear programming was used in
discovery only, to select sparse certificate supports. Its outcomes are not
assumed in the replay.

## Interpretation and exhaustiveness

The norm on R^3 is the maximum of the absolute values of the six integer
linear forms in M. Every three rows are independent, as checked by exact
determinants, so a positive-dimensional strip face has at most two active
forms. Its signature is the pair(s) of active forms and their 0/1 signs;
two faces are adjacent exactly when they have an opposite sign at a
common form. A four-clique of positive-dimensional faces must share one
active form i: otherwise the pairwise-intersecting supports lie in a
triangle of three 2-subsets, and repetition would contradict adjacency.
With common i, exactly two faces must have either sign, since within a
sign each pair requires one additional common active coordinate of
opposite sign. Denote the secondary coordinates of the lower and upper
pairs by j and k respectively. They differ from i, but can equal each
other. Reflection interchanges lower and upper pairs, so j<=k suffices.
All 6*binom(6,2)=90 triples (i,j,k) appear once in SUPPORTS, checked by
the verifier.

Write u=q1-q0 for the lower pair ordered by increasing form j,
v=y1-y0 for the upper pair ordered by increasing form k, and p=y0-q0.
The five necessary equalities are f_i(u)=0, f_j(u)=1, f_i(v)=0,
f_k(v)=1, f_i(p)=1. Exactly row-reduce them in 9 variables to a
particular solution and four free variables. Every six difference
vectors u,v,p,p-u,p+v,p+v-u must have norm at most one. Encode the
inequalities in precisely this vector order, followed by M row order,
followed by signs -1,+1. This gives 72 inequalities A x <= b in four
variables. No strict inequalities are needed to rule out the clique.
The zero-based selected row indices are stored in SUPPORTS. For each
support solve A^T y=0, b^T y=-1 exactly, setting all other components
to zero; verify all components nonnegative and all five equations
literally. Such a Farkas multiplier gives 0 <= -1 if Ax <= b, proving
infeasibility.

The second check uses four rational points in one six-strip intersection,
with the active signatures documented in the script. It verifies all
active equalities, every inactive strict inequality, independent active
ranks 2,2,2,3, and all six pair adjacencies. Thus there are three
pairwise-adjacent positive-dimensional face interiors and one singleton
adjacent to all three. Together with the four-clique impossibility this
gives a(X)=3 and a linear correction coefficient at least 1/3 in the
eventual exact diameter-pair profile. In particular this norm does not
have an eventual bounded correction to its balanced three-partite
Turán count. No exact value of that coefficient is claimed.
