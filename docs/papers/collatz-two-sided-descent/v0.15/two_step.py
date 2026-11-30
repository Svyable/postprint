"""Consistent two-step inverse certificate. Python/NumPy/Numba; run without -O."""
import base64, hashlib, importlib.util, json, struct, sys, zlib
from pathlib import Path
from fractions import Fraction
import numpy as np
from numba import njit, prange, set_num_threads
D=10**8; J=36; SCALE=10**6
SOURCE_SHA='5b19dab28b72b95175df1279af358456bb35b4fe13d2652ef0945d5898f8519d'

@njit(parallel=True)
def edges(M):
    ix=np.empty((2*M,J//3),np.int32)
    for i in prange(2*M):
        v=3*(i//2)+1+i%2; k=0
        for j in range(1,J+1):
            v=2*v%(3*M)
            if v%3==1 and v%9!=1:
                y=(v-1)//3; ix[i,k]=2*(y//3)+y%3-1; k+=1
    return ix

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

def class_coeffs(c):
    return np.array([[c[j] for j in range(1,J+1) if (pow(2,j,9)*r)%3==1 and (pow(2,j,9)*r)%9!=1] for r in (1,2,4,5,7,8)],dtype=np.int64)

@njit(parallel=True)
def sum_rows(w,ix,cc):
    out=np.empty(len(ix),np.int64)
    for i in prange(len(ix)):
        t=0
        for j in range(J//3):t+=w[ix[i,j]]*cc[i%6,j]
        out[i]=t//D
    return out

@njit(parallel=True)
def min_rows(w,n):
    out=np.empty(n,np.int64)
    for i in prange(n):
        b=w[i]
        for r in range(i+n,len(w),n):b=min(b,w[r])
        out[i]=b
    return out

def initial(path,M):
    raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA
    spec=importlib.util.spec_from_file_location('original',path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    assert mod.M==3**11 and mod.J==36
    w=np.array(struct.unpack('<118098I',zlib.decompress(base64.b85decode(mod.PACKED))),dtype=np.int64)
    assert M%mod.M==0
    return np.tile(w,M//mod.M)

def apply(w,ix1,ix2,cc,c):
    assert int(w.min())>0 and int(w.max())*sum(c)<2**63
    z=sum_rows(w,ix1,cc)
    assert int(z.min())>0 and int(z.max())*sum(c)<2**63
    return min_rows(sum_rows(z,ix2,cc),len(w))

@njit(parallel=True)
def direct_rows(M,w,c):
    out=np.empty(2*M,np.int64)
    for i in prange(2*M):
        x=3*(i//2)+1+i%2; total=0
        for j in range(1,J+1):
            x=2*x%(3*M)
            if x%3==1 and x%9!=1:
                y=(x-1)//3; total+=c[j]*w[2*(y//3)+y%3-1]
        out[i]=total//D
    return out

def verify(w,M,c):
    assert len(w)==2*M//3 and int(w.min())>0 and int(w.max())*sum(c)<2**63
    cc=np.array(c,dtype=np.int64); z=direct_rows(M,w,cc)
    assert int(z.min())>0 and int(z.max())*sum(c)<2**63
    rows=direct_rows(3*M,z,cc); gaps=rows.reshape(9,-1)-w
    lo,hi=-10**6,10**6
    assert int(np.max(np.abs(gaps)))*10**6<2**63 and int(w.max())*10**6<2**63
    while hi-lo>1:
        mid=(lo+hi)//2
        if np.all(gaps*10**6>=mid*w):lo=mid
        else:hi=mid
    def row(x,m,v):
        total=0
        for j in range(1,J+1):
            x=2*x%(3*m)
            if x%3==1 and x%9!=1:
                y=(x-1)//3;total+=c[j]*int(v[2*(y//3)+y%3-1])
        return total//D
    checks=0
    for m,v,out in ((M,w,z),(3*M,z,rows)):
        for i in range(0,len(out),max(1,len(out)//10000)):
            assert int(out[i])==row(3*(i//2)+1+i%2,m,v);checks+=1
    return dict(weights=len(w),first_rows=len(z),second_rows=len(rows),failures=int(np.sum(gaps<0)),min_margin=int(gaps.min()),relative_margin_lower=str(Fraction(lo,10**6)),min_weight=int(w.min()),max_weight=int(w.max()),python_sample_checks=checks,weight_sha256=hashlib.sha256(np.asarray(w,dtype='<u8').tobytes()).hexdigest())

def main(path,p,steps,m):
    set_num_threads(4)
    M=3**m; c=coeffs(p); cc=class_coeffs(c); w=initial(path,M)
    ix1=edges(M); ix2=edges(3*M)
    for i in range(steps):
        u=apply(w,ix1,ix2,cc,c)
        assert int(u.min())>0 and int(u.max())*SCALE<2**63
        if (i+1)%10==0:print('iteration',i+1,'relative',float(np.min((u-w)/w)),file=sys.stderr,flush=True)
        w=(u*SCALE)//int(u.min())
    u=apply(w,ix1,ix2,cc,c)
    print('final minimum relative',float(np.min((u-w)/w)),file=sys.stderr,flush=True)
    result=verify(w,M,c)
    assert int((u-w).min())==result['min_margin']
    return dict(exponent=str(p),level=m,cutoff=J,scale=D,iterations=steps,**result)

if __name__=='__main__':
    p=Fraction(int(sys.argv[2]),int(sys.argv[3])); steps=int(sys.argv[4]); m=int(sys.argv[5])
    print(json.dumps(main(sys.argv[1],p,steps,m),indent=2))
