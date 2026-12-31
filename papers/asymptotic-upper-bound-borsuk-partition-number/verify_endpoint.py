"""Exact rational endpoint check for Theorem 1 (classical unrestricted Borsuk).
Derived verbatim from the frozen, independently checked endpoint certificate.
Python 3 standard library only. Floating-point conversion is for printed diagnostics only.
"""
from fractions import Fraction as F
offset=F('.3386')
def joint(data, pairs):
    C,b1,r1,s,g,z,t,d0,f,q1,ga,v,b2,r2,q2,lm,eta,de,zz,lam=map(F,data.split())
    endpoints=[(F(B),F(C0) if C0 else C,F(tol)) for B,C0,tol in pairs]
    R=(1-eta)/(2*eta)
    assert eta>t and lm>0 and 0<eta<1 and 2*R<z*z and z*z+2*R<2*z
    d,w=2*d0/(1+d0*d0),(1-d0*d0)/(1+d0*d0)
    p=1-t*t
    be=b1+b2
    beta=[b1,b2]
    ev=[(F(1),F(0)),(F(0),F(1)),(r1,q1),(r2,q2)]
    Uev=[(-d*x+w*y,w*x+d*y) for x,y in ev]
    assert 0<s<g<1 and 0<z<1 and 0<t<1 and 0<d<w<1 and d*d+w*w==1
    assert g*g<w and w*w>d and min(beta)>=0 and C+t>(1+z)**2 and 0<f<1
    assert p+z*z-z*z/p-2*R*(1-p)>F('.001') and t*w**4>=2*d*d+t*d**4
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    assert all(dot(x,x)<=1 for x in ev)
    assert all(x*x<w for P in ev[2:]+Uev[2:] for x in P)
    assert r1>g and b1*r1**2>s*(1+t)
    assert Uev[2][1]>g*w and b1*Uev[2][1]**2>s*w*w
    k=2*ga-4*ga*ga
    u=1/(2-4*ga)
    V=6*ga*ga+k*(u-1)**2
    D,E=2*V*v-k*u*u,V*v*v
    assert min(k,u-1,D,E)>0
    q=(s/g)**2
    c0=g*g*(q+q*q/2+q**3/(3*(1-q)))

    bonuses=[]
    def Q(j):
        a=([F(1),-lm]+[-b for b in beta] if j==1 else [-s*g**(j-2),lm*s*g**(j-2)]+beta)
        def pair(x,y,ux):
            return (dot(x,y)**j+t*dot(ux,y)**j)/p
        V=sum(x*y*pair(v,u,uv) for x,v,uv in zip(a,ev,Uev)
                 for y,u in zip(a,ev))
        M,N=[sum(y*(u[i]**j+t*uu[i]**j) for y,u,uu in zip(a,ev,Uev))/p for i in [0,1]]
        X=(1+t*(-d)**j)/p+2*R/z**2
        Y=(1+t*d**j)/p-1
        Z=t*w**j/p+1/z
        assert Z*Z-X*Y>0
        det=Z*Z-X*Y
        val=V+(Y*M*M+X*N*N-2*Z*M*N)/det
        if j==1:return val
        # In the row with 1 G and j-1 H indices, remove the sqrt(j) factor.
        m=-t*d*w**(j-1)/p
        n=t*w*d**(j-1)/p
        K=(1+t*((j-1)*w*w*d**(j-2)-d**j))/p+j*(Y*m*m+X*n*n-2*Z*m*n)/det
        assert 0<K<(1/zz if j==2 else F('2.85'))
        if j%2:return F(0)
        r=sum(b*(v[0]*v[1]**(j-1)+t*uv[0]*uv[1]**(j-1))
             for b,v,uv in zip(a,ev,Uev))/p+(Y*M*m+X*N*n-Z*(M*n+N*m))/det
        x=de if j==2 else F(0)
        if j==2:
            f0=1+lam*(1-v)
            mult=1/(1-zz*K)
            x1=2*de*r
            x2=de*de*K
            phi=x1*f0+x2*f0*f0
            alpha=phi-v*lam*(x1+2*x2*f0)
            beta0=phi*v-v*alpha
            gamma=x2*lam*lam-lam*(x1+2*x2*f0)
            bonuses.append((2*mult*(alpha-x1-x2),mult*beta0,mult*gamma))
            assert K>1/p and 0<=lam<=F('0.5')
        val+=j*(zz*r*r+2*r*x+x*x*K)/(1-zz*K)
        return val+de*de*s*s*g**(2*j-4)*Ko/(1-zz*Ko)
    Ko=F('2.85')
    J=48
    assert (z*z+2*R)*t*d**J<F('.001') and 0<zz<1/Ko<p and de>0 and (J+1)*w<=J
    M,N=[(lm*s*g**(J-2)*(ev[1][i]**J+t*Uev[1][i]**J)+sum(b*(u[i]**J+t*uu[i]**J) for b,u,uu in zip(beta,ev[2:],Uev[2:])))
            /(p*w**(J//2)) for i in [0,1]]
    terms=[s*g**(J-2),lm*s*g**(J-2)]+beta
    boundV=sum(x*y*(dot(v,u)**J+t*dot(uv,u)**J)/p for x,v,uv in zip(terms,ev,Uev)
               for y,u in zip(terms,ev))
    x=1+t*d**J+2*p*R/z**2
    y=1-p+t*d**J
    zz1=t*w**J+p/z
    m=t*d*w**(J-1)/p
    n=t*w*d**(J-1)/p
    Ktail=(1+t*(J-1)*w*w*d**(J-2))/p+J*z*(y*m*m+x*n*n+2*zz1*m*n)/(2*t*w**J)
    Qtail=boundV+z*(y*M*M+x*N*N)/(2*t)
    tail=Qtail/(1-zz*Ktail)+de*de*s*s*g**(2*J-4)*Ko/(1-zz*Ko)

    assert 0<Ktail<F('2.275') and Qtail<F('.038') and tail<F('.104') and tail<F('.049418') and (J+2)*g**4<J
    print('Tail bound for Q_j',float(tail),'for all j >=',J,'even')
    for j in range(3,J,2):Q(j)
    for B,C,tol in endpoints:
        a0=1+lm*(1+z)
        b0=1-a0-lm*R
        N0=((C+t)*B-(1+eta)*z)
        gap=C+t-(1+eta*z*z+eta*R*R+(1+eta)*z)
        h2=de*de/zz
        H=N0/(2*a0)
        for i in range(8):
            H=N0/(2*a0-H*h2*(2+z))
        Hu=H+F('1e-10')
        assert H*(2*a0-H*h2*(2+z))<=N0<=Hu*(2*a0-Hu*h2*(2+z))

        assert 0<H<Hu and 2*a0-2*Hu*h2*(2+z)>0 and b0<0
        A=Hu*Hu/(gap+2*Hu*b0+H*H*h2*(1+z+R)-(2*Hu*lm-H*H*h2)**2/(4*eta))
        assert A>0 and 2*lm>Hu*h2
        M0=1+A*(Q(1)+be*be/C)
        Mt=(B+offset)*(1-f)
        def coeff(j):
            return ((s*s+j*Mt*c0)*g**(2*j-4)+A*((Q(j) if j<J else tail)-be*be/C))
        d1=coeff(2)
        a1,a2,a3=bonuses[-1]
        d1+=A*a1
        M0+=A*a2
        gg=A*a3
        pp=d1/2-2*v*gg+F(2,3)*gg
        qq=coeff(4)/4+F(2,3)*gg
        assert min(gg,pp,-qq,-pp-F(3,2)*qq)>=0
        print('LP slacks',*[float(z) for z in (gg,pp,-qq,-pp-F(3,2)*qq)])
        assert max(coeff(j) for j in range(6,J+1,2))<0
        e=F(2,3)*pp+gg*v*v
        margin=Mt*(1+f+f*f/2+f**3/3)-M0-e
        print('B',B,'Q_1',float(Q(1)),'d_1,d_2',float(d1),float(coeff(4)),
              'margin',float(margin))
        assert margin>tol


joint("""4.433430 .660471 .828233 .122587 .724391 .696465 .665523 .108369 .012533
         -.065133 .378660 .666658 .106606 .904474 .426432 .026130 .974869 .026918 .265130 .499918""",
      [('1',None,'.000001')])

assert 1+offset < F("1.156979")**2
print("All exact rational endpoint checks PASS; bound sqrt(1.3386) < 1.156979")
