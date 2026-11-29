"""Exact strict-margin replay and finite stopped-tree checks for PP-0008 v0.13.
Requires the pinned v0.6 source and NumPy. No floating point in checks.
"""
from pathlib import Path
from fractions import Fraction
from collections import deque
import hashlib, importlib.util, json, sys

OLD_SHA = '83af3d14a2478830d7d87da8ed0fc09daa3725f9'

def load_module(path):
    raw=path.read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==OLD_SHA
    spec=importlib.util.spec_from_file_location('certificate12',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def S(x):
    y=3*x+1
    return y//(y&-y)

def verify_margin(M, coefficients, weights, D):
    w=dict(zip((r for r in range(M) if r%3),weights))
    minimum=None; rel_num,rel_den=1,1; count=0
    for x in range(1,3*M):
        if x%3==0:continue
        v=x; total=0
        for c in coefficients:
            v=2*v%(3*M)
            if v%3==1 and v%9!=1:total+=c*w[(v-1)//3]
        den=D*w[x%M]; margin=total-den
        assert margin*10**6>=3*den
        if margin*rel_den<rel_num*den:rel_num,rel_den=margin,den
        minimum=margin if minimum is None else min(minimum,margin)
        count+=1
    return w,dict(rows=count,min_margin=minimum,relative_margin_num=rel_num,relative_margin_den=rel_den)

def stopped_tree(r,R,M,c,w):
    assert 1<r<=R and r%2 and r%3
    # The tested roots are explicitly in the basin of 1, but not 1.
    x=r
    for _ in range(200):
        if x==1:break
        x=S(x)
    assert x==1
    seen={r}; layer=[(r,Fraction(1))]; leaves=0; mass=Fraction(0); d=0
    shallow=None; edge_checks=0
    while layer:
        nxt=[]; d+=1
        for x,prob in layer:
            ch=[]
            for j,coeff in enumerate(c,1):
                v=(1<<j)*x-1
                if v%3==0 and v%9!=0:
                    y=v//3; assert y not in seen and S(y)==x and y<=((1<<len(c))*R)//3
                    seen.add(y); ch.append((y,coeff*w[y%M]));edge_checks+=1
            total=sum(q for _,q in ch);assert total*10**6>=1000003*10**9*w[x%M]
            for y,q in ch:
                pm=prob*Fraction(q,total)
                if y>R:leaves+=1;mass+=pm
                else:nxt.append((y,pm))
        assert mass+sum((pm for _,pm in nxt),Fraction(0))==1
        if shallow is None and mass>=Fraction(1,2):
            # Exact check of the half-mass lower bound on the leaf count.
            assert (2*leaves*max(w.values()))**1000*r**863>=w[r%M]**1000*R**863
            shallow=dict(depth=d,leaves=leaves)
        layer=nxt
    assert mass==1 and shallow is not None
    return dict(root=r,R=R,depth=d,leaves=leaves,vertices=len(seen),half_mass=shallow,edge_checks=edge_checks)

def small_distance(n,K,L,index):
    best=L+1
    for a in range(L+1):
        best=min(best,a+index.get(n,L+1))
        n=S(n)
    return min(best,L+1)

def distance_checks():
    # Direct forward-prefix meeting index to a fixed small odd set.
    comparisons=0; rows=[]
    for K in (1,3,9,31):
        L=16; index={}
        for k in range(1,K+1,2):
            y=k
            for b in range(L+1):
                index[y]=min(b,index.get(y,L+1));y=S(y)
        ds={n:small_distance(n,K,L,index) for n in range(1,4096,2)}
        for n,d in ds.items():
            y=S(n); dy=small_distance(y,K,L,index)
            assert abs(d-dy)<=1
            comparisons+=1
        rows.append(dict(K=K,budget=L,origins=len(ds),unreached=sum(v>L for v in ds.values())))
    return rows,comparisons

def audit(oldpath,original):
    old=load_module(oldpath); M,J,initial=old.load(original)
    c=old.coefficients(J); weights=old.reweight(M,c,initial)
    w,margin=verify_margin(M,c,weights,old.D)
    import struct
    sha=hashlib.sha256(struct.pack('<'+'Q'*len(weights),*weights)).hexdigest()
    assert sha=='0a3ddd09edfc91b9d873be2c694b2cc3954f05d52134ee677f91603d8724e940'
    assert 1000*max(weights)<=2100*137*min(weights)
    assert 333334*3>=10**6
    trees=[stopped_tree(r,R,M,c,w) for r in (5,7,11,13,17,19,23,25) for R in (64,256,1024)]
    ds,comparisons=distance_checks()
    return dict(exponent='863/1000',weight_sha256=sha,**margin,slack='3/1000000',tree_checks=len(trees),tree_edges=sum(x['edge_checks'] for x in trees),trees=trees,small_set_distance_checks=comparisons,distances=ds)

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    old=Path(sys.argv[1]) if len(sys.argv)>1 else base/'../v0.12/certificate.py'
    original=Path(sys.argv[2]) if len(sys.argv)>2 else base/'../v0.6/growth_certificate.py'
    print(json.dumps(audit(old,original),indent=2))
