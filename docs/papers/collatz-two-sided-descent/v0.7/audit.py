"""Exact bounded two-sided minimum selector and root load audit."""
from collections import Counter, deque
import json


def T(n):
    return (3*n+1)//2 if n%2 else n//2


def tables(B):
    out=[[{0:0}]]
    for b in range(B):
        old=out[-1]; new=[dict(g) for g in old]+[{}]
        for s,g in enumerate(old):
            mod=3**(s+1)
            for r,c in g.items():
                d=3*c+2**b; key=d%mod
                if d>new[s+1].get(key,-1): new[s+1][key]=d
        out.append(new)
    return out


def inverse_min(y,b,table):
    z=(1<<b)*y; best=z
    for s,g in enumerate(table[b]):
        p=3**s; c=g.get(z%p)
        if c is not None:
            k=(z-c)//p
            assert k>0
            best=min(best,k)
    return best


def select_all(n,B,table,budgets):
    best=[n]*(B+1); witnesses=[(0,0)]*(B+1); y=n
    for a in range(B+1):
        for b in range(B-a+1):
            k=inverse_min(y,b,table)
            if k<best[a+b]: best[a+b]=k; witnesses[a+b]=(a,b)
        y=T(y)
    for l in range(1,B+1):
        if best[l-1]<=best[l]: best[l]=best[l-1]; witnesses[l]=witnesses[l-1]
    return [(best[l],*witnesses[l]) for l in budgets]


def advance(n,a):
    for _ in range(a): n=T(n)
    return n


def bfs_min(n,L):
    seen={n}; q=deque([(n,0)])
    while q:
        x,h=q.popleft()
        if h==L: continue
        nbr=[T(x),2*x]
        if x%3==2: nbr.append((2*x-1)//3)
        for y in nbr:
            if y not in seen: seen.add(y); q.append((y,h+1))
    return min(seen)


def anchored_partner(n,L,anchored):
    # Exact oracle: allow every smaller endpoint, not just the minimum.
    seen={n}; q=deque([(n,0)])
    while q:
        x,h=q.popleft()
        if x<n and anchored[x]: return x
        if h==L: continue
        nbr=[T(x),2*x]
        if x%3==2: nbr.append((2*x-1)//3)
        for y in nbr:
            if y not in seen: seen.add(y); q.append((y,h+1))
    return 0


def crt_power(L):
    k=0
    while 3**k < 2**L: k+=1
    return k


def crt_census(table,B):
    rows=[]
    for L in range(1,B+1):
        K=crt_power(L); q=3**K; m=2**K; period=q*m
        r=q*((-pow(q,-1,m))%m)
        assert 0<r<period and r%q==0 and r%m==m-1
        for i in range(10):
            n=r+i*period
            assert select_all(n,L,table,(L,))[0][0]==n
            assert bfs_min(n,L)==n
        rows.append(dict(L=L,K=K,period=period,least_root=r))
    return rows


def audit(N=20000,budgets=(0,4,8,12,16),cutoffs=(1000,5000,20000)):
    B=max(budgets); table=tables(B)
    roots={l:[0]*(N+1) for l in budgets}; loads={l:Counter() for l in budgets}
    parents={l:[0]*(N+1) for l in budgets}
    rows=[]; checks=oracle=crt=0
    optimal={l:[False]*(N+1) for l in budgets}; opt_counts=Counter(); first_rescue={}; opt_searches=0; opt_oracle=0
    H={n for n in range(1,33) if any(advance(n,a)==1 for a in range(200))}
    assert H==set(range(1,33))
    for n in range(1,N+1):
        for l,(k,a,b) in zip(budgets,select_all(n,B,table,budgets)):
            assert 1<=k<=n and a+b<=l and advance(n,a)==advance(k,b)
            checks+=1
            if n<=300:
                assert k==bfs_min(n,l); oracle+=1
            if l and n%2**l==2**l-1 and n%3**l==0:
                assert k==n; crt+=1
            parents[l][n]=k
            roots[l][n]=n if k==n else roots[l][k]
            loads[l][roots[l][n]]+=1
            if n in H or (k<n and optimal[l][k]):
                optimal[l][n]=True
            elif k<n:
                opt_searches+=1
                partner=anchored_partner(n,l,optimal[l])
                if partner:
                    optimal[l][n]=True
                    if l not in first_rescue:
                        first_rescue[l]=dict(n=n,greedy_partner=k,greedy_root=roots[l][n],alternative_partner=partner)
            if n<=300:
                assert optimal[l][n] == (n in H or bool(anchored_partner(n,l,optimal[l])))
                opt_oracle+=1
            if optimal[l][n]: opt_counts[l]+=1
            assert roots[l][n] not in H or optimal[l][n]
            if l in budgets[1:] and optimal[budgets[budgets.index(l)-1]][n]: assert optimal[l][n]
        if n in cutoffs:
            for l in budgets:
                c=loads[l]; assert sum(c.values())==n
                assert all(parents[l][r]==r for r in c)
                rows.append(dict(X=n,L=l,root_count=len(c),unverified_H1=n-c[1],unverified_H32=sum(v for r,v in c.items() if r not in H),optimal_unverified_H32=n-opt_counts[l],largest_unverified_H32=max((v for r,v in c.items() if r not in H),default=0),top_unverified_H32=sorted(((r,v) for r,v in c.items() if r not in H),key=lambda t:(-t[1],t[0]))[:3]))
    for l in budgets:
        for n in range(1,N+1):
            r=n
            while parents[l][r]!=r: r=parents[l][r]
            assert r==roots[l][n]
    return dict(N=N,budgets=budgets,cutoffs=cutoffs,anchor_sets=[1,32],meeting_checks=checks,bfs_minimum_checks=oracle,root_walk_checks=checks,crt_checks=crt,optimal_searches=opt_searches,first_rescue=first_rescue,optimal_oracle_checks=opt_oracle,strengthened_crt_checks=10*B,strengthened_crt=crt_census(table,B),rows=rows)


if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
