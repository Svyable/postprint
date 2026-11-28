from fractions import Fraction
from collections import defaultdict, deque
from functools import lru_cache
import json

def T(n): return (3*n+1)//2 if n%2 else n//2

def preds(n):
    yield 2*n
    if n%3==2: yield (2*n-1)//3

def distance(n, cap):
    seen={n}; q=deque([(n,0)])
    while q:
        x,d=q.popleft()
        if x<n: return d
        if d<cap:
            for y in (T(x),*preds(x)):
                if y not in seen: seen.add(y); q.append((y,d+1))
    return None

# State (r,m,A,B) means n=r+m*q, y=A*q+B, q integral.
def split(s,p,c):
    r,m,A,B=s
    return r+m*c,m*p,A*p,B+A*c

def forward(s):
    for c in (0,1):
        r,m,A,B=split(s,2,c)
        if B%2: yield r,m,3*A//2,(3*B+1)//2
        else: yield r,m,A//2,B//2

def reverse(s):
    r,m,A,B=s
    yield r,m,2*A,2*B
    if A%3:
        r,m,A,B=split(s,3,((2-B)*pow(A,-1,3))%3)
    if B%3==2: yield r,m,2*A//3,(2*B-1)//3

@lru_cache(None)
def factors(m):
    a=e=0
    while m%2==0: m//=2; a+=1
    while m%3==0: m//=3; e+=1
    assert m==1
    return a,e

def certificates(L):
    cert=set(); cutoff=2; visited=0
    def inv(s,left):
        nonlocal cutoff,visited
        visited+=1
        r,m,A,B=s
        if A<m or (A==m and B<r):
            q=max(0,(2-r+m-1)//m)
            if A<m: q=max(q,(B-r)//(m-A)+1)
            cutoff=max(cutoff,r+m*q)
            a,e=factors(m); cert.add((a,r%2**a,e,r%3**e)); return
        if A>m:
            # For q>=ceil((r-B)/(A-m)) the endpoint is >=n.
            q=max(0,(r-B+A-m-1)//(A-m))
            cutoff=max(cutoff,r+m*q)
        if left:
            for t in reverse(s): inv(t,left-1)
    def fwd(s,left):
        inv(s,left)
        if left:
            for t in forward(s): fwd(t,left-1)
    fwd((0,1,1,0),L)
    return cert,cutoff,visited

def density(cert,L):
    rows=defaultdict(set); E=max((e for a,r,e,t in cert),default=0)
    for a,r,e,t in cert: rows[a,r].add((e,t))
    total=0
    for r in range(2**L):
        terms=set().union(*(rows[a,r%(2**a)] for a in range(L+1)))
        minimal=set()
        for e,t in sorted(terms):
            if not any((j,t%(3**j)) in minimal for j in range(e+1)):
                minimal.add((e,t)); total+=3**(E-e)
    return Fraction(total,2**L*3**E)

def forward_density(L):
    good=0
    def walk(s,left):
        nonlocal good
        r,m,A,B=s
        if A<m or (A==m and B<r): good+=2**left; return
        if left:
            for t in forward(s): walk(t,left-1)
    walk((0,1,1,0),L)
    return Fraction(good,2**L)

def audit():
    out=[]
    for L in range(1,17):
        c,N,v=certificates(L); d=density(c,L); f=forward_density(L)
        E=max(e for a,r,e,t in c); M=2**L*3**E
        by=defaultdict(set)
        for a,r,e,t in c: by[a,e].add((r,t))
        def hit(n): return any((n%2**a,n%3**e) in s for (a,e),s in by.items())
        samples=list(range(N,N+200))+[N+10**20+i*7919 for i in range(100)]
        for n in samples: assert hit(n)==(distance(n,L) is not None),(L,n)
        exceptions=[n for n in range(2,N) if hit(n)!=(distance(n,L) is not None)]
        assert not exceptions,(L,exceptions)
        n=2
        while hit(n): n+=1
        full=None
        if L<=6:
            full=sum(distance(n,L) is not None for n in range(N,N+M)); assert Fraction(full,M)==d
        out.append(dict(cap=L,certificates=len(c),states=v,cutoff=N,period=M,covered_density=str(d),forward_density=str(f),uncovered_density=str(1-d),least_uncovered=n,small_starts_checked=N-2,small_exceptions=len(exceptions),large_starts_checked=len(samples),full_period_bfs_checked=M if full is not None else 0,full_period_bfs_covered=full))
    return out
if __name__=='__main__': print(json.dumps(audit(),indent=2))
