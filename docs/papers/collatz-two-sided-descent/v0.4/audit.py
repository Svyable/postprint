"""Exact same-clock/same-count parity-word collision audit (Python 3)."""
from collections import defaultdict
import json


def T(n):
    return (3*n+1)//2 if n%2 else n//2


def trace(n,L):
    w=s=C=0
    for j in range(L):
        if n%2:
            w|=1<<j;s+=1;C=3*C+(1<<j)
        n=T(n)
    return w,s,C,n


def explicit(L):
    groups=defaultdict(list)
    for w in range(1<<L):
        s=C=0
        for j in range(L):
            if w>>j&1:s+=1;C=3*C+(1<<j)
        groups[s,C%3**s].append((C,w))
    counts=[0]*(L+1);checked=nonforward=0;example=None
    for (s,r),ls in groups.items():
        ls.sort();counts[s]+=1
        for (C,w),(D,v) in zip(ls,ls[1:]):
            assert D>C and (D-C)%3**s==0
            delta=(D-C)//3**s
            assert 0<delta<2**(L-s)
            n=(-C*pow(3**s,-1,2**L))%(2**L) or 2**L
            # Directly test the least positive representative; no cutoff.
            assert n>delta
            x=trace(n,L);y=trace(n-delta,L)
            assert x[:3]==(w,s,C) and y[:3]==(v,s,D) and x[3]==y[3]
            checked+=1
            z=n;desc=False
            for _ in range(L):
                z=T(z);desc|=z<n
            if not desc:
                nonforward+=1
                candidate=(n,n-delta,L,s,w,v,x[3])
                if example is None or candidate<example:example=candidate
    return dict(depth=L,groups_by_count=counts,groups=len(groups),certificates=checked,least_representative_checks=checked,nonforward_least_representatives=nonforward,example=example)


def advance(groups,L):
    """Append one bit; retain only the maximal constant per (s,residue)."""
    out=[dict(g) for g in groups]+[{}]
    for s,g in enumerate(groups):
        mod=3**(s+1);target=out[s+1]
        for r,C in g.items():
            r2=(3*r+2**L)%mod;C2=3*C+2**L
            if C2>target.get(r2,-1):target[r2]=C2
    return out


def charge(n):
    t=o=0;x=n;seen=set()
    while x!=1:
        assert x not in seen and t<10000
        seen.add(x);o+=x%2;t+=1;x=T(x)
    J=2*o-t
    if J<=0:
        assert n>=2**(-J)
        if n==2**(-J):assert o==0
    return J,t,o


def audit():
    rows=[];groups=[{0:0}];checks=[]
    for L in range(1,23):
        groups=advance(groups,L-1);counts=list(map(len,groups));total=sum(counts)
        assert all(r==C%3**s for s,g in enumerate(groups) for r,C in g.items())
        if L in (3,4,6,8,10,12,14,16,18):
            result=explicit(L);assert counts==result['groups_by_count'];checks.append(result)
        if L in (3,4,6,8,10,12,14,16,18,20,22):
            rows.append(dict(depth=L,groups=total,certificates=2**L-total,groups_by_count=counts))
    minima={}
    for n in range(1,100001):
        J,t,o=charge(n);minima.setdefault(J,n)
    positives={j:n for j,n in sorted(minima.items()) if j>0}
    assert all(n==2**(-j) for j,n in minima.items() if j<=0)
    # Explicit same-clock witness and exact least positive charge representatives.
    assert trace(15,6)==(15,4,65,20)
    assert trace(14,6)==(46,4,146,20)
    return dict(rows=rows,explicit_checks=checks,least_representative_checks=sum(x['least_representative_checks'] for x in checks),charge_starts_checked=100000,positive_charge_minima=positives)


if __name__=='__main__':print(json.dumps(audit(),indent=2))
