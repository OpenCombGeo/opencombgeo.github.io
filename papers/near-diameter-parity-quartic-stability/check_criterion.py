# Reproduce the exact polynomial identities in the article using SymPy.
import sympy as S
h,q,r,a,b,c,d,z,s,e=S.symbols('h q r a b c d z s e',real=True)
assert S.expand(h*h+(q+r-h)**2-q*q-r*r-2*(h-q)*(h-r))==0
proj=a*a+c*c-2*a*c*z+(a+b)**2+(c+d)**2-2*(a+b)*(c+d)*z-b*b-d*d
assert S.expand(proj-(2*a*(a+b)+2*c*(c+d)-2*(a*c+(a+b)*(c+d))*z))==0
t=S.sqrt(2*h*(1-h))
p=[S.Matrix(x) for x in [(0,0,0),(t,0,1-h),(0,0,1),(0,t,h)]]
from itertools import combinations
dist={(i,j):S.expand((p[i]-p[j]).dot(p[i]-p[j])) for i,j in combinations(range(4),2)}
assert dist=={(0,1):1-h*h,(0,2):1,(0,3):2*h-h*h,(1,2):2*h-h*h,(1,3):1,(2,3):1-h*h}
assert S.limit(1/((1+S.sqrt(1-h*h))*(2-h)**2),h,0,dir='+')==S.Rational(1,8)
assert S.limit(1/((S.sqrt(1+s*s)+1)**2*(1+S.sqrt(1-(S.sqrt(1+s*s)-1)**2))),s,0,dir='+')==S.Rational(1,8)
assert S.Rational(25,144)>S.Rational(1,6)
print("PASS: exact projection and height identities, six distances, both sharpness limits and uniform bound")
