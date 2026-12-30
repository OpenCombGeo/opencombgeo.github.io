"""Exact finite arithmetic used in Lemma (dense simple matroids)."""
from fractions import Fraction
from math import comb, factorial
assert 20 * 23**7 < 8 * 27**7
print('k=3: alteration PASS')
for k,T,J in [(4,10,5),(5,21,4),(6,42,4),(7,79,4),(8,142,4),(9,248,4)]:
    u,q=2**k*T,3**k
    N=1
    for j in range(1,J+1):
        N=N*j*q+u**j
    den=factorial(J)*q**J
    exact=sum(Fraction(u,q)**j/factorial(j) for j in range(J+1))
    assert Fraction(N,den)==exact
    gap=(2**k-1-T)*N-comb(2*k-1,k)*den
    assert gap>0
    print(f'k={k}: {gap}')
u,q,J=1047552,59049,17
N=1
for j in range(1,J+1): N=N*j*q+u**j
den=factorial(J)*q**J
assert Fraction(N,den)==sum(Fraction(u,q)**j/factorial(j) for j in range(J+1))
assert N>23648768*den
print('k=10: Taylor PASS')
assert 10*2047*2048>210*177147
print('k>=11: base check PASS; monotonicity justified analytically in manuscript.')
