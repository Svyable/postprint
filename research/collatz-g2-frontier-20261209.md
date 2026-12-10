# PP-0008 research frontier: two-halving blocks

Date: 2026-12-09 (Chicago). Research supplement candidate, not a release.
Status: elementary prose proof and exact finite replay; no Lean execution, independent review, or novelty claim. Collatz remains open.

## Scope and source boundary

The December 9 Principia announcement reports a remaining profile (2;1,4). Its exact Lean definition and reduction were not available to us. The following is independent work in the PP-0008 shortcut-map convention, not a claim about the equivalence of our g to Principia's g or about closing their profile. The older Principia repo is https://github.com/PrincipiaMathOrg/collatz; setup https://principia-math.com/oauth/connections.

## Exact block specification

Let T(n)=n/2 for even n and (3n+1)/2 for odd n. Let n=2^r u-1 with r>=1 and u positive odd, so r=v2(n+1). Then T^j(n)=3^j 2^(r-j)u-1 for 0<=j<=r; the first r inputs are odd and the endpoint is even. Define g=v2(3^r u-1), the number of subsequent pure halving steps. Consider g=2, equivalently 3^r u=5 mod 8. The next odd endpoint is y=(3^r u-1)/4.

**Lemma A (two-sided closure for short climbs).** For n>1 and g=2, r<=4 implies a meeting with a smaller positive start in at most seven total shortcut-map steps.
- For r<=3, y<n: 3^r<4*2^r and 4n-(3^r u-1)=(4*2^r-3^r)u-3>0 on the admissible inputs (the sole equality candidate r=3,u=1 is not admissible). Forward depth r+2<=5.
- Since y is odd and y=2 mod 3, z=(2y-1)/3=(3^(r-1)u-1)/2 is a positive odd integer and T(z)=y. At r=4, n-z=(5u-1)/2>0, while y-n=(17u+3)/4>0. Thus forward depth six plus inverse depth one suffices. At r>=5 this particular predecessor exceeds n, since z-n=((3^(r-1)-2^(r+1))*u+1)/2>0.

Consequently the smallest positive nonterminating start, if one exists, cannot have our g=2 with r<=4. This uses the PP-0008 two-sided meeting criterion and strong induction; it does not exclude the whole g=2 class.

**Lemma B (arbitrarily delayed forward descent inside the closed r=4 subclass).** For each s>=1 take the least positive residue
u = 81^(-1) (2^(s+2)-3) mod 2^(s+3).
It is odd, u=5 mod 8, and n=16u-1. At y=(81u-1)/4, y+1=(81u+3)/4 has valuation exactly s. The first four steps are increasing, the next two even steps end at y>n, and the next s steps are increasing. Hence T^j(n)>n for 1<=j<=6+s, despite the two-sided meeting in seven steps. No fixed forward horizon uniformly certifies this subclass. This is an exact obstruction, not evidence of divergence.

## Replay

Run Python 3 on the following. The author ran these checks: 20,000 admissible (r,u) instances; nine explicit delayed families, through 262 forward steps. Finite replay supplements the symbolic proof.

```python
def T(x):
    return (3*x+1)//2 if x%2 else x//2

count=0
for r in range(1,17):
    for u in range(1,10000,2):
        if (3**r*u-1)%8!=4:
            continue
        n=2**r*u-1
        y=(3**r*u-1)//4
        z=(2*y-1)//3
        assert (2*y-1)%3==0 and z%2==1 and T(z)==y
        if r<=3 and n>1:
            assert y<n
        if r==4:
            assert y>n and 0<z<n
        if r>=5:
            assert z>n
        count+=1
assert count==20000
for s in [1,2,4,8,16,32,64,128,256]:
    m=2**(s+3)
    u=((2**(s+2)-3)*pow(81,-1,m))%m
    n=16*u-1
    x=n
    for _ in range(6+s):
        x=T(x)
        assert x>n
    y=(81*u-1)//4
    assert (y+1)%2**s==0 and (y+1)%2**(s+1)!=0
    z=(2*y-1)//3
    assert T(z)==y and z<n
print(count, "admissible cases; 9 delayed witnesses")
```

## Next exact gates

1. Obtain the current Principia Lean definitions, theorem and axiom report; map shortcut conventions explicitly (halvings counted before or after the odd shortcut).
2. Formalize Lemmas A and B in pinned Lean, and independently replay. No Lean binary was available for this run.
3. For r>=5, enumerate symbolic affine meeting certificates with increasing forward and inverse horizons, retaining exact congruence conditions and checking the least representative for strict descent. Seek a genuine induction on unresolved profiles, not bounded enumeration alone.
4. Only after a certified implication from the new target to full Collatz may a reduction be labeled certified. This note does not change the PP-0008 release catalog.
