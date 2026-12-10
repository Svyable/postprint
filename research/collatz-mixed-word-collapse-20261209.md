# PP-0008: collapse arbitrary repeated mixed one-halving words

2026-12-09 Chicago. Independent continuation of PR #12. This note extends the short (1,1) and repeated (2,1) formulas in the adjacent one-halving research notes; it does not duplicate their certificate enumeration. Written elementary proof and executed exact Python replay only, not Lean-certified, not a Collatz solution or historical priority claim. The release and Principia profile are unchanged.

## 1. Exact target and notation

Shortcut T(x)=x/2 for even x, (3x+1)/2 for odd x. Term(x) means a positive iterate (or the zero-th iterate) reaches 1. The target remains Term(x) for every positive x. A meeting with any smaller positive origin contradicts least nontermination, whether the orbit escapes or cycles.

For r>=1 define the formal affine block

    B_r(x)=(3^r x+3^r-2^r)/2^(r+1).

It is a legal (r,1) block iff the parity word O^r E is followed by O, i.e. r odd steps and exactly one pure even step. All claims below about iterating B_r require that legality; no rational formal iterate is substituted for an actual orbit.

Choose a nonempty word of positive climb lengths (r_1,...,r_l). Let R=sum r_i, D=sum(r_i+1), A=3^R, B=2^D. Composition of the affine blocks in order gives

    F(x)=(A x+C)/B,    C>0 odd.

Compute C recursively: start a=b=1,c=0; append r by (a,b,c) -> (3^r a, 2^(r+1)b, 3^r c+(3^r-2^r)b). Define q=A-B, a nonzero odd integer, and L(x)=q x+C. The word's shortcut parity string P has length D; append a final O to require the last halving count exactly one.

## 2. Arbitrary-word collapse theorem

The entire word is legal at a positive x iff

    L(x)=0 mod 2^(D+1).                                      (1)

Proof of necessity: the actual composition is F(x), and both x and F(x) are odd. Therefore Ax+C = B F(x) = B mod 2B and Bx=B mod 2B, giving (1).

For sufficiency, a prescribed parity string of length d corresponds to exactly one residue modulo 2^d. Here is an elementary proof by induction: two lifts of a residue modulo 2^j differ by 2^j, hence their first j parities agree; after those steps their difference is 3^a, where a counts the odd steps, so their j-th parity differs. Starting with the empty string proves the bijection. Choose a positive representative of the unique residue for P followed by O. Necessity puts it in (1), which also has a unique residue because q is odd. The residues therefore coincide. This proves sufficiency, including legality at every intermediate block.

Whenever the word is legal,

    L(F(x))=(A/B)L(x).                                      (2)

For a positive odd n with L(n)!=0, put H=v2(|L(n)|). The **maximal exact number of consecutive repetitions** is

    k=floor((H-1)/D),    t=H-kD in {1,...,D}.

Indeed (1) demands H>=D+1; each legal repetition lowers the valuation by D in (2). Induction gives

    z=T^(kD)(n),    L(z)=A^k L(n)/B^k,    v2(|L(z)|)=t.      (3)

No finite search horizon or growth hypothesis occurs. For L(n)=0, (1) and (2) give F(n)=n and the word repeats forever, so this branch is a periodic orbit. If n>1 it would be a nontrivial Collatz cycle (it cannot visit 1 and return to an odd n>1). This case is retained, not assumed impossible. If all r_i>=2 then A>B and L(n)>0, so it cannot occur for such a word.

## 3. Exact first-mismatch bridge

At the collapsed endpoint z, compare with the unique legal residue a modulo 2^(D+1). Since L(a) is zero mod 2^(D+1) and q is odd, v2(z-a)=t. Choose a positive representative; its first t parities agree with z. After t steps the difference is an odd integer, because it is 3^(number of odd steps) times (z-a)/2^t. Thus the next parity is **exactly the opposite** of P followed by O at position t (zero based).

Let d_i=sum_{j<=i}(r_j+1), d_0=0. Three possibilities:
- mismatch inside an odd climb (not its first step): the climb ends earlier;
- mismatch at the prescribed even step: the climb is longer;
- mismatch at position d_i for any 1<=i<=l: the preceding block has at least two pure halvings.

In the last case, set p=T^(d_(i-1))(z). The preceding arbitrary-climb coalescence lemma gives an explicit bridge m=(p-1)/2 to the original orbit:

    T^(kD+d_(i-1)+r_i+2)(n)=T^(r_i+1)(m).

Here p is an actual positive odd orbit point with at least two halvings, so m is positive. If p<2n+1, then m<n and least nontermination is impossible. This is an exact reduction based on the word, the initial linear valuation, and a finite prefix, not a proof that every word eventually gives a small bridge.

One can evaluate p without replaying the k repetitions: if the prefix ending at d_(i-1) has parameters A',B',C' (empty prefix 1,1,0), then

    p=(A' z+C')/B',    z=(A^k L(n)/B^k-C)/q.

All inequalities can therefore be checked using exact integer arithmetic. A sufficient test is the exact strict comparison A'z+C'<B'(2n+1). Do not silently drop constants in these affine comparisons.

## 4. Single arbitrary climb: complete exit trichotomy

For constant r>=2, q=3^r-2^(r+1)>0 and C=3^r-2^r. Equation (3) reduces to the repeated-(2,1) formula in the previous note when r=2 (L(n)=n+5).

At exit t in {1,...,r+1}, use L(z)=q(z+1)+2^r:
- t<r: v2(z+1)=t, a strictly shorter climb;
- t=r: v2(z+1)>=r+1, a strictly longer climb;
- t=r+1: v2(z+1)=r and the following halving count >=2. Indeed z+1=2^r u and L(z)/2^r=q u+1=2 mod 4, so 3^r u=1 mod 4.

