"""Unequal-clock/count affine endpoint audit. Standard-library Python 3."""
from collections import deque
import json

def T(n): return (3*n+1)//2 if n%2 else n//2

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

def candidates(y,b,table):
    z=2**b*y
    for s,g in enumerate(table[b]):
        p=3**s;c=g.get(z%p)
        if c is not None:
            k=(z-c)//p
            assert k>0
            yield s,k

def inverse(y,b):
    states={(y,0)}
    for _ in range(b):
        new=set()
        for z,s in states:
            new.add((2*z,s))
            if z%3==2:new.add(((2*z-1)//3,s+1))
        states=new
    return states

def decision(n,L,table):
    y=n
    for a in range(L+1):
        for b in range(L-a+1):
            for s,k in candidates(y,b,table):
                if k<n:return True
        y=T(y)
    return False

def bfs(n,L):
    seen={n};q=deque([(n,0)])
    while q:
        x,h=q.popleft()
        if x<n:return True
        if h==L:continue
        neigh=[T(x),2*x]
        if x%3==2:neigh.append((2*x-1)//3)
        for y in neigh:
            if y not in seen:seen.add(y);q.append((y,h+1))
    return False

def trace(n,L):
    x=n;s=0;xs=[n]
    for _ in range(L):
        s+=x%2;x=T(x);xs.append(x)
    return x,s,xs

def charge(n):
    x=n;t=o=0
    while x!=1:
        assert t<10000
        o+=x%2;t+=1;x=T(x)
    return 2*o-t,t,o

def audit():
    table=tables(14); count=0; count_inversions=0; first=None
    for b in range(15):
        for y in range(1,201):
            oracle={}
            for k,s in inverse(y,b):oracle[s]=min(k,oracle.get(s,k))
            cs=dict(candidates(y,b,table));assert cs==oracle
            count+=1
            if cs[max(cs)]!=min(cs.values()):
                count_inversions+=1
                if first is None:first={'depth':b,'endpoint':y,'minimum_by_count':cs}
    pairs=0
    for n in range(2,1001):
        for L in (1,4,8,12,14):
            assert decision(n,L,table)==bfs(n,L);pairs+=1
    # Same-clock gap criterion in the known basin: J difference even; gap = |J difference|/2.
    minima={}; histogram={}; records=[];maxgap=-1;selected={}
    for n in range(1,100001):
        j,t,o=charge(n)
        if n>2:
            gap,k,jk=min((abs(j-h)//2,k,h) for h,k in minima.items() if (j-h)%2==0)
            # verify that common clock max(t,t_k) yields stated count gap.
            _,tk,ok=charge(k);L=max(t,tk)
            s=o+(L-t+1)//2;u=ok+(L-tk+1)//2
            assert abs(s-u)==gap and (L-t)%2==(L-tk)%2
            histogram[gap]=histogram.get(gap,0)+1
            if gap>maxgap:
                maxgap=gap;records.append({'n':n,'charge':j,'gap':gap,'partner':k,'partner_charge':jk})
            if n in (27,31,703,35655):selected[n]={'charge':j,'gap':gap,'partner':k,'partner_charge':jk,'meeting_clock':L}
        minima.setdefault(j,n)
    # Show count maximization alone need not minimize positive inverse start.
    assert trace(8,12)[:2]==(2,5) and trace(9,12)[:2]==(2,6)
    assert trace(1,70)[:2]==(1,35) and trace(27,70)[:2]==(1,41)
    # Count advantage sufficient with short, non-descending forward prefix.
    drift_checks=0;drift_certificates=0
    for n in range(2,1001):
        for a in range(1,15):
            y,s,xs=trace(n,a)
            if min(xs)<n:break
            for t,k in candidates(y,a,table):
                if t>s and s<=3*n:
                    assert k<n;drift_certificates+=1
                drift_checks+=1
    return {'table_depth':14,'endpoint_count_map_checks':count,'count_maximization_failures':count_inversions,'first_count_maximization_failure_in_grid':first,'bfs_pairs':pairs,'charge_starts':100000,'gap_histogram':histogram,'gap_records':records,'selected_charge_minima':selected,'count_order_counterexample':{'clock':12,'smaller':8,'larger':9,'smaller_trace':trace(8,12),'larger_trace':trace(9,12)},'max_count_minimum_falsifier':{'clock':70,'endpoint':1,'minimum_start':1,'minimum_start_count':35,'larger_start':27,'larger_start_count':41},'drift_checks':drift_checks,'drift_certificates':drift_certificates}

if __name__=='__main__':print(json.dumps(audit(),indent=2))
