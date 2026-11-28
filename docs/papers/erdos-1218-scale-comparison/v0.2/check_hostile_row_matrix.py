"""Finite checks of the hostile auxiliary witness and separated rows."""
from itertools import combinations, product, permutations

def run():
    rows, slots = 4, 3
    h = {p: 1 if p in {(0,1),(1,2),(2,3),(0,3)} else 2
         for p in combinations(range(rows),2)}
    V=list(product(range(rows),range(slots)))
    def g(x,y):
        i,a=x; j,b=y
        return h[tuple(sorted((i,j)))] if i!=j and a==b else 0
    def zero(S):
        return all(g(x,y)==0 for x,y in combinations(S,2))
    triangles=0
    for x,y,z in combinations(V,3):
        vals=(g(x,y),g(x,z),g(y,z))
        assert not(vals[0] and vals[0]==vals[1]==vals[2])
        triangles+=1
    max_zero=max(len(S) for r in range(len(V)+1) for S in combinations(V,r) if zero(S))
    assert max_zero==slots
    for r in range(1,slots+1):
        for a in permutations(range(slots),r):
            assert zero([(i,a[i]) for i in range(r)])
    assert not any(zero(list(zip(range(rows),a))) for a in product(range(slots),repeat=rows))
    print(f'hostile grid: {len(V)} labels, {triangles} triangles; maximum zero size {max_zero}; all proper row prefixes have zero transversals, full row system has none')
if __name__=='__main__': run()
