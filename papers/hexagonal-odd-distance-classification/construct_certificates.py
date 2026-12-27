#!/usr/bin/env python3
"""Optional construction of the certificate (SciPy numerical discovery).
The supplied exact standard-library verifier is the mathematical check.
No computation of a chromatic number relies on floating point evidence.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
from verify_palettes import representatives,problem,EXCEPTION,exclude_matrices,dual_ok,rigidity

def encode(y,z):
    def sparse(v):
        return [[i,str(q)]for i,x in enumerate(v)if (q:=F(float(x)).limit_denominator(100000))]
    return [sparse(y),sparse(z)]

def exclude(rows,E):
    A,b,eq,c=exclude_matrices(rows,E)
    m=len(A);n=len(c);s=len(E)
    a=np.asarray(A,dtype=float);ee=np.asarray(eq,dtype=float)
    # Construct a dual certificate directly, even when the primal is infeasible.
    # Variables are -y, z+, z-, all nonnegative.
    M=np.vstack((np.column_stack((-a.T,ee.T,-ee.T)),np.r_[b,-np.ones(s),np.ones(s)]))
    R=np.r_[c,0]
    r=linprog(np.ones(m+2*s),A_ub=M,b_ub=R,bounds=(0,None),method='highs')
    assert r.success,r.message
    cert=encode(-r.x[:m],r.x[m:m+s]-r.x[m+s:])
    dual_ok(A,b,eq,c,cert,0)
    return cert

def generate():
    data=[];n0=n1=nc=0
    for tr in representatives():
        rows,E,bins,rects=problem(tr)
        e={'support':tr}
        if tr not in EXCEPTION:
            e['exclude']=exclude(rows,E);n0+=1
        else:
            n1+=1;out=[];rr=[]
            for j,row in enumerate(rows):
                r=linprog(row,A_ub=rows,b_ub=[2]*len(rows),A_eq=E,b_eq=[1]*3,bounds=(0,None),method='highs')
                assert r.success
                if r.fun>=2-1e-8:
                    cert=encode(r.ineqlin.marginals,r.eqlin.marginals)
                    dual_ok(rows,[2]*len(rows),E,row,cert,2)
                    out.append([j,cert]);rr.extend(rects[j]);nc+=1
            e['saturate']=out;rigidity(bins,set(rr))
        data.append(e)
    print(n0,n1,nc)
    Path(__file__).with_name('palette_certificates.json').write_text(json.dumps({'format':'hexagonal-palette-rational-dual-v1','cases':data},separators=(',',':'))+'\n')
if __name__=='__main__':generate()

