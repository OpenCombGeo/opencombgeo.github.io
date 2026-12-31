"""Exact rational and polynomial checks for the box selection article.
Requires Python 3 and SymPy. Not a formal verification of analytic proof."""
import sympy as S
R=S.Rational
e=R(2,25); C=R(277,500)
a,b,c=map(R,["302/1000","410/1000","429/1000"])
K=1-C-a*a-b*b-c*c
def low(x,y): return (2*(x+y)-2*(x*x+y*y+x*y)-C)/(2*(1-x-y))
x,y=low(a,b),low(a,c); z=y+b-a
assert (K,x,y,z,1-c-x)==(R(531,200000),R(1441,8000),R(49197,269000),R(78249,269000),R(3127,8000))
assert K+x*x+y*y+z*z-(1-c-x)**2==R(110292627,289444000000)>0
A=(1+e)/2; L=3*(1-e)/2
D=S.diag(1-2*A*A,1-A*A,1); r=S.Matrix([e,(1-e)/2,1])
s=(r.T*D.inv()*r)[0]
assert s==R(52716,40117)
opt=D.inv()*r/(1+s)
assert opt==S.Matrix([7700,26050,40117])/92833
assert 0<=opt[0]<=opt[1]<=opt[2]<=R(2,3)
F=s/(1+s)
assert F==R(52716,92833) and F/8==R(13179,185666)
assert R(1,3)+R(81,625)<R(5,9)<F
assert 1-(1-L/6)**2>A*A
assert R(2,9)+10*e/9==R(14,45)<F
assert 4*e/3<F
a,B,G=S.symbols("a B G"); b,c=1-B,1-G; Dp=B+G
v=[a*(1-L*B),a*(1-L*G),1-B-(1-e)*G]
w=a*(1-L*Dp)
T=e*G-w
f=1-a*a-b*b-c*c+sum(z*z for z in v)-T*T
assert S.expand(f-(2*B*G+2*e*G*(1-Dp)-2*L*L*B*G*a*a+2*e*G*a*(1-L*Dp)))==0
P=S.symbols("P"); a=1-P
v=[1-P-(1-e)*B,1-P-(1-e)*G,1-B-(1-e)*G]; w=1-P-(1-e)*(B+G)
T=e*G-w
f=1-a*a-b*b-c*c+sum(z*z for z in v)-T*T
assert S.expand(f-2*e*G*(2-P-(2-e)*G))==0
print("PASS: exact lower threshold arithmetic, low-region optimum, mixed cases and polynomial identities")
