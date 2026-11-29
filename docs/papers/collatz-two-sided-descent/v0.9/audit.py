"""Stage VII: exact affine block bounds and directed closure checks."""
from collections import deque
from fractions import Fraction
from math import gcd
import json


def T(n):
    return (3*n+1)//2 if n&1 else n//2


def trace(n,L):
    out=[(n,0,0)]; s=c=0
    for a in range(L):
        if n&1: s+=1; c=3*c+2**a
        n=T(n); out.append((n,s,c))
    return out


def ceildiv(a,b):
    return -(-a//b)


def parameters(L):
    best=(0,1); N=1
    for a in range(L+1):
        for b in range(L-a+1):
            for s in range(a+1):
                P=2**b*3**s; Ca=2**(a-s)*(3**s-2**s)
                for t in range(b+1):
                    Q=2**a*3**t
                    if P<Q:
                        if P*best[1]>best[0]*Q: best=P,Q
                        N=max(N,ceildiv(2*2**b*Ca,Q-P))
                    elif P>Q:
                        Cb=2**(b-t)*(3**t-2**t)
                        N=max(N,ceildiv(2**a*Cb,P-Q))
    rho=Fraction(*best); q=(1+rho)/2
    R=1; z=q
    while 2*z>1: R+=1; z*=q
    assert 2*q**R<=1<2*q**(R-1)
    return rho,q,N,R


def bfs_smaller(n,L):
    seen={n}; queue=deque([(n,0)])
    while queue:
        x,h=queue.popleft()
        if h==L:continue
        adj=[T(x),2*x]
        if x%3==2: adj.append((2*x-1)//3)
        for k in adj:
            if k not in seen:seen.add(k);queue.append((k,h+1))
    return {k for k in seen if k<n}


def endpoint_census(X,L,H):
    I={}; good=set()
    for n in range(1,X+1):
        xs=trace(n,L)
        if n in H or any(a+I.get(y,L+1)<=L for a,(y,_,_) in enumerate(xs)):
            good.add(n)
            for b,(y,_,_) in enumerate(xs):
                if I.get(y,L+1)<=b:break
                I[y]=b
    return good


def block_test(Y,L,q,R,H):
    earlier=endpoint_census(Y,L,H)
    edges={n:bfs_smaller(n,L) for n in range(Y+1,2*Y+1)}
    classifications=0; sync=0; contraction=0; pairs=0
    for n,ks in edges.items():
        nt=trace(n,L)
        for k in ks:
            if k<=Y: continue
            kt=trace(k,L); pairs+=1; found=False
            for a,(y,s,c) in enumerate(nt):
                for b,(z,t,d) in enumerate(kt[:L-a+1]):
                    if y!=z:continue
                    found=True; classifications+=1
                    assert c<=2**(a-s)*(3**s-2**s)
                    assert d<=2**(b-t)*(3**t-2**t)
                    P=2**b*3**s;Q=2**a*3**t
                    assert Q*k==P*n+2**b*c-2**a*d
                    assert P<=Q
                    if P==Q:
                        assert a==b and s==t;sync+=1
                    else:
                        assert k<=q*n;contraction+=1
            assert found
    good=set(earlier); rounds=0; sizes=[]
    for _ in range(2*R):
        add={n for n,ks in edges.items() if n not in good and ks&good}
        if not add:break
        good.update(add); rounds+=1; sizes.append(len(add))
    assert all(not (ks&good) or n in good for n,ks in edges.items())
    assert good==endpoint_census(2*Y,L,H)
    return dict(L=L,Y=Y,certified_in_block=len(good)-len(earlier),rounds=rounds,round_sizes=sizes,internal_edges=pairs,meeting_classifications=classifications,synchronized=sync,contracting=contraction)


def compose(r,s):
    # r=(n,k,P,Q), s=(k',z,P',Q'); all increments positive.
    n,k,P,Q=r; h,z,A,B=s
    g=gcd(Q,A); d=h-k
    if d%g:return None
    U,V=Q//g,A//g
    u=(d//g*pow(U,-1,V))%V if V>1 else 0
    v=(U*u-d//g)//V
    j=max(0,ceildiv(-v,U));u+=V*j;v+=U*j
    return n+P*u,z+B*v,P*V,B*U


def composition_test():
    rays=[(n,k,P,Q) for n in (1,3,7) for k in (1,4,8) for P in (1,2,3) for Q in (1,2,3)]
    checks=0; nonempty=0
    for r in rays:
        for s in rays:
            c=compose(r,s)
            n,k,P,Q=r; h,z,A,B=s
            expect={(n+P*u,z+B*v) for u in range(0,1+(64-n)//P) for v in range(0,1+(k+Q*u-h)//A) if k+Q*u==h+A*v}
            actual=set() if c is None else {(c[0]+c[2]*i,c[1]+c[3]*i) for i in range(0,1+(64-c[0])//c[2])}
            assert expect==actual
            checks+=1; nonempty+=bool(actual)
    return dict(ray_composition_checks=checks,nonempty_clipped_compositions=nonempty)


def audit():
    H=set(range(1,33));assert all(any(y==1 for y,_,_ in trace(n,200)) for n in H)
    table=[];blocks=[]
    for L in (1,2,3,4,5,6,8,10,12,16,20,32,64,128):
        rho,q,N,R=parameters(L)
        table.append(dict(L=L,rho=str(rho),q=str(q),cutoff=N,block_round_bound=2*R))
        if L<=12:
            Y=max(N,32)
            blocks.append(block_test(Y,L,q,R,H))
    # First failure for interval anchors is exactly the least local minimum.
    frontier=[]
    for L in range(128,136):
        good=endpoint_census(35655,L,H)
        first=next((n for n in range(33,35656) if n not in good),None)
        frontier.append(dict(L=L,first_unverified=first,unverified=35655-len(good)))
        if first is None:break
    return dict(parameters=table,blocks=blocks,**composition_test(),frontier=frontier)


if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
