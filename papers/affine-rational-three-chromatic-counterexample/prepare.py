if not __debug__:
    raise RuntimeError('run without -O')
from fractions import Fraction as F
import math,json
from pathlib import Path
p=Path(__file__).resolve().parent
R=240;P=83;C=16384;W=1000000;M=16384
# Literal nonnegative rational numerator certificate; no numerical solver.
weights=[21576, 50685, 44012, 29300, 22926, 49117, 47371, 37712, 14467, 38410, 4935, 5186, 17265, 31697, 15070, 5403, 0, 26169, 35052, 14890, 33276, 24813, 6224, 8868, 25188, 44565, 20224, 28525, 28944, 26604, 40722, 39186, 29504, 25139, 31842, 20690, 7786, 12269, 34388]
assert sum(weights)==W and all(t>=0 for t in weights)
orbits=[]
for z in range(math.isqrt(R*R//P)+1):
 t=R*R-P*z*z
 for x in range(math.isqrt(t//2)+1):
  y=math.isqrt(t-x*x)
  if y>=x and y*y==t-x*x:orbits.append((x,y,z))
assert len(orbits)==len(weights)==39
print(orbits,weights,flush=True)
def atan_interval(n,k):
 terms=[F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k)]
 a=sum(terms);b=a+F((-1)**k,(2*k+1)*n**(2*k+1))
 return min(a,b),max(a,b)
l5,u5=atan_interval(5,24);l239,u239=atan_interval(239,12)
pi_l=16*l5-4*u239;pi_u=16*u5-4*l239
assert 3<pi_l<pi_u<F(22,7) and pi_u*pi_u<10
def cos_interval_t(t,k=14):
 s=F(1);one=F(1)
 for j in range(1,k+1):
  one*=-t*t/F((2*j-1)*(2*j))
  s+=one
 # alternating tail
 z=one*(-t*t)/F((2*k+1)*(2*k+2))
 return min(s,s+z),max(s,s+z)
ts=[]
for i in range(M//4+1):
 x=2*pi_l*i/M;y=2*pi_u*i/M
 a=cos_interval_t(y)[0];b=cos_interval_t(x)[1]
 if i==0:a=b=F(1)
 if i==M//4:a=b=F(0)
 r=round((a+b)*C/2)
 assert -C<=r<=C and F(r-1,C)<=a<=b<=F(r+1,C)
 ts.append(r)
T=[(ts[k] if k<=M//4 else -ts[M//2-k]) if k<=M//2 else (ts[M-k] if M-k<=M//4 else -ts[M//2-(M-k)]) for k in range(M)]
assert len(T)==M and T[0]==C and T[M//4]==0 and T[M//2]==-C
den=2*W*C**3
levels=[]
for m in (2048,4096,8192,16384):
 mz=m//8
 error=5*R*R*max(F(1,m*m),F(1,P*mz*mz))
 threshold=math.ceil(den*(F(-249,1000)+error+F(3,C)))
 levels.append((m,mz,threshold))
 print('level',m,mz,'error',str(error),'integer threshold',threshold)
with open(p/'data.txt','w') as f:
 print(M,C,W,R,P,len(orbits),len(levels),file=f);print(*T,file=f)
 for orb,w in zip(orbits,weights):print(*orb,w,file=f)
 for a in levels:print(*a,file=f)
(p/'weights.json').write_text(json.dumps({'p':P,'R':R,'denominator':W,'orbits':[list(o)+[w]for o,w in zip(orbits,weights)]},indent=2)+'\n')
