"""Finite tests of equality-gated triple lifts; no infinite verification."""
from itertools import combinations, product


def lift(a, b, e, g):
    # a=d(x,y), b=d(y,z), e=d(x,z) for x<y<z
    if a == b:
        return ('M', 1) if e != a else 0
    v = g.get(tuple(sorted((a,b))),0)
    if not v:
        return 0
    if a == e:
        return ('L',v)
    if b == e:
        return ('R',v)
    return 0


def all_gates():
    edges = list(combinations(range(4), 2))
    triples = list(combinations(range(4),3))
    gs = list(combinations(range(3),2))
    total=bad=0
    raw_counterexample=None
    for vals in product(range(3), repeat=3):
        if len(set(vals))==1 and vals[0]>0:
            continue
        g=dict(zip(gs,vals))
        for ds in product(range(3),repeat=6):
            d=dict(zip(edges,ds))
            labels=[(d[x,y],d[y,z],d[x,z]) for x,y,z in triples]
            cs=[lift(a,b,e,g) for a,b,e in labels]
            assert not(cs[0] and len(set(cs))==1), (g,d,cs)
            total+=1
            raw=[(g.get(tuple(sorted((a,b))),0),a<b) if a!=b else (0,False) for a,b,e in labels]
            if raw[0][0] and len(set(raw))==1:
                bad+=1
                if raw_counterexample is None:
                    raw_counterexample=(g,d,raw)
    print(f'equality_gate_assignments={total} PASS; raw_gate_bad={bad}')
    print('raw_gate_counterexample:',raw_counterexample)
    assert total==25*729 and bad>0


def gamma_block_model():
    # 3 blocks, increasing lengths; all inter-block comparisons at 0.
    rs=(2,4,6); sizes=(2,3,4); rstar=0
    vertices=[(j,a) for j,m in enumerate(sizes) for a in range(m)]
    funcs={v:[] for v in vertices}
    for i in range(8):
        base=0
        for j,m in enumerate(sizes):
            for a in range(m):
                funcs[j,a].append(0 if i<=rstar else base+(a if i>rs[j] else 0))
            base+=m if i>rs[j] else 1
    def gamma(x,y):
        return max(i for i,(a,b) in enumerate(zip(funcs[x],funcs[y])) if b<=a)
    for x,y in combinations(vertices,2):
        assert gamma(x,y)==(rs[x[0]] if x[0]==y[0] else rstar)
    g={(2,4):1,(2,6):2,(4,6):1} # zero-star at 0, nonzero triangle-free
    count=0
    for x,y,z in combinations(vertices,3):
        assert lift(gamma(x,y),gamma(y,z),gamma(x,z),g)==0
        count+=1
    print(f'separated_block_vertices={len(vertices)} zero_triples={count} PASS')
    # Positive control: end-homogeneous labels from the earlier block.
    x,y,z=(0,0),(1,0),(1,1)
    assert lift(rs[x[0]],rs[y[0]],rs[x[0]],g)==('L',1)
    print('end_homogeneous_positive_control=PASS')


if __name__=='__main__':
    all_gates()
    gamma_block_model()
