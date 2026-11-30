"""PP-0008: exact level-13 growth/depth certificates. Python 3, numpy, numba.
Usage: python certificate.py path/to/v0.6/growth_certificate.py
Run without -O. Numba uses signed int64; explicit guards and a separate
arbitrary-precision verifier protect the exact certificate.
"""
import base64, hashlib, importlib.util, json, struct, sys, zlib
from pathlib import Path
from fractions import Fraction
import numpy as np
from numba import njit

M=3**13
J=36
D=10**9
SCALE=10**6
STEPS=100
SOURCE_SHA='5b19dab28b72b95175df1279af358456bb35b4fe13d2652ef0945d5898f8519d'

@njit
def edges(M,J):
    # row i is unit residue 3*(i//2)+1+i%2 modulo 3M
    n=2*M
    out=np.full((n,J//3+1),-1,np.int32)
    js=np.zeros_like(out,dtype=np.int8)
    for i in range(n):
        v=3*(i//2)+1+i%2; k=0
        for j in range(1,J+1):
            v=2*v%(3*M)
            if v%3==1 and v%9!=1:
                y=(v-1)//3
                assert k<out.shape[1]
                out[i,k]=2*(y//3)+y%3-1
                js[i,k]=j; k+=1
        assert k==J//3
    return out,js

@njit
def step(w,c,ix,js):
    n=len(w); out=np.empty(n,np.int64)
    for i in range(n):
        best=9223372036854775807
        for r in range(i,len(ix),n):
            total=0
            for k in range(ix.shape[1]):
                y=ix[r,k]
                if y<0: break
                total+=w[y]*c[js[r,k]]
            best=min(best,total)
        out[i]=best//D
    return out


def coeffs(p):
    a,b=p.numerator,p.denominator; rhs=D**b*3**a; out=[0]
    for j in range(1,J+1):
        lo,hi=0,2*D
        while hi-lo>1:
            x=(lo+hi)//2
            if x**b*2**(j*a)<=rhs:lo=x
            else:hi=x
        assert lo**b*2**(j*a)<=rhs<(lo+1)**b*2**(j*a)
        out.append(lo)
    return out


def initial(path):
    raw=Path(path).read_bytes(); assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA
    spec=importlib.util.spec_from_file_location('original',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    assert mod.M==3**11 and mod.J==36
    w=np.array(struct.unpack('<118098I',zlib.decompress(base64.b85decode(mod.PACKED))),dtype=np.int64)
    return np.tile(w,M//mod.M)


def generate(w,c,ix,js):
    w=w.copy(); cc=np.array(c,dtype=np.int64)
    for _ in range(STEPS):
        assert int(w.max())*sum(c)<2**63
        u=step(w,cc,ix,js)
        assert int(u.min())>0 and int(u.max())*SCALE<2**63
        w=(u*SCALE)//int(u.min())
    return w


def verify(w,c,slack):
    # independent direct residue loop, Python integers; no reliance on Numba
    w=[int(x) for x in w]; assert len(w)==2*M//3 and min(w)>0
    assert len(c)==J+1
    row_count=0; margin=None; worst_num,worst_den=1,1
    for x in range(1,3*M):
        if x%3==0:continue
        r=x%M; v=x; total=0
        for j in range(1,J+1):
            v=2*v%(3*M)
            if v%3==1 and v%9!=1:
                y=(v-1)//3
                total+=c[j]*w[2*(y//3)+y%3-1]
        den=D*w[2*(r//3)+r%3-1]; gap=total-den
        assert gap*slack.denominator>=den*slack.numerator, (x,gap,den)
        if gap*worst_den<worst_num*den:worst_num,worst_den=gap,den
        margin=gap if margin is None else min(margin,gap); row_count+=1
    assert row_count==2*M
    return dict(rows=row_count,weights=len(w),min_weight=min(w),max_weight=max(w),min_margin=margin,relative_margin=str(Fraction(worst_num,worst_den)),weight_sha256=hashlib.sha256(np.asarray(w,dtype='<u8').tobytes()).hexdigest())


def main(path):
    w=initial(path); ix,js=edges(M,J); rows=[]
    for p,slack in [(Fraction(109,125),Fraction(1,4000)),(Fraction(87,100),Fraction(3,2000))]:
        c=coeffs(p); new=generate(w,c,ix,js)
        report=verify(new,c,slack)
        row=dict(exponent=str(p),certified_surplus=str(slack),**report)
        print(json.dumps(row),file=sys.stderr,flush=True)
        rows.append(row)
    return dict(modulus=M,cutoff=J,scale=D,iterations=STEPS,rows=rows)

if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]),indent=2))
