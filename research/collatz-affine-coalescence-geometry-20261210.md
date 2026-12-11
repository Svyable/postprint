# PP-0008: affine coalescence geometry

2026-12-10. Research proposal and elementary written proofs, not a claim of original priority or a Collatz solution. Upstream Principia pin 11eed2df36508618af4ec2a3df933af752e8d6d2. The definition-first inspiration is Alpöge's December 7 announcement; the underlying newly announced proofs are not available in full and no claim is made that this reproduces his undisclosed definition. Classical Collatz parity-vector, affine word, and predecessor-set mathematics is prior art (e.g. Applegate–Lagarias, https://arxiv.org/abs/math/0103054). Our proposed synthesis is to make affine coalescences the primary object and pull them back to the exact request incidence.

## 1. Definitions

T is the positive shortcut Collatz map. A coalescence chart C is (x0,dx,y0,dy,a,b), with positive origins and strides, satisfying for all t>=0:
    T^a(x0+dx*t)=T^b(y0+dy*t).
It is contracting if y0<x0 and dy<=dx. Define its domain, image, relative slope dy/dx, and clocks (a,b). Charts with dy=dx can contract by a strict additive displacement. The relation implies every invariant predicate agrees along the chart, regardless of termination. The concrete Lean draft PP0008Geometry.lean defines Chart, Valid, Covers, SmallerMeeting, Covered and proves candidate chart_sound, atlas_reduction, plus 36 parametric chart proofs. CI is configured to build and audit forty declarations; no successful run is asserted here.

Define a parity chart F(a,r), 1<=r<=2^a, as the exact image
    T^a(r+2^a*t)=e+3^u*t,
where e=T^a(r), u is the number of odd steps in the length-a parity word at r. Proof by induction on the word: the perturbation remains divisible by 2 before each step; at an even step it halves and at an odd step it is multiplied by 3 then halved. The chart family for a fixed a partitions positive integers, with r=2^a representing the zero class.

Define the **fiber product of parity charts** at their shared endpoint progression. For F(a,r)=(e,p) and F(b,s)=(f,q), p and q powers of three, their image progressions intersect iff e=f mod gcd(p,q). With m=lcm(p,q), let z be the least common endpoint at least max(e,f). The fiber product is
    x0=r+2^a*(z-e)/p,  dx=2^a*m/p,
    y0=s+2^b*(z-f)/q,  dy=2^b*m/q.
For all t>=0 these origins coalesce at z+m*t. The strict descent constraint is exactly
    (dx-dy)*t > y0-x0.
Its solution set is a tail, a finite prefix, all t, or empty. When a tail begins at t0, shift both origins by the corresponding strides. Every bounded-clock two-arm smaller meeting is in one such product: its two unique dyadic charts determine the pair, and its shared endpoint lies in their image intersection. This is a finite exact classification, not heuristic parity statistics. The Lean draft checks the soundness of 36 selected charts, not this completeness theorem.

Define a **descent atlas** A_L as the union of the domains of all strict descent products for a,b<=L (including finite exceptional prefixes). Its complement is the bounded-clock obstruction D_L. By strong induction, proving termination on D_L implies unrestricted Collatz; the converse is immediate. D_L decreases with L. More generally any collection of valid contracting charts gives the same reduction to its uncovered positive origins.

Composition: if the output-origin ray of chart C meets the source-origin ray of chart E, take their arithmetic fiber product in that middle variable. On it, the two equivalences compose, with relative slope the product of the original slopes. If both charts contract, the composite does too. This is an exact CRT-based way of synthesizing longer certificates without enumerating full trajectories; it preserves invariant predicates even though the two endpoint clocks may need to be enlarged.

## 2. Bridge to profinite arithmetic and request incidence

Ignoring a finite number of initial points, each chart domain is a cylinder mod 2^i*3^j. Its closure is clopen in X=Z_2 x Z_3. Define U_L as the union of those cylinders for the unbounded tails in A_L, and O_L=X\U_L. Finite exceptions are kept separately; the closure is not evidence that small excluded numbers satisfy descent. The U_L are increasing, O_L decreasing compact sets. Define the **asymptotic obstruction locus** O=inters_L O_L. Empty O would imply a finite L with O_L empty by compactness; all sufficiently large positive integers would then have smaller meetings, and checking the finite initial segment would imply Collatz. Nonempty O does NOT imply a positive integer counterexample or even a never-descending source: a profinite point need not be an actual positive integer. Its value is to separate local arithmetic obstructions to bounded chart covers from global termination.

For a Principia request ray r=(n,s,p,d), pull back O_L along t -> n+s*t, an affine map on X. This defines the **request obstruction locus** for that ray. If the intersection of all pullback loci is empty, some finite chart atlas covers its entire tail; the finite beginning must be separately certified. If this holds on all 18,822 rays, their requests can all be eliminated by the sound two-sided source filter of e9fb89b. This is a sufficient closing theorem, not established. The revised sparse set is exactly the parents of uncovered sources (optionally combined with forward pruning). Never reuse the old rank without proof.

A practical certificate: if an atlas has period H and covers a set U of residues, then the residues of n+s*t are exactly the class n mod gcd(H,s). A full ray tail is covered iff every residue in that class belongs to U. This replaces sampling a ray by a finite exhaustive congruence check.

## 3. Executed atlas census (L=10)

