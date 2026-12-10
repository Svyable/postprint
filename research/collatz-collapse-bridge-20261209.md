# PP-0008: collapse homogeneous one-halving runs and bridge their boundaries

Date: 2026-12-09 (Chicago). Independent research supplement to [6cce04ff](https://github.com/Svyable/postprint/commit/6cce04ff8bd999360afb27b50fc9cbfa07400230), PR #12. Status: elementary proofs and bounded integer replay, not Lean-certified, independently reviewed, or a novelty claim. No changes to released paper or Principia profile assumptions.

## 1. Specification

T is the positive-integer shortcut Collatz map. Term(n) means some iterate reaches 1. If T^a(n)=T^b(m) then Term(n) iff Term(m). To exclude a least nonterminating origin it suffices to construct a positive m<n meeting n, not necessarily forward descent. All results below preserve both cycle and escape obligations.

Write an odd x=2^r u-1, u positive odd, r>=1, with g=v2(3^r u-1). A block consists of r odd steps then g even steps. Use the prior arbitrary-climb identity when g>=2. Remaining least-origin candidates have r>=2, g=1, n not 2 mod 3.

## 2. Exact collapse of homogeneous one-halving runs

For fixed r>=1 put D=3^r-2^(r+1), C=3^r-2^r, A(x)=Dx+C, and B_r(x)=(3^r(x+1)-2^r)/2^(r+1). For odd x>1, A(x) is nonzero and even. (For r=1, A(x)=1-x; for r>=2 both coefficients are positive.)

Lemma: x has block (r,1) iff v2(|A(x)|)>=r+2. Indeed A(x)=D(x+1)+2^r, with D odd and D=3^r mod 4. Divisibility by 2^(r+2) forces x+1=2^r u with u odd and Du+1=0 mod 4; conversely those conditions give the divisibility. Du=3 mod 4 is exactly g=1.

Direct expansion yields A(B_r(x))=3^r A(x)/2^(r+1). Consequently if d=v2(|A(n)|), then the maximal number of consecutive (r,1) blocks from odd n>1 is exactly k=floor((d-1)/(r+1)). After these blocks, y=T^((r+1)k)(n) satisfies

    2^((r+1)k) A(y) = 3^(rk) A(n).

The endpoint remains odd and >1: a (r,1) block from x>1 ends at an odd integer >1, because (3^r u-1)/2=1 would force r=1,u=1. The valuation at the endpoint is t=d-(r+1)k, in [1,r+1]. Since A(y)=D(y+1)+2^r:
- t<r implies v2(y+1)=t (shorter climb);
- t=r implies v2(y+1)>r (longer climb);
- t=r+1 implies v2(y+1)=r and 3^r u=1 mod 4 (same climb, g>=2).

No horizon search or probabilistic assumptions. The formula includes k=0. It does not imply a decrease when r>=2.

## 3. Bridge across an arbitrary initial (r,1) block

Let n=2^r u-1, r>=2, g=1, y=(3^r u-1)/2. Set d=v2(y-1)>=1 and k=floor((d-1)/2). The preceding lemma with r=1 collapses k consecutive (1,1) blocks to z=1+3^k(y-1)/4^k=T^(r+1+2k)(n). If d is even (d=2k+2), z=4q+1 with q=3^k(y-1)/4^(k+1) a positive odd integer. Then

    T(z)=6q+2, T^2(z)=3q+1, T^3(z)=(3q+1)/2=T(q).

Hence T^(r+2k+4)(n)=T(q). This crosses the original one-halving boundary, and excludes n whenever q<n. In particular for 2<=r<=5, q <= (y-1)/4 = (3^r u-3)/8 < 2^r u-1 since (8*2^r-3^r)u>5 in this range. No bound on the short-run length k is needed. For larger r the exact strict inequality is the certificate.

If d is odd (d=2k+1), z=3 mod 4, not 5 mod 8; this particular bridge does not apply. Nevertheless z<n is forward descent, and if its next block has g>=2 the earlier arbitrary-climb identity can be tested with m=(z-1)/2. Do not identify the failure of these sufficient tests with nontermination.

## 4. Bridge across growing (2,1) chains

Specialize section 2 to r=2, A(x)=x+5. Suppose k>=1 consecutive (2,1) blocks end at t=3 (same climb, g>=2). Equivalently v2(n+5)=3k+3. Write

    n=8^(k+1) w-5, y=8*9^k w-5, w positive odd.

The earlier coalescence at y produces m=(y-1)/2, with initial (1,1) block. Its next odd point is q=(3y-1)/8=3*9^k w-2. Directly, y=4v-1 where v=2*9^k w-1=1 mod 4, so T^4(y)=(9v-1)/4=T(q), q=(3v-1)/2 odd. Therefore

    T^(3k+4)(n)=T(q).

This construction is strictly smaller iff (8^(k+1)-3*9^k)w>3. It holds for ALL positive odd w and 1<=k<=8: directly evaluating the eight coefficients gives 37,269,1909,13085,84997,502829,2428309,5077565. At k=9 the coefficient is negative, so this particular q no longer suffices (not an obstruction to other certificates).

There is a further bridge for k=9 or 10 when w=1 mod 4. Then q=1 mod 4, and T^2(q)=z=(9^(k+1) w-5)/4. Thus T^(3k+5)(n)=z<n, since (4*8^(k+1)-9^(k+1))w>15, the coefficients for k=9,10 being 808182895 and 2978678759.

The homogeneous chain can therefore leave the earlier low envelope and still be excluded. This is not closure of all (2,1) profiles; terminal t=1 or 2 and longer growing runs remain to be attacked.

## 5. Reduction and next target

Let S consist of odd n>1 with r>=2,g=1,n not 2 mod 3, for which none of the strict smaller-origin tests in sections 3 and 4 holds (also exclude direct descent at their collapsed endpoints). By well ordering and transfer of Term at a meeting, [forall n in S, Term(n)] implies unrestricted Collatz; the converse is immediate. This is a reduction candidate, not a formal proof of Collatz. A cheap independent inverse test is n=4 mod 9: m=(8n-5)/9 is odd, positive and smaller for n>1 and T^3(m)=n. It can also be excluded; no novelty claimed for this elementary inverse test.

Highest-value missing lemma: mixed-run boundary bridge, especially when terminal valuation t=r forces a longer climb. For a fixed homogeneous run, the exact remaining residue and endpoint are already known; attack transitions between different r rather than repeat enumeration of g>=2. The k=9 example below only witnesses the limit of the direct q inequality, not a limit of coalescence.

## 6. Reproducible exact replay (Python 3)

```python
from collections import Counter
def T(n): return (3*n+1)//2 if n&1 else n//2
def it(n,k):
    for _ in range(k): n=T(n)
    return n
def v2(n):
    assert n
    n=abs(n)
    return (n&-n).bit_length()-1
def block(n):
    r=v2(n+1); u=(n+1)>>r; e=3**r*u-1; g=v2(e)
    return r,g,e>>g

c=Counter()
for r in range(1,17):
    D=3**r-2**(r+1); C=3**r-2**r
    for u in range(1,4096,2):
        n=2**r*u-1
        if n==1: continue
        d=v2(D*n+C); k=(d-1)//(r+1); t=d-k*(r+1)
        assert (k>0)==(block(n)[:2]==(r,1))
        y=n
        for _ in range(k):
            R,g,z=block(y); assert (R,g)==(r,1); y=z
        assert 2**((r+1)*k)*(D*y+C)==3**(r*k)*(D*n+C)
        assert it(n,(r+1)*k)==y and v2(D*y+C)==t
        R,g,_=block(y)
        if t<r: assert R==t
        elif t==r: assert R>r
        else: assert R==r and g>=2
        c['collapse']+=1; c['nonempty_runs']+=k>0
for r in range(2,65):
    for u in range(1,4096,2):
        n=2**r*u-1; R,g,y=block(n)
        if g!=1: continue
        d=v2(y-1); k=(d-1)//2
        z=1+3**k*((y-1)//4**k)
        assert it(n,r+1+2*k)==z
        if d%2==0:
            assert z%8==5
            q=(z-1)//4
            assert q>0 and q%2==1
            assert it(n,r+1+2*k+3)==T(q)
            c['even_valuation_bridge']+=1
            c['even_valuation_smaller']+=q<n
            if r<=5: assert q<n
        else:
            assert z%4==3
            c['odd_valuation_endpoint']+=1
            c['odd_valuation_descent']+=z<n
for k in range(1,9):
    for w in range(1,2048,2):
        n=8**(k+1)*w-5; y=8*9**k*w-5; q=(3*y-1)//8
        assert 0<q<n and q%2==1
        assert it(n,3*k)==y and block(y)[0]==2 and block(y)[1]>=2
        assert it(n,3*k+4)==T(q)
        c['r2_chain_bridge']+=1
k=9; n=8**(k+1)-5; y=8*9**k-5; q=(3*y-1)//8
assert q>n
print(dict(c)); print('k=9 witness:',n,y,q)
extra=0
for k in (9,10):
    for w in range(1,4096,4):
        n=8**(k+1)*w-5; y=8*9**k*w-5; q=3*9**k*w-2
        z=(3*q+1)//4
        assert q%4==1 and 0<z<n
        assert it(n,3*k+4)==T(q) and it(n,3*k+5)==z
        extra+=1
print('extended r2 chain bridge:',extra)
```

Observed: collapse 32767; nonempty_runs 16383; even_valuation_bridge 21507; even_valuation_smaller 1393; odd_valuation_endpoint 43005; odd_valuation_descent 216; r2_chain_bridge 8192. k=9 witness: 1073741819 3099363907 1162261465. Extended r2 chain bridge: 2048. Counts overlap across distinct experiments and are not a population estimate.

Certification gate: Lean/lake not present in runtime; no Lean build or axiom audit performed. Prove block formula, affine transport, valuation classification, bridge, and least-counterexample implication in that order when a toolchain is available. No novelty claim or release changes.
