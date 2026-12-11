# One-halving bridge: swapped forward contractions

2026-12-10. PP-0008 research supplement. Written arithmetic proofs and local exact regression; not Lean-certified or a solution claim. This concerns the PP-0008 bridge B(z), not identification with Principia's separate profile. Prior work: collatz-one-halving-affine-bridge-20261209.md and collatz-swapped-inverse-bridges-20261210.md. The direction here is direct forward transport to a smaller bridge, rather than inverse transport.

Let T be the shortcut map on positive integers, ~ be orbit meeting, and B(z) mean z~6z+1 for positive z=2 mod 3. The previous one-halving affine reduction gives unrestricted Collatz iff B holds on this domain (written proof, not independently Lean-certified).

## General grammar

For legal parity words P,Q of lengths a,b with p,q odd steps and constants C,D, their affine actions are
    F_P(x)=(3^p*x+C)/2^a,
    F_Q(x)=(3^q*x+D)/2^b.
A swapped forward transport satisfies F_P(z)=6*F_Q(6z+1)+1 identically on an arithmetic progression where both words are legal. Comparing coefficients gives the necessary and sufficient affine equations
    b=a+2,
    p=q+2,
    4*C=6*(3^q+D)+2^(a+2).
The new parameter w=F_Q(6z+1) has slope 3^(q+1)/2^(a+1) in z. If 3^(q+1)<2^(a+1), w is positive and smaller at the base, and w=2 mod 3, the transport contracts on its entire positive cylinder. The common legal domain can use period 2^(a+1): shifting z by that period preserves P, and shifting 6z+1 by six times it preserves Q. The w stride is 3^(q+1), so w mod 3 is constant. Intersect the source cylinder with z=2 mod 3. Then B(z) iff B(w), by invariance of orbit meeting under forward iteration and symmetry. At the least failing B parameter, such a contraction is impossible. This does not assert B(z) unconditionally without knowing B(w).

## Two explicit cylinders

1. z=246+256t, w=26+27t. P=0110110, Q=100010000.
   T^7(z)=157+162t=6w+1 and T^9(6z+1)=26+27t=w.
2. z=322+512t, w=17+27t. P=01010110, Q=1001000000.
   T^8(z)=103+162t=6w+1 and T^10(6z+1)=17+27t=w.

In both cases z=2 mod 3 iff t=2 mod 3, and w=2 mod 3 throughout. Equivalently the admissible source families are z=758+768k, w=80+81k and z=1346+1536k, w=71+81k. Both inequalities 0<w<z hold for all t>=0. The limiting contraction ratios are 27/256 and 27/512, independent of the original climb length. Neither source cylinder is in the previous templates z=14 mod16 or z=27 mod32. Overlap with other prior certificates is not audited; no historical novelty or disjoint coverage claim.

## Reproduce

The following standard-library Python proof checker verifies each step's affine parity and endpoint, then independently replays 43,690 concrete admissible cases (executed locally).

```python
def T(x):return (3*x+1)//2 if x%2 else x//2
def affine(x,d,k):
    p=''; trace=[(x,d)]
    for _ in range(k):
        assert d%2==0
        bit=x%2; p+=str(bit)
        x=T(x); d=d*(3 if bit else 1)//2
        trace.append((x,d))
    return p,trace
for z,d,w,s,a,b in [(246,256,26,27,7,9),(322,512,17,27,8,10)]:
    p,X=affine(z,d,a); q,Y=affine(6*z+1,6*d,b)
    assert X[-1]==(6*w+1,6*s) and Y[-1]==(w,s)
    for t in range(2,65536,3):
        n=z+d*t; m=w+s*t
        assert n%3==2 and m%3==2 and 0<m<n
        v=6*n+1
        for _ in range(a):n=T(n)
        for _ in range(b):v=T(v)
        assert n==6*m+1 and v==m
print('43690 regression cases passed')
```

The affine endpoint verification, with even slope at every step, proves the two identities on all lifts. The next high-value question is whether a recursive grammar of legal parity-word pairs can cover the entire residual bridge domain (or expose a permanent arithmetic obstruction), not whether a finite depth scan can be made larger. The general grammar above is for swapped forward transport only; retain other forward, inverse and mixed charts. Local Lean certification pending.