This compresses arbitrary repetitions at any climb length and pins the next frontier. It does not establish a monotone descent in r: the longer-climb exit is real.

For the earlier (1,1) collapse after an initial (r,1), there is also a sharper valuation bound than h<4r+2 in the previous note. Write w=3^(r-1)u=1+2^h v and y=T^(r+1)(n). Let j_0 be the least j>=0 such that 3^(r+j)<2^(r+2j+1). If h>=2j_0+3, the short-chain formula gives the actual odd point

    z=1+(3/4)^j_0 (3^r u-3)/2 < n+2.

The remaining valuation of z-1 is at least 2, hence z=1 mod 4 whereas n=3 mod 4. Both odd and z<n+2 imply z<=n, and the distinct residues imply z<n. Thus a least origin satisfies h<=2j_0+2, with j_0 approximately r log(3/2)/log(4/3)-log(2)/log(4/3). The exact integer comparison, not the approximation, defines j_0. The existing odd-h bridge m=(z_exit-1)/4 can be stronger than this bound; no claim of optimality.

## 5. Obstruction: arbitrary long mixed expanding words are legal

For any chosen word and any prescribed k>=1, the congruence L(n)=2^(kD+t) mod 2^(kD+t+1) with 1<=t<=D has a unique odd residue, with arbitrarily large positive lifts. By the CRT one can also impose n=0 or 1 mod 3, so the elementary smaller odd predecessor obstruction does not rule them all out. By (3), exactly k repetitions are legal. When all r_i>=2, every odd block endpoint exceeds its start (B_r(x)-x=((3^r-2^(r+1))x+C)/2^(r+1)>0); the intermediate states also exceed the block start, except the initial state itself. Thus an arbitrarily long finite prefix can consist entirely of expanding one-halving blocks. This rules out a fixed forward horizon or a claim that every short periodic pattern must soon hit g>=2. It does not rule out a smaller inverse origin or prove nontermination.

Highest-leverage remaining step: establish a decreasing measure or an alternative smaller-origin meeting for the longer-climb and mixed-template mismatch exits, without relying on a uniform horizon or on the assumption that an orbit is divergent. For cycles, L=0 must remain a separate branch for contracting mixed words.

## 6. Exact replay

The following standard-library Python script constructs the exact initial valuation using modular inversion and checks the complete repeated word, the first mismatched parity, and the bridge whenever mismatch is an extra halving. It includes mixed words with contracting and expanding affine factors. The finite tests supplement the algebra, not a kernel certificate.

```python
from itertools import product
from collections import Counter

def T(n): return (3*n+1)//2 if n&1 else n//2

def it(n,k):
    for _ in range(k): n=T(n)
    return n

def v2(n):
    assert n
    return (abs(n)&-abs(n)).bit_length()-1

def spec(rs):
    a,b,c=1,1,0
    word=[]; ends=[]
    for r in rs:
        a,b,c=3**r*a,2**(r+1)*b,3**r*c+(3**r-2**r)*b
        word += [1]*r+[0]; ends.append(len(word))
    return a,b,c,word+[1],ends

stats=Counter()
for size in range(1,5):
    for rs in product(range(1,5),repeat=size):
        a,b,c,word,ends=spec(rs); d=len(word)-1; q=a-b
        assert b==2**d and q%2
        for ell in (1,2,3,8):
            for t in range(1,d+1):
                H=ell*d+t; mod=2**(H+1)
                n=((2**H-c)*pow(q,-1,mod))%mod
                if n==0: n+=mod
                assert n>0 and v2(q*n+c)==H
                z=n
                for j in range(ell):
                    for bit in word[:-1]:
                        assert z%2==bit; z=T(z)
                    assert z%2==1
                assert q*z+c==a**ell*(q*n+c)//b**ell
                assert v2(q*z+c)==t
                p=z; pre=z
                for i in range(t):
                    if i in [0]+ends[:-1]: pre=p
                    assert p%2==word[i]; p=T(p)
                assert p%2!=word[t]
                if t in ends:
                    r=rs[ends.index(t)]
                    m=(pre-1)//2
                    assert m>0 and it(pre,r+2)==it(m,r+1)
                    stats['extra-halving exits']+=1
                stats['periodic exact exits']+=1
        stats['words']+=1
print(dict(stats))

cs=Counter()
for r in range(2,65):
    a,b,c,word,ends=spec((r,)); q=a-b; d=r+1
    for ell in (1,2,5,20):
        for t in range(1,d+1):
            H=ell*d+t; mod=2**(H+1)
            n=((2**H-c)*pow(q,-1,mod))%mod
            z=it(n,ell*d)
            assert v2(q*z+c)==t
            s=v2(z+1)
            if t<r: assert s==t; cs['shorter climb']+=1
            elif t==r: assert s>r; cs['longer climb']+=1
            else:
                assert s==r and v2(3**r*((z+1)//2**r)-1)>=2
                cs['extra halvings']+=1
print(dict(cs))
```

Observed output:
```
{'periodic exact exits': 17528, 'extra-halving exits': 5008, 'words': 340}
{'shorter climb': 8064, 'longer climb': 252, 'extra halvings': 252}
```

Separately the short-chain and synchronous bridge replay independently reproduced the neighboring note's 787 cylinders through depth 18 (6882/65536 residues). Those are overlapping prior work and are not claimed as new in this commit. Local Lean/lake unavailable; no Lean build, axiom audit or independent review. Full Collatz remains unproved.
