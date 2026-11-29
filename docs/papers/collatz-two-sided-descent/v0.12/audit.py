"""Exact finite checks for the time-sensitive cut and accelerated CRT obstruction."""
from collections import defaultdict, deque
from math import comb
import json


def T(n): return (3*n+1)//2 if n&1 else n//2


def S(n):
    y=3*n+1
    return y//(y&-y)


def oddpart(n): return n//(n&-n)


def path(n,L):
    d={}
    for a in range(L+1):
        if n in d: break
        d[n]=a; n=S(n)
    return d


def slow(n,h):
    for _ in range(h):
        if n==1: return False
        n=S(n)
    return n!=1


def flow(V):
    # Rational capacity 3/4; scale all capacities by 4.
    origins=sorted(V); terms=sorted(set().union(*V.values())) if V else []
    idx={k:i+len(origins)+1 for i,k in enumerate(terms)}
    sink=len(origins)+len(terms)+1; g=[[] for _ in range(sink+1)]
    def add(u,v,c):
        g[u].append([v,c,len(g[v])]); g[v].append([u,0,len(g[u])-1])
    for i,n in enumerate(origins,1):
        add(0,i,4)
        for k in sorted(V[n]): add(i,idx[k],4)
    for k in terms: add(idx[k],sink,3)
    val=0
    while True:
        level=[-1]*len(g); level[0]=0; q=deque([0])
        while q:
            u=q.popleft()
            for v,c,_ in g[u]:
                if c and level[v]<0: level[v]=level[u]+1; q.append(v)
        if level[sink]<0: break
        ptr=[0]*len(g)
        def send(u,f):
            if u==sink: return f
            while ptr[u]<len(g[u]):
                e=g[u][ptr[u]]; v,c,rev=e
                if c and level[v]==level[u]+1:
                    z=send(v,min(f,c))
                    if z: e[1]-=z; g[v][rev][1]+=z; return z
                ptr[u]+=1
            return 0
        while True:
            z=send(0,4)
            if not z: break
            val+=z
    W=[n for i,n in enumerate(origins,1) if level[i]>=0]
    N=set().union(*(V[n] for n in W)) if W else set()
    D=4*len(V)-val
    assert D==4*len(W)-3*len(N)
    return D,len(W),len(N)


def timed_cuts():
    h=0; rows=[]; checks=0; subsets=0
    for j in range(1,13):
        Y=2**(j-1); L=max(1,j//2); h0=h; h+=L
        earlier=list(range(1,Y+1,2)); upper=[n for n in range(Y+1,2*Y+1) if n&1]
        G={k for k in earlier if not slow(k,h0)}; index=defaultdict(dict)
        for k in earlier:
            for y,b in path(k,L).items(): index[y][k]=b
        V={}; edge_count=0
        for n in upper:
            p=path(n,L)
            N={k for y,a in p.items() for k,b in index[y].items() if a+b<=L}
            if Y<=128:
                ref={k for k in earlier if any(a+path(k,L).get(y,L+1)<=L for y,a in p.items())}
                assert N==ref; checks+=1
            for k in N:
                assert not slow(n,h) or slow(k,h0)
                edge_count+=1
            if not (N&G): V[n]=N
        D,w,nb=flow(V)
        if len(V)<=14:
            vv=list(V); best=0
            for mask in range(1<<len(vv)):
                W=[n for i,n in enumerate(vv) if (mask>>i)&1]
                N=set().union(*(V[n] for n in W)) if W else set()
                best=max(best,4*len(W)-3*len(N)); subsets+=1
            assert best==D
        prev=len(earlier)-len(G); late=sum(slow(n,h) for n in earlier+upper)
        assert 4*late<=7*prev+D
        rows.append(dict(Y=Y,L=L,h_previous=h0,h=h,previous_late=prev,late=late,defect_quarters=D,cut_origins=w,cut_neighbors=nb,edge_checks=edge_count))
    return rows,checks,subsets


def halfscale():
    rows=[]; total=0
    for j in range(4,17):
        Y=2**j; s0=0
        while 4*3**(s0+1)<=Y: s0+=1
        bound=sum(comb(j-1,s-1) for s in range(s0+1,j+1))
        index={}
        for k in range(1,Y+1,2):
            for y,b in path(k,j).items():
                if index.get(y,j+1)<=b: break
                index[y]=b
        high=forward=two_sided=0
        for n in range(Y+1,2*Y+1,2):
            x=n;s=0
            for _ in range(j): s+=x&1; x=T(x)
            p=path(n,j)
            if s>s0: high+=1
            else: assert x<=Y and oddpart(x) in p
            if not any(y<=Y for y in p):
                forward+=1
                assert s>s0
            if not any(a+index.get(y,j+1)<=j for y,a in p.items()): two_sided+=1
            total+=1
        assert high==bound and two_sided<=forward<=bound
        rows.append(dict(Y=Y,J=j,odd_origins=Y//2,parity_exception_bound=bound,forward_exceptions=forward,two_sided_exceptions=two_sided))
    return rows,total


def crt():
    rows=[]; checks=0
    for L in range(1,7):
        m=2**(L+1); q=3**L; period=m*q
        r=q*((-pow(q,-1,m))%m)
        assert r%q==0 and r%m==m-1 and r>0
        for i in range(3):
            n=r+i*period; p=path(n,L)
            x=n
            for _ in range(L):
                assert (3*x+1)%4==2
                x=S(x)
            for k in range(1,n,2):
                assert all(a+path(k,L).get(y,L+1)>L for y,a in p.items())
                checks+=1
        rows.append(dict(L=L,least_representative=r,period=period))
    return rows,checks


def audit():
    cuts,pair_checks,subsets=timed_cuts()
    descent,starts=halfscale()
    adversaries,crt_checks=crt()
    return dict(timed_cuts=cuts,pairwise_origin_checks=pair_checks,cut_subset_checks=subsets,halfscale=descent,halfscale_starts=starts,crt=adversaries,crt_smaller_partner_checks=crt_checks)


if __name__=='__main__':print(json.dumps(audit(),indent=2))
