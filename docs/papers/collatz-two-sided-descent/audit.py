from collections import deque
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

def meeting(n,cap):
    x=n; best=None
    for a in range(cap+1):
        frontier={x}
        for b in range(cap-a+1):
            if min(frontier)<n:
                best=a+b if best is None else min(best,a+b); break
            frontier={z for y in frontier for z in preds(y)}
        x=T(x)
    return best

def audit():
    checks=0; protected=[]
    for r in range(1,17):
        m=3**r; n=m*((-pow(m,-1,2**r))%(2**r))
        assert n>1 and n%2**r==2**r-1 and n%m==0
        assert distance(n,r) is None
        x=n
        for a in range(r+1):
            frontier={x}
            for b in range(r+1):
                assert min(frontier)>=n; checks+=len(frontier)
                if b<r: frontier={z for y in frontier for z in preds(y)}
            x=T(x)
        protected.append({'r':r,'n':n})
    histogram={}; max_ratio=(0,0,0); unresolved=0
    for n in range(2,2001):
        d=distance(n,12); assert d==meeting(n,12)
        if d is None: unresolved+=1
        else: histogram[d]=histogram.get(d,0)+1
    for n in range(2,10001):
        d=distance(n,24)
        if d is not None and (d>2*(n.bit_length()-1)):
            max_ratio=(n,d,n.bit_length()-1); break
    return {'rectangular_endpoint_checks':checks,'protected':protected,'crosscheck_starts':1999,'cap':12,'unresolved':unresolved,'histogram':histogram,'first_resolved_violation_of_2_floor_log2_bound_up_to_10000_cap24':max_ratio}
if __name__=='__main__': print(json.dumps(audit(),indent=2))