Enumerated 2,047 parity charts (sum of 2^a for 0<=a<=10). Exact fiber products: 212,492 valid unbounded ordered pairs, 49,980 distinct tail residue domains after retaining earliest start per modulus/residue, 36 after containment elimination. The 355 finite-prefix pairs with increasing relative slope contain 40 distinct positive sources; all 40 are already covered by the 36 tails. Thus the 36-chart atlas is exact for bounded two-arm smaller meetings at L=10, as established by the complete finite enumeration plus parity/fiber-product proof; enumeration completeness has not been Lean-certified.

Period H=746496=2^10*3^6. 728563 of its residues are covered, asymptotic density 728563/746496=0.9759770983367627. There is one initial gap in the periodic description: residue 1 mod4 starts at 5, not 1. Other selected charts begin at their least positive residue representatives. This is density of smaller-meeting certificates, NOT proved termination density or proximity to a solution.

All 36 charts replayed on t=0,1,2,12345,2^80 using exact arithmetic and parity guards (180 checks); the symbolic fiber product identity proves all lifts.

Pulled this exact atlas back to all 18,822 decoded request rays at the pinned source (digest matched in previous run). All source bases exceed 1. No whole ray is covered, 510 rays partially intersect the atlas, 18,312 rays are disjoint. This is the most instructive negative result: request sources were selected from a hard region, and high global certificate density does not translate into ray coverage. The two-sided source filter still removes individual parents:
- adjacent sample j=0..65535: 1,179 old sparse parents -> 1,157; 22 live request occurrences removed out of 1,187.
- smaller-parent sample: 11,668 -> 11,039; 1,327 live occurrences removed out of 13,719.
These are revised sparse counts, not additive to the original StepOn residual census.

Examples: forward-only chart x=39+256t -> y=38+243t; inverse-only chart x=433+729t <- y=303+512t; mixed chart x=1275+1296t, y=1007+1024t, a=4, b=10. The latter two have T^a(x)=T^b(y) with respective parity words ('','111101010') and ('1101','1111011100'). For the mixed chart the common image is 2153+2187t: T^4(1275)=2153 and the word 1101 has three odds. This gives a genuine mixed dyadic/ternary contracting domain.

## 4. Reproduction

The following standalone Python core (run locally for L=10) reconstructs the exact atlas and all finite-prefix exceptions. The ray audit uses the same decoder and inclusive pruning as the adaptive-wallet note. A separate BigInt JavaScript implementation executed the full table pullback and census, and agreed on atlas counts. Source paths and commits are pinned in the preceding notes.

```python
from collections import defaultdict
from math import gcd, lcm

def T(x): return (3*x+1)//2 if x%2 else x//2
L=10
cs=[]
for a in range(L+1):
    for r in range(1,2**a+1):
        e=r; p=1; w=''
        for _ in range(a):
            w+=str(e%2)
            if e%2:p*=3
            e=T(e)
        cs.append((a,r,p,e,w))
out={}; finite=set(); valid=finite_pairs=0
for a,r,p,e,w in cs:
    for b,s,q,f,v in cs:
        if (e-f)%min(p,q):continue
        m=max(p,q)
        N=2**a*(m//p); M=2**b*(m//q)
        residue=(e if p>=q else f)%m
        z=max(e,f); z+=(residue-z)%m
        x=r+2**a*((z-e)//p); y=s+2**b*((z-f)//q)
        if M>N:
            if y<x:
                finite_pairs+=1
                for h in range((x-y-1)//(M-N)+1):finite.add(x+N*h)
            continue
        if M==N and y>=x:continue
        if y>=x:
            h=(y-x)//(N-M)+1; x+=N*h; y+=M*h
        valid+=1; key=N,x%N
        if key not in out or x<out[key][0]:out[key]=(x,y,M,w,v)
selected={}; groups=defaultdict(dict)
for (m,r),row in sorted(out.items()):
    if any(m%d==0 and r%d in g and g[r%d][0]<=row[0] for d,g in groups.items()):continue
    selected[m,r]=row;groups[m][r]=row
def covers(n):return any(n>=row[0] and n%m==r for (m,r),row in selected.items())
assert (len(cs),valid,len(out),len(selected),finite_pairs,len(finite))==(2047,212492,49980,36,355,40)
assert all(covers(n) for n in finite)
H=lcm(*groups)
bits=bytearray(H)
for (m,r),row in selected.items():bits[r::m]=b'\1'*len(bits[r::m])
assert (H,sum(bits))==(746496,728563)
for (m,r),(x,y,d,w,v) in selected.items():
    for t in (0,1,2,12345,2**80):
        X=x+m*t; Y=y+d*t
        assert 0<Y<X
        for bit in w:
            assert X%2==int(bit);X=T(X)
        for bit in v:
            assert Y%2==int(bit);Y=T(Y)
        assert X==Y
print('atlas', len(selected), 'period', H)
```

For the ray pullback audit, for each source (n,s) use g=gcd(H,s) and count covered residues in n mod g; zero count is disjoint, H/g is full, otherwise partial. For pointwise pruning, replace the previous x%729==433 check with covers(x), using the exact same positive-source and bit-length pruning definitions. Do not interpret lack of coverage at finite L as a counterexample.

## 5. New research target

Instead of scaling L blindly, classify the inverse-limit request obstruction loci using mixed dyadic/ternary coordinates and compositional chart products. Establish a structural transport that reduces their obstruction complexity, or find a persistent profinite obstruction proving why finite charts cannot suffice. Formalize parity chart shift, fiber-product completeness, CRT pullback and the compactness statement; independently certify the upstream source rule and the new rank for the revised source filter. The finite Lean chart draft is committed and CI requested; actual successful kernel and axiom logs are still needed. No full conjecture is claimed.

