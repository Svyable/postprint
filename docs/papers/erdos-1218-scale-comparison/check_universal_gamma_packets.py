"""Finite local checks for the hostile-scale packet proof (not a cardinal proof)."""
from itertools import combinations, product


def gamma(x, y):
    return max((i for i,(a,b) in enumerate(zip(x,y)) if b<=a), default=0)


def projection_functions(labels, side, coords=4):
    # labels for vertices 0,1,2 (L) or 1,2,3 (R), respectively.
    result=[[] for _ in range(4)]
    for i in range(coords):
        order=[3] if side=='L' else [0]
        if side=='L':
            for x in (2,1,0):
                if i<=labels[x]: order.append(x)
                else: order.insert(0,x)
        else:
            for y in (1,2,3):
                if i<=labels[y-1]: order.insert(0,y)
                else: order.append(y)
        for x in range(4): result[x].append(order.index(x))
    for x,y in combinations(range(4),2):
        assert gamma(result[x],result[y])==(labels[x] if side=='L' else labels[y-1])
    return result


def triple_patterns(fs):
    return [(gamma(fs[x],fs[y]),gamma(fs[y],fs[z]),gamma(fs[x],fs[z]))
            for x,y,z in combinations(range(len(fs)),3)]


def check():
    labels=range(3)
    pairs=list(combinations(labels,2))
    entries=[(r,r,r) for r in labels]
    entries += [p for a,b in pairs for p in ((a,b,a),(b,a,b),(a,b,b),(b,a,a))]
    index={p:i for i,p in enumerate(entries)}
    packets=[]
    for side in ('L','R'):
        for rs in product(labels,repeat=3):
            fs=projection_functions(rs,side)
            packets.append([index[p] for p in triple_patterns(fs)])
    f_indices=[[index[p] for p in ((a,b,a),(b,a,b),(a,b,b),(b,a,a))] for a,b in pairs]
    checked=safe=star=0
    # A small separated block example, 2 vertices per block, r*=0, r_0=1, r_1=2.
    separated=[[0,0,0,0],[0,0,1,1],[0,1,2,2],[0,1,2,3]]
    assert [gamma(separated[x],separated[y]) for x,y in combinations(range(4),2)]==[1,0,0,0,0,2]
    sep_indices=[index[p] for p in triple_patterns(separated)]
    for vals in product(range(2),repeat=len(entries)):
        checked+=1
        bad_quad=any(all(vals[i]==1 for i in q) for q in packets)
        f=[tuple(vals[i] for i in inds) for inds in f_indices]
        bad_triangle=len(set(f))==1 and any(f[0])
        bad_diag=any(vals[index[r,r,r]] for r in labels)
        assert not(bad_triangle or bad_diag) or bad_quad
        if not bad_quad:
            safe+=1
            if not any(f[0]) and not any(f[1]):
                star+=1
                assert all(vals[i]==0 for i in sep_indices)
    print(f'projection_groups={len(packets)} template_assignments={checked} gate_safe={safe} zero_star_controls={star} PASS')
    assert checked==32768 and star>0


if __name__=='__main__':
    check()
