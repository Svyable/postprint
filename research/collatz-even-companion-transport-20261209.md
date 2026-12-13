# PP-0008: exact even-companion transport and five bridge cylinders

Date: 2026-12-09 Chicago. Independent research supplement to the affine-bridge note in PR #12, inspected at 678079cedf14fd1dc3c28cb736c8288b820c08b7; branch advanced to 5817943b01e25f39411f6d20e0b498175dc7c0d2 (Lean CI addition) before this commit. No release metadata changes. Written elementary proofs and executed exact Python replay, not Lean-certified or an independent review. No novelty claim or Principia profile identification.

## 1. Spec and missing lemma

T is the shortcut Collatz map on positive integers, and x ~ y means their forward orbits meet at possibly unequal times. Use the existing exact reduction: unrestricted Collatz iff B(z) holds for every positive z=2 mod 3, where B(z) means z ~ 6z+1. If B fails, choose the least such z in this progression; this is NOT necessarily the least nonterminating Collatz origin.

The adjacent affine-bridge note gives transports into x ~ (x-1)/2 for two binary cylinders, with odd companion. Here the new target is an exact even-companion transport, which can remove a whole cylinder by descent in the bridge parameter rather than by extending a synchronous meeting horizon. Remaining missing lemma: cover the complement with valid, strictly descending transports or explicit meetings.

## 2. General even-companion transport theorem

Suppose positive z=2 mod 3 and positive w=2 mod 3 satisfy the exact orbit relations

    z ~ 2w+1,       6z+1 ~ w.

Then B(z) iff (2w+1) ~ w, by equivalence of orbit meeting. For even w, there is an exhaustive dichotomy:

* w=4t+2 (t>=0): T^3(2w+1)=3t+2=T^2(w), since the respective paths are 8t+5 -> 12t+8 -> 6t+4 -> 3t+2 and 4t+2 -> 2t+1 -> 3t+2. Thus B(z) holds.
* w=4t (t>=1): T^2(2w+1)=6t+1 and T^2(w)=t. Consequently B(z) iff B(t), with t=w/4=2 mod 3.

In particular if w<4z, then the second case strictly decreases the bridge parameter; neither case can occur at the least failing z. This does not assert unconditional coalescence in the second case: it is an exact induction reduction. No bound on later orbit length is needed.

