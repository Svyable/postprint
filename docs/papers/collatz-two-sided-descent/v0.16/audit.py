"""Collective stopped-tree overlap audit using the pinned v0.6 one-step weights.
The proofs in v0.16 use the v0.15 two-step certificate; this small exact
replay tests the same congestion argument at macro length one.
"""
import base64, hashlib, importlib.util, json, struct, sys, zlib
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

SOURCE_SHA='5b19dab28b72b95175df1279af358456bb35b4fe13d2652ef0945d5898f8519d'

def S(n):
    z=3*n+1
    return z//(z&-z)

def load(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==SOURCE_SHA
    spec=importlib.util.spec_from_file_location('cert',path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    assert (m.A,m.B,m.J,m.D)==(17,20,36,10**12)
    weights=struct.unpack('<118098I',zlib.decompress(base64.b85decode(m.PACKED)))
    w=dict(zip((r for r in range(m.M) if r%3),weights));c=[]
    for j in range(1,m.J+1):
        lo,hi=0,2*m.D
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**20*2**(17*j)<=m.D**20*3**17:lo=mid
            else:hi=mid
        assert lo**20*2**(17*j)<=m.D**20*3**17<(lo+1)**20*2**(17*j)
        c.append(lo)
    count=0
    for x in range(1,3*m.M):
        if not x%3:continue
        v=x;total=0
        for coeff in c:
            v=2*v%(3*m.M)
            if v%3==1 and v%9!=1:total+=coeff*w[(v-1)//3]
        assert 200000*total>=200001*m.D*w[x%m.M]
        count+=1
    return m.M,c,w,count

def root(t):
    j=next(j for j in range(1,7) if ((1<<j)*t-1)%3==0 and ((1<<j)*t-1)%9!=0)
    r=((1<<j)*t-1)//3
    if r==1:r=((1<<(j+6))*t-1)//3
    assert 1<r<=Fraction(2**12,3)*t and S(r)==t
    x=r
    for _ in range(200):
        if x==1:break
        x=S(x)
    assert x==1 # the finite tested root is nonperiodic
    return r

def tree(t,R,M,c,w):
    r=root(t);assert r<=R
    stack=[(r,0,Fraction(1))];seen={r};leaves={};edges=0
    while stack:
        x,d,mass=stack.pop()
        if x>R:
            z=x
            for _ in range(d+1):z=S(z)
            assert z==t
            assert 3*x<=2**36*R
            leaves[x]=(d,mass);continue
        children=[]
        for j,co in enumerate(c,1):
            v=(1<<j)*x-1
            if v%3==0 and v%9!=0:
                y=v//3;assert y not in seen and S(y)==x
                seen.add(y);edges+=1
                children.append((y,co*w[y%M]))
        den=sum(q for _,q in children)
        for y,q in children:stack.append((y,d+1,mass*Fraction(q,den)))
    assert sum((m for _,m in leaves.values()),Fraction(0))==1
    return leaves,edges

def floor_weight(t):
    # Downward rational approximation to t^(-17/20).
    D=10**6;lo,hi=0,D+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**20*t**17<=D**20:lo=mid
        else:hi=mid
    return Fraction(lo,D)

def group(R,targets,M,c,w):
    lam=Fraction(200001,200000); B=Fraction(2**12,3)
    # Per-leaf bound retaining the actually used depths, before geometric sum.
    C=Fraction(max(w.values()),min(w.values()))*B
    load=defaultdict(Fraction);depths=defaultdict(set);edges=occurrences=0
    for t in targets:
        leaves,e=tree(t,R,M,c,w);edges+=e
        for y,(d,mass) in leaves.items():
            assert d not in depths[y] # t=S^(d+1)(y), unique per depth
            depths[y].add(d);load[y]+=floor_weight(t)*mass;occurrences+=1
    assert sum(load.values())==sum(map(floor_weight,targets))
    for y,mass in load.items():
        env=C*sum((lam**(-d) for d in depths[y]),Fraction(0))
        a=mass/env
        assert a.numerator**20*y**17<=a.denominator**20
    return dict(R=R,targets=len(targets),edges=edges,leaf_occurrences=occurrences,distinct_leaves=len(load),overlap_leaves=sum(len(d)>1 for d in depths.values()),max_multiplicity=max(map(len,depths.values())))

def audit(path):
    M,c,w,count=load(path)
    targets=[1,5,7,11,13,17,19,23,25,29,31,35,37,41,43,47]
    rows=[group(R,targets,M,c,w) for R in (512,1024,2048)]
    # Exact strict geometric-ratio reserve at the latest exponent P=175301/200000.
    assert 9*(50013*99999)**200000>=2**72*(50000*100000)**200000
    return dict(old_certificate_rows=count,old_slack='1/200000',latest_geometric_ratio_upper='99999/100000',groups=rows)

if __name__=='__main__':print(json.dumps(audit(sys.argv[1]),indent=2))
