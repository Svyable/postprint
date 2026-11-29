"""Stage VIII: exact count-tuple compression and odd-block cuts."""
from fractions import Fraction
from collections import defaultdict, deque
import json


def ceildiv(a,b): return -(-a//b)


def rounds(P,Q):
    # q=(P+Q)/(2Q); find the least R with 2*q**R<=1.
    p=P+Q; q=2*Q
    def fits(r): return 2*pow(p,r)<=pow(q,r)
    hi=1
    while not fits(hi): hi*=2
    lo=0
    while hi-lo>1:
        mid=(lo+hi)//2
        if fits(mid): hi=mid
        else: lo=mid
    return 2*hi


def slow(L):
    N=1; best=Fraction(0)
    for a in range(L+1):
        for b in range(L-a+1):
            for s in range(a+1):
                P=2**b*3**s; C=2**(a-s)*(3**s-2**s)
                for t in range(b+1):
                    Q=2**a*3**t
                    if P<Q:
                        best=max(best,Fraction(P,Q))
                        N=max(N,ceildiv(2**(b+1)*C,Q-P))
                    elif P>Q:
                        D=2**(b-t)*(3**t-2**t)
                        N=max(N,ceildiv(2**a*D,P-Q))
    return N,best,rounds(best.numerator,best.denominator)


def fast(L):
    N=1; p,q=0,1
    for d in range(-L,L+1):
        a=(L+d)//2; b=a-d
        for e in range(-b,a+1):
            P=2**max(-d,0)*3**max(e,0)
            Q=2**max(d,0)*3**max(-e,0)
            if P>=Q: continue
            if P*q>p*Q: p,q=P,Q
            s=max(1,e); t=s-e
            if s<=a and t<=b:
                N=max(N,ceildiv(2**(a-s+1)*(3**s-2**s)*P,3**s*(Q-P)))
    best=Fraction(p,q)
    return N,best,rounds(best.numerator,best.denominator)


def S(x):
    assert x&1
    y=3*x+1
    return y//(y&-y)


def orbit(n,L):
    for a in range(L+1):
        yield a,n
        n=S(n)


def odd_prefix(Y,L):
    # Exact optimal decreasing odd-chain certification, anchor 1.
    index={}; good=set()
    for n in range(1,Y+1,2):
        path=list(orbit(n,L))
        if n==1 or any(a+index.get(y,L+1)<=L for a,y in path):
            good.add(n)
            for b,y in path:
                if index.get(y,L+1)<=b: break
                index[y]=b
    return good,index


def cut_graph(Y,L):
    G,index=odd_prefix(Y,L)
    bad=sorted(set(range(1,Y+1,2))-G)
    inv=defaultdict(dict)
    for k in bad:
        for b,y in orbit(k,L):
            if k in inv[y]: break
            inv[y][k]=b
    V={}; rescued=0
    for n in range(Y+1,2*Y+1,2):
        path=list(orbit(n,L))
        if any(a+index.get(y,L+1)<=L for a,y in path):
            rescued+=1; continue
        V[n]={k for a,y in path for k,b in inv.get(y,{}).items() if a+b<=L}
    return G,V,rescued


def flow(V):
    # Unit supply = 4; terminal capacity = 3; theta=3/4.
    terms=sorted(set().union(*V.values())) if V else []
    origins=sorted(V); idx={k:i+1+len(origins) for i,k in enumerate(terms)}
    sink=1+len(origins)+len(terms); g=[[] for _ in range(sink+1)]
    def add(u,v,c):
        g[u].append([v,c,len(g[v])]); g[v].append([u,0,len(g[u])-1])
    for i,n in enumerate(origins,1):
        add(0,i,4)
        for k in sorted(V[n]): add(i,idx[k],4)
    for k in terms: add(idx[k],sink,3)
    value=0
    while True:
        level=[-1]*len(g);level[0]=0;q=deque([0])
        while q:
            u=q.popleft()
            for v,c,_ in g[u]:
                if c and level[v]<0:level[v]=level[u]+1;q.append(v)
        if level[sink]<0:break
        ptr=[0]*len(g)
        def send(u,f):
            if u==sink:return f
            while ptr[u]<len(g[u]):
                edge=g[u][ptr[u]];v,c,rev=edge
                if c and level[v]==level[u]+1:
                    z=send(v,min(f,c))
                    if z:edge[1]-=z;g[v][rev][1]+=z;return z
                ptr[u]+=1
            return 0
        while True:
            z=send(0,4)
            if not z:break
            value+=z
    W=[n for i,n in enumerate(origins,1) if level[i]>=0]
    nbr=set().union(*(V[n] for n in W)) if W else set()
    defect=4*len(V)-value
    assert defect==4*len(W)-3*len(nbr)
    return defect,len(W),len(nbr)


def audit():
    checks=0
    for L in range(1,33):
        assert slow(L)==fast(L);checks+=1
    params=[]
    for L in (8,16,32,64,128,256,512):
        N,rho,R=fast(L)
        params.append(dict(L=L,cutoff=N,rho=str(rho),round_bound=R))
    cutrows=[]; oracle=0; subset_checks=0
    for Y in (16,32,256,1024,4096,16384):
        for L in (2,4,8,12,16,24):
            G,V,rescued=cut_graph(Y,L)
            defect,w,nb=flow(V)
            if Y<=32:
                # Direct pairwise forward-meeting oracle; no inverse index.
                paths={n:dict((y,a) for a,y in reversed(list(orbit(n,L)))) for n in range(1,2*Y+1,2)}
                def meeting(n,k):return any(a+paths[k].get(y,L+1)<=L for y,a in paths[n].items())
                ref=set()
                for n in range(1,Y+1,2):
                    if n==1 or any(meeting(n,k) for k in ref):ref.add(n)
                assert ref==G
                for n in range(Y+1,2*Y+1,2):
                    ks={k for k in range(1,Y+1,2) if meeting(n,k)}
                    assert (n not in V)==bool(ks&G)
                    if n in V:assert ks==V[n]
                    oracle+=1
                if len(V)<=16:
                    vv=list(V); best=0
                    for mask in range(1<<len(vv)):
                        W=[n for i,n in enumerate(vv) if mask>>i&1]
                        N=set().union(*(V[n] for n in W)) if W else set()
                        best=max(best,4*len(W)-3*len(N));subset_checks+=1
                    assert best==defect
            cutrows.append(dict(Y=Y,L=L,prior_certified=len(G),origins_without_certified_terminal=len(V),rescued=rescued,defect_quarters=defect,cut_origins=w,cut_neighbors=nb))
    return dict(parameter_comparisons=checks,parameters=params,odd_pairwise_origin_checks=oracle,cut_subsets_checked=subset_checks,odd_cuts=cutrows)


if __name__=='__main__':print(json.dumps(audit(),indent=2))
