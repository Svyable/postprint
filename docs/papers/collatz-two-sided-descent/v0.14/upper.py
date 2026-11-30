"""Exact upper witness for the level-13, J=36 certificate family.
Uses ceiling coefficients; one rejecting lift per parent is sufficient.
Usage: python upper.py path/to/v0.6/growth_certificate.py
"""
import certificate as g
from fractions import Fraction
import hashlib, json, sys
import numpy as np


def verify_upper(weights,c,delta):
    w=[int(x) for x in weights]; M,J,D=g.M,g.J,g.D
    assert len(w)==2*M//3 and min(w)>0
    margin=None; checked=0; counts=[0,0,0]
    for r in range(1,M):
        if r%3==0:continue
        den=D*w[2*(r//3)+r%3-1]
        best=None; which=None
        for i in range(3):
            v=r+i*M; total=0
            for j in range(1,J+1):
                v=2*v%(3*M)
                if v%3==1 and v%9!=1:
                    y=(v-1)//3
                    total+=c[j]*w[2*(y//3)+y%3-1]
            if best is None or total<best:best,which=total,i
        gap=den-best
        assert gap*delta.denominator>=den*delta.numerator,(r,gap,den)
        margin=gap if margin is None else min(margin,gap)
        counts[which]+=1; checked+=1
    assert checked==2*M//3
    return dict(parent_rows=checked,lift_rows=3*checked,min_rejection_margin=margin,rejecting_lift_counts=counts,min_weight=min(w),max_weight=max(w),weight_sha256=hashlib.sha256(np.asarray(w,dtype='<u8').tobytes()).hexdigest())


def main(path):
    # Envelope for p in [7/8,219/250]=[0.875,0.876]:
    # j=1 coefficient grows with p; all j>=2 decrease.
    low,high=Fraction(7,8),Fraction(219,250)
    c0=g.coeffs(low);c1=g.coeffs(high)
    c=[0,c1[1]+1]+[x+1 for x in c0[2:]]
    w=g.initial(path);ix,js=g.edges(g.M,g.J)
    v=g.generate(w,c,ix,js)
    delta=Fraction(1,2000)
    return dict(exponent_interval=[str(low),str(high)],certified_deficit=str(delta),**verify_upper(v,c,delta))

if __name__=='__main__': print(json.dumps(main(sys.argv[1]),indent=2))
