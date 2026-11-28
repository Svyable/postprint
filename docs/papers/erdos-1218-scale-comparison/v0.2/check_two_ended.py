"""Finite regression, not verification of the infinite-cardinal theorems."""
from itertools import combinations, product

def pair_g(labels, vals):
    return dict(zip(combinations(range(labels), 2), vals))

def gval(g,a,b):
    return 0 if a==b else g[tuple(sorted((a,b)))]

def lift(g,a,b,e):
    u=gval(g,a,e)
    v=gval(g,e,b)
    return ('L',u) if u else ('R',v) if v else 0

def run():
    gs=[]
    for vals in product(range(3),repeat=3):
        if vals[0] and len(set(vals))==1: continue
        gs.append(pair_g(3,vals))
    edges=list(combinations(range(4),2))
    triples=list(combinations(range(4),3))
    total=0
    for g in gs:
        for vals in product(range(3),repeat=6):
            d=dict(zip(edges,vals))
            colors=[lift(g,d[x,y],d[y,z],d[x,z]) for x,y,z in triples]
            assert not(colors[0] and len(set(colors))==1)
            total+=1
    print('quadruple checks:',total)
    mtotal=mzero=0
    # Three consecutive blocks of three vertices, including internal triples.
    block=[i//3 for i in range(9)]
    for g in gs:
        for vals in product(range(3),repeat=6):
            v=vals[:3]; u=dict(zip(combinations(range(3),2),vals[3:]))
            def d(x,y):
                i,j=block[x],block[y]
                return v[i] if i==j else u[i,j]
            colors=[lift(g,d(x,y),d(y,z),d(x,z)) for x,y,z in combinations(range(9),3)]
            sets=[]
            for i in range(3):
                sets.append({v[i]}|{u[i,j] for j in range(i+1,3)})
                sets.append({v[i]}|{u[j,i] for j in range(i)})
            pred=all(not gval(g,a,b) for S in sets for a,b in combinations(S,2))
            assert pred == (not any(colors))
            mtotal+=1;mzero+=pred
    print('block matrices:',mtotal,'zero:',mzero)
    # With g nonzero on unequal pairs, zero requires coincident internal labels.
    for v in product(range(3),repeat=3):
        for vals in product(range(3),repeat=3):
            u=dict(zip(combinations(range(3),2),vals))
            zero=all(v[i]==u[i,j]==v[j] for i,j in u)
            if zero: assert len(set(v))==1
    print('PASS')
if __name__=='__main__':run()