For odd w, put x=2w+1=2^r u-1, r>=2, u positive odd, g=v2(3^r u-1). If g>=2, prior arbitrary-climb coalescence gives x ~ w. Otherwise g=1, and with z'=(3^(r-1)u-1)/4>0, z'=2 mod 3, the prior exact odd-run identity gives x ~ w iff B(z'). The required valuation and strict descent are

    r=1+v2(w+1),
    z'=(3^(r-1)*(w+1)/2^(r-1)-1)/4 < z.

The reduction remains valid even if 3 divides u: the inverse bijection from a least original origin needs the additional condition 3 not dividing u, but this forward transport does not. All inequalities retain the affine constants.

## 3. Five explicit certificates

Each row below gives a starting cylinder z=b mod M, shortcut words P from z and Q from 6z+1, and w=(Az+C)/D. A 1 denotes an odd shortcut; 0 denotes a pure halving.

| b | M | P | Q | A | C | D | r bound |
|---|---|---|---|---|---|---|---|
| 54 | 128 | 01101 | 1000100 | 27 | 14 | 64 | 6 |
| 55 | 256 | 111001 | 11010000 | 81 | 25 | 128 | 5 |
| 66 | 256 | 010101 | 10010000 | 27 | 10 | 128 | all (w even) |
| 107 | 256 | 110101 | 11000100 | 81 | 37 | 128 | all (w even) |
| 25 | 512 | 1011001 | 111000000 | 81 | 23 | 256 | all (w even) |

In every row, T^|P|(z)=2w+1 and T^|Q|(6z+1)=w. Proof: the words are legal at b (see replay). A perturbation by M preserves all the displayed input parities because M is divisible by 2^max(|P|,|Q|); the affine step formula multiplies the perturbation by 3 on odd steps and divides by two at every step. Composition yields precisely the displayed formulas; alternatively check both affine coefficients using the recurrence in the replay. In every row A is divisible by 3 and C/D=2 mod 3, so w=2 mod 3. All w are positive integers.

Rows 66, 107, 25 have even w at b and the change A*M/D is even. Each also satisfies w<4z for every positive z in its cylinder (A<4D and (4D-A)*b>C). Thus these three entire CRT cylinders are excluded from least bridge failure by section 2: if w=2 mod 4 the bridge is unconditional; if w=0 mod 4 it is exactly equivalent to a smaller bridge. This covers both halves of each cylinder, not just samples of one exit.

Rows 54 and 55 have odd w for every lift. Their g>=2 branch is excluded outright. For g=1, write R=6 or 5 respectively. The ratio (3/2)^(r-1) grows with r; hence it suffices to verify the inequality at R:

    [4*2^(R-1)*D - 3^(R-1)*A] z
       > 3^(R-1)*(C+D) - 2^(R-1)*D.

The left coefficients and right constants are respectively (1631,16906) and (1631,10345); the least positive representatives also satisfying z=2 mod 3 are 182 and 311. This proves strict descent on all these admissible cylinders with r<=R. The exact inequality can exclude further individual large-r cases, but no uniform closure of those cases is asserted.

Example: z=578 (row 66), w=122, x=245; the displayed words transport the bridge to 245 ~ 122 and the even-companion dichotomy gives a direct meeting. Example: z=107 (row 107), w=68, x=137; B(107) iff B(17), strictly decreasing the bridge parameter. The examples are not claims of historical novelty or otherwise unresolved global trajectories.

## 4. Exact remaining obligation

Let S be the previous restricted bridge frontier, further removing the three entire even-companion cylinders and the two odd-companion cylinders wherever the stated meeting or strict-decrease criterion applies. If every z in S satisfies B(z), unrestricted Collatz follows: the least failing z could satisfy none of the direct meeting or strictly decreasing equivalent-bridge conditions. Conversely unrestricted Collatz implies that restricted assertion. This retains both cycle and escape counterexamples. It does not prove B on S, assert that all descending transports necessarily terminate without the complement hypothesis, or assign a global percentage of progress.

Next highest-value target: make the even-companion transport available on the complementary binary cylinders, ideally through a symbolic normalization preserving w=2 mod 3 and w<4z rather than unbounded fixed-depth enumeration. An exact bridge transport to a larger z' cannot be treated as descent. Lean dependency order: orbit meeting equivalence, even-companion identities, parity-cylinder transport, concrete affine rows, then well-ordering implication.

## 5. Reproducible exact replay

Python 3, no dependencies. Observed counts per row over 2048 positive CRT lifts: (direct,descending,nondecreasing) = (1025,992,31), (1023,960,65), (1024,1024,0), (1024,1024,0), (1024,1024,0). These are separate finite regression checks, not population estimates or proof by sampling.

```python
from collections import Counter

rows=[
    (54,128,'01101','1000100',27,14,64,6),
    (55,256,'111001','11010000',81,25,128,5),
    (66,256,'010101','10010000',27,10,128,8),
    (107,256,'110101','11000100',81,37,128,5),
    (25,512,'1011001','111000000',81,23,256,7),
]
def T(x): return (3*x+1)//2 if x&1 else x//2
def walk(x,p):
    for c in p:
        assert x%2==int(c)
        x=T(x)
    return x
def affine(p):
    a,b,d=1,0,1
    for c in p:
        if c=='1': a,b=3*a,3*b+d
        d*=2
    return a,b,d
def v2(x):
    assert x>0
    return (x&-x).bit_length()-1

expected=[(1025,992,31),(1023,960,65),
          (1024,1024,0),(1024,1024,0),(1024,1024,0)]
for row,expect in zip(rows,expected):
    b,M,p,q,A,C,D,R=row
    a,e,d=affine(p); f,h,j=affine(q)
    assert a*D==2*A*d and e*D==(2*C+D)*d
    assert 6*f*D==A*j and (f+h)*D==C*j
    assert M%max(d,j)==0
    assert walk(b,p)==2*((A*b+C)//D)+1
    assert walk(6*b+1,q)==(A*b+C)//D
    zmin=next(z for z in range(b,b+3*M,M) if z%3==2)
    c=Counter()
    for k in range(2048):
        z=zmin+3*M*k; w=(A*z+C)//D; x=2*w+1
        assert (A*z+C)%D==0 and w%3==2
        assert walk(z,p)==x and walk(6*z+1,q)==w
        r=v2(x+1); u=(x+1)>>r; g=v2(3**r*u-1)
        if g>=2:
            assert walk(x,'1'*r+'00')==walk(w,'1'*(r-1)+'01')
            c['direct']+=1
        else:
            zz=(3**(r-1)*u-1)//4
            assert zz>0 and zz%3==2
            assert walk(x,'1'*r+'0')==6*zz+1
            assert walk(w,'1'*(r-1)+'00')==zz
            if r<=R: assert zz<z
            c['descending' if zz<z else 'nondecreasing']+=1
        if w%4==2: assert walk(x,'100')==walk(w,'01')
        if w%4==0: assert walk(x,'10')==6*(w//4)+1 and walk(w,'00')==w//4
    got=tuple(c[k] for k in ('direct','descending','nondecreasing'))
    assert got==expect
    print(b,M,got)
```

Certification status: local lean and lake commands were unavailable. The branch has a separate newly added Lean CI workflow; this note does not claim that workflow proves these five transports. The repository-root AGENTS.md and the prior cited policy blob could not be fetched through the connector (404); the adjacent research notes and user-specified research standard were followed. No existing file, release, or other contributor's work was overwritten.
