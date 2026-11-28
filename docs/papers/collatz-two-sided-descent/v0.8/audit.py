"""Exact forward-meeting index for optimal anchored Collatz descent."""
from collections import deque
import json

def T(n):
    return (3*n+1)//2 if n&1 else n//2

def advance(n,t):
    for _ in range(t): n=T(n)
    return n

def census(N,L,H,cutoffs):
    index={}; ok=bytearray(N+1); count=0; rows=[]; writes=stops=queries=witnesses=0
    for n in range(1,N+1):
        y=n; certified=n in H
        if not certified:
            for a in range(L+1):
                queries+=1
                hit=index.get(y)
                if hit is not None and a+hit[0]<=L:
                    b,k=hit
                    assert k<n and ok[k] and advance(n,a)==advance(k,b)
                    witnesses+=1; certified=True; break
                y=T(y)
        if certified:
            ok[n]=1;count+=1;y=n
            for b in range(L+1):
                old=index.get(y)
                if old is not None and old[0]<=b:
                    stops+=1;break
                index[y]=(b,n);writes+=1;y=T(y)
        if n in cutoffs:
            rows.append(dict(X=n,L=L,unverified=n-count,endpoint_count=len(index),writes=writes,dominance_stops=stops,queries=queries,witnesses=witnesses))
    return ok,rows,index

def bfs_oracle(N,L,H):
    ok=bytearray(N+1)
    for n in range(1,N+1):
        if n in H: ok[n]=1;continue
        seen={n};q=deque([(n,0)])
        while q:
            x,a=q.popleft()
            if x<n and ok[x]: ok[n]=1;break
            if a==L:continue
            nbr=[T(x),2*x]
            if x%3==2:nbr.append((2*x-1)//3)
            for z in nbr:
                if z not in seen:seen.add(z);q.append((z,a+1))
    return ok

def naive_index(ok,L):
    d={}
    for n in range(1,len(ok)):
        if not ok[n]:continue
        y=n
        for b in range(L+1):
            if y not in d or d[y]>b:d[y]=b
            y=T(y)
    return d

def audit():
    H=set(range(1,33));assert all(1 in {advance(n,a) for a in range(200)} for n in H)
    cross=projection=0
    for anchors in ({1},H,{1,7,27,31}):
        for L in (0,1,4,8,12,16):
            ok,_,d=census(300,L,anchors,())
            assert ok==bfs_oracle(300,L,anchors);cross+=300
            ref=naive_index(ok,L);assert {y:b for y,(b,k) in d.items()}==ref;projection+=len(ref)
    N=100000; cutoffs=(1000,5000,20000,100000); rows=[]; last=None; monotone=0
    for L in (0,4,8,12,16,20,24,28,32,40,48,60):
        ok,r,d=census(N,L,H,cutoffs)
        if last is not None:
            assert all(not a or b for a,b in zip(last,ok));monotone+=N
        last=ok;rows+=r
        del d
    for L,expected in ((0,19968),(4,12478),(8,3697),(12,2498),(16,1543)):
        assert next(r['unverified'] for r in rows if r['L']==L and r['X']==20000)==expected
    return dict(N=N,anchors=sorted(H),bfs_checks=cross,index_projection_checks=projection,monotonicity_checks=monotone,v07_census_checks=5,rows=rows)



def parity_classes(a):
    rows=[]
    for r in range(1,(1<<a)+1):
        x=r;s=0
        for _ in range(a):
            s+=x&1;x=T(x)
        rows.append((r,x,s))
    return rows

def pair_rays(a,b):
    # Each ray is (first positive n,k, increments n,k).
    for r,A,s in parity_classes(a):
        for z,B,t in parity_classes(b):
            g=3**min(s,t)
            if (B-A)%g:continue
            P=3**s//g;Q=3**t//g;d=(B-A)//g
            h=(d*pow(P,-1,Q))%Q if Q>1 else 0
            j=(P*h-d)//Q
            shift=max(0,(-j+P-1)//P)
            h+=Q*shift;j+=P*shift
            yield (r+(1<<a)*h,z+(1<<b)*j,(1<<a)*Q,(1<<b)*P)

def ray_edges(N,L):
    edges=set();rays=0
    for a in range(L+1):
        for b in range(L-a+1):
            for n,k,dn,dk in pair_rays(a,b):
                rays+=1
                while n<=N:
                    if k<n:
                        assert advance(n,a)==advance(k,b)
                        edges.add((n,k))
                    n+=dn;k+=dk
    return edges,rays

def bfs_edges(N,L):
    edges=set()
    for n in range(1,N+1):
        seen={n};q=deque([(n,0)])
        while q:
            x,a=q.popleft()
            if x<n:edges.add((n,x))
            if a==L:continue
            nbr=[T(x),2*x]
            if x%3==2:nbr.append((2*x-1)//3)
            for z in nbr:
                if z not in seen:seen.add(z);q.append((z,a+1))
    return edges

def unit_budget(H,N):
    seeds=set()
    for h in H:
        x=h;seeds.add(x)
        while x&1:
            x=T(x);seeds.add(x)
    out=set()
    for x in seeds:
        while x<=N:
            out.add(x);x*=2
    return out

def extra_audit():
    edges=rays=0;pair_rows=[]
    for L in (0,1,2,4,6,8,10):
        e,r=ray_edges(256,L);assert e==bfs_edges(256,L)
        edges+=len(e);rays+=r;pair_rows.append(dict(L=L,edges=len(e),rays=r))
    unit_checks=0
    for H in ({1},{1,7,27,31},set(range(1,33)),{1,3,5,17,81}):
        assert all(1 in {advance(n,a) for a in range(200)} for n in H)
        ok,_,_=census(10000,1,H,())
        assert {n for n in range(1,len(ok)) if ok[n]}==unit_budget(H,10000)
        unit_checks+=10000
    big=[]
    for L in (60,80,81,96,128):
        ok,rows,d=census(1000000,L,set(range(1,33)),(100000,250000,1000000))
        bad=[i for i in range(1,len(ok)) if not ok[i]]
        for row in rows:
            row['first_unverified']=next((n for n in bad if n<=row['X']),None)
        big+=rows
        del d
    return dict(pair_edges_checked=edges,pair_rays_checked=rays,pair_rows=pair_rows,unit_budget_checks=unit_checks,million_rows=big)

if __name__=='__main__':
    result=audit();result.update(extra_audit());print(json.dumps(result,indent=2))
