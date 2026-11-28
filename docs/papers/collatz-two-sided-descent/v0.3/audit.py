"""Exact bounded meeting search. Python 3, standard library only."""
from collections import deque
import json


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def forward_stop(n, cap=10000):
    x=n
    for a in range(1,cap+1):
        x=T(x)
        if x<n:return a,x
    raise RuntimeError('forward cap exceeded')


def search(n,L):
    """Returns one path (forward count, doubling-run lengths), or None."""
    p2=[2**i for i in range(L+1)]; p3=[3**i for i in range(L+1)]
    visits=0
    def back(y,h,forbidden):
        nonlocal visits
        visits+=1
        if y<n:return ()
        if h==0 or y%3==0 or p2[h]*(y+1)>=p3[h]*(n+1):return None
        for s in range(0 if y%3==2 else 1,h,2):
            z=(p2[s+1]*y-1)//3
            if p2[h-s-1]*(z+1)>=p3[h-s-1]*(n+1):break
            if (s==0 and z==forbidden) or (s>0 and 2*y==forbidden):continue
            w=back(z,h-s-1,0)
            if w is not None:return (s,)+w
        return None
    y=n;prev=0
    for a in range(L+1):
        if y<n:return (a,()),visits
        w=back(y,L-a,prev)
        if w is not None:return (a,w),visits
        prev,y=y,T(y)
    return None,visits


def stepwise(n,L):
    """Separate stepwise oracle; no block pruning or forbidden-edge shortcut."""
    p2=[2**i for i in range(L+1)]; p3=[3**i for i in range(L+1)]
    visits=0
    def back(y,h):
        nonlocal visits
        visits+=1
        if y<n:return True
        if h==0 or p2[h]*(y+1)>=p3[h]*(n+1):return False
        if y%3==2 and back((2*y-1)//3,h-1):return True
        return back(2*y,h-1)
    y=n
    for a in range(L+1):
        if back(y,L-a):return True,visits
        y=T(y)
    return False,visits


def bfs(n,L):
    q=deque([(n,0)]);seen={n}
    while q:
        y,h=q.popleft()
        if y<n:return True
        if h==L:continue
        neighbors=[T(y),2*y]
        if y%3==2:neighbors.append((2*y-1)//3)
        for z in neighbors:
            if z not in seen:seen.add(z);q.append((z,h+1))
    return False


def validate(n,L,w):
    a,blocks=w;y=n
    assert a+sum(s+1 for s in blocks)<=L
    for _ in range(a):y=T(y)
    peak=y
    for s in blocks:
        y*=2**s
        assert y%3==2
        y=(2*y-1)//3
    assert 0<y<n
    return [peak,y]


def greedy(n,L):
    """Only the least legal number of doublings at each inverse block."""
    y=n
    for a in range(L+1):
        z=y;h=L-a
        while z>=n and z%3 and h:
            s=0 if z%3==2 else 1
            if s+1>h:break
            z=(2**(s+1)*z-1)//3;h-=s+1
        if z<n:return True
        y=T(y)
    return False


def audit():
    cross=0
    for n in range(2,1001):
        for L in (1,4,8,12,16):
            w,_=search(n,L);assert (w is not None)==bfs(n,L)
            if w is not None:validate(n,L,w)
            cross+=1
    records=[]
    for n,d in [(2,1),(3,4),(7,7),(27,59),(703,81)]:
        bad,v0=search(n,d-1);good,v1=search(n,d)
        a,s0=stepwise(n,d-1);b,s1=stepwise(n,d)
        assert bad is None and good is not None and not a and b
        records.append(dict(n=n,distance=d,forward_stop=forward_stop(n)[0],witness=[good[0],list(good[1])],peak_and_end=validate(n,d,good),block_states=[v0,v1],stepwise_states=[s0,s1]))
    frontier=[]; previous=2
    for cap,expected in [(1,3),(4,7),(7,27),(59,703),(81,35655)]:
        via_forward=0;alternate=[]
        for n in range(2,expected):
            f,_=forward_stop(n)
            if f<=cap:via_forward+=1;continue
            w,v=search(n,cap);assert w is not None
            assert stepwise(n,cap)[0]
            alternate.append(dict(n=n,forward_stop=f,witness=[w[0],list(w[1])],peak_and_end=validate(n,cap,w),block_states=v))
        w,v=search(expected,cap);a,s=stepwise(expected,cap)
        assert w is None and not a
        assert via_forward+len(alternate)==expected-2
        frontier.append(dict(cap=cap,least_uncovered=expected,earlier_forward_certified=via_forward,earlier_alternate=alternate,uncovered_block_states=v,uncovered_stepwise_states=s))
    # Monotonicity plus the record distances gives all m_L, 0 <= L <= 81.
    w,v=search(111,13);assert w is not None and not greedy(111,13)
    assert stepwise(111,13)[0]
    assert search(111,12)[0] is None and not stepwise(111,12)[0]
    return dict(bfs_crosscheck_pairs=cross,records=records,frontier=frontier,greedy_counterexample=dict(n=111,cap=13,witness=[w[0],list(w[1])],peak_and_end=validate(111,13,w),block_states=v),next_record_upper_bound=forward_stop(35655)[0])


if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
