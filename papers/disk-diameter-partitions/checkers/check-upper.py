#!/usr/bin/env python3
"""Integer/rational checks for two explicit eleven-plus-five disk constructions."""
from fractions import Fraction as Q
from math import factorial, isqrt

p0,p1=Q('3.14159265358979'),Q('3.14159265358980')
def atan_at(n,x): return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
x,y=Q(1,5),Q(1,239)
assert p0<16*atan_at(14,x)-4*atan_at(15,y)<16*atan_at(15,x)-4*atan_at(14,y)<p1

def series(n, t, shift):
    return sum((-1)**k*t**(2*k+shift)/factorial(2*k+shift) for k in range(n))

def trig0(a,sine):
    assert 0<=a<=90
    if a==90:
        v=Q(int(sine))
        return v,v
    lo,hi=a*p0/180,a*p1/180
    assert hi<=p0/2<2
    if sine: return series(12,lo,1),series(13,hi,1)
    return series(12,hi,0),series(13,lo,0)

def cos(a):
    a=abs(a)%360
    a=min(a,360-a)
    if a<=90: return trig0(a,False)
    l,u=trig0(180-a,False)
    return -u,-l

def sqrt(x):
    assert x>0
    S=10**30
    p=isqrt((x.numerator*S*S)//x.denominator)
    out=Q(p,S),Q(p+1,S)
    assert out[0]**2<=x<out[1]**2
    return out

def R(d,phase):
    assert 0<=phase<90
    c0,c1=cos(phase)
    s0,s1=trig0(phase,True)
    assert 0<=s0<=s1
    lo=(c0-sqrt(4*d*d-s0*s0)[1])/2
    hi=(c1-sqrt(4*d*d-s1*s1)[0])/2
    assert 0<lo<hi<Q(1,2)
    return lo,hi

def prod(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)

def sqdistance(p,q):
    ang_p,(a,b)=p; ang_q,(c,e)=q
    dotlo,dothi=prod(prod((a,b),(c,e)),cos(ang_p-ang_q))
    return a*a+c*c-2*dothi,b*b+e*e-2*dotlo

def construct(widths, offsets, radii, shift, d, ray_failure=False):
    a,b,c,e,f=map(Q,widths)
    h=360-2*(a+b+c+e+f)
    aa=[a,b,b,a,c,e,f,h,f,e,c]; theta=[Q(0)]
    assert len(aa)==11 and sum(aa)==360 and all(0<a<90 for a in aa)
    for v in aa: theta.append(theta[-1]+v)
    mu=[t+v/2 for t,v in zip(theta,aa)]
    assert all(trig0(v/2,True)[1]<d for v in aa)
    M=[(t,R(d,aa[i]/2)) for i,t in enumerate(mu)]
    rot=lambda i: (i+1)%11
    Qtip=[(t+aa[rot(i)]/2,R(d,(aa[i]+aa[rot(i)])/2)) for i,t in enumerate(mu)]

    u,v=map(Q,offsets)
    xx=[mu[0]+u,mu[3]-u,mu[5]+v,mu[7],mu[9]-v]
    ids=[0,3,5,7,9]
    ss=[]
    for i,x in zip(ids,xx):
        assert mu[i]-aa[(i-1)%11]/2 < x < mu[i]+aa[(i+1)%11]/2
        ss.append((x,R(d,aa[i]/2+abs(x-mu[i]))))
    edges=xx+[xx[0]+360]
    assert all(0<edges[j+1]-edges[j]<180 for j in range(5))
    p,q,r=map(Q,radii)
    shift=Q(shift)
    ar=[(x,(z,z)) for x,z in zip([xx[0],xx[1],xx[2]+shift,xx[3],xx[4]-shift],[p,p,q,r,q])]
    assert all(0<z<=d/2 and z<Q(1,2)-d for z in (p,q,r))

    U=[(ang+k*360,rad) for k in (0,1) for ang,rad in M+Qtip]
    count=[]; low_margin=[]
    for j in range(5):
        lo,hi=edges[j:j+2]
        V=[pt for pt in U if lo<pt[0]<hi]
        V+=[ss[j],(hi,ss[(j+1)%5][1])]
        V.sort()
        assert all(lo<=angle<=hi for angle,_ in V)
        assert all(0<t[0]-s[0]<180 for s,t in zip(V,V[1:]))
        tip_count=sum(any((x-ang)%360==0 and rad==s for ang,s in Qtip) for x,rad in V)
        assert tip_count==[3,2,2,2,2][j]
        V+=ar if j==0 else [ar[j],ar[(j+1)%5]]
        gaps=[d*d-sqdistance(x,y)[1] for i,x in enumerate(V) for y in V[:i]]
        assert min(gaps)>0
        count.append(len(gaps)); low_margin.append(min(gaps))
    if ray_failure:
        # The anchor of sectors 1 and 2 has to be in the central piece as well.
        # On its old ray, one relevant tip forces r<c0 and the other forces r>c0.
        c0=Q('.022')
        x=xx[2]
        q0,q4=Qtip[0],Qtip[4]
        assert prod(q0[1],cos(x-q0[0]))[1]<0
        assert prod(q4[1],cos(x-q4[0]))[0]>c0
        assert sqdistance((x,(c0,c0)),q0)[0]>d*d
        assert sqdistance((x,(c0,c0)),q4)[0]>d*d
    print(str(d), 'PASS; pair counts', count, 'strict squared margins',
          [float(v) for v in low_margin], 'ray obstruction exact:',ray_failure)

construct(('31.63','30.61','34.47','34.23','32.32'),
          ('10.54','-8.41'), ('.06361','.02628','.01541'), '-18.42',Q('.29635'),True)
construct(('32.33510','30.13580','34.48245','33.20519','33.30545'),
          ('11.48399','-10.45129'),('.0437325','.0174897','.0144935'),'0',Q('.2964'))
