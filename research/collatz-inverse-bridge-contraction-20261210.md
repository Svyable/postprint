# PP-0008: reverse both endpoints of the bridge (8/9 contraction)

Date: 2026-12-10 Chicago. Independent supplement to PR #12, inspected at 9db68a996540ffb867b745e0142fcf3ba1964a6c. Written elementary proof and executed exact Python replay; not Lean-certified or independently reviewed. No priority claim, release changes, or identification with Principia's profile.

## Specification

T is the shortcut Collatz map on positive integers. x ~ y denotes a meeting of forward iterates at possibly unequal times. The adjacent affine-bridge note establishes the prose reduction: Collatz iff B(z) for every positive z=2 mod 3, where B(z) means z ~ 6z+1. If a bridge fails, let z be the least failing bridge parameter, not necessarily the least nonterminating origin.

## Contract both endpoints by reversing their walks

For any k>=1 set z=27k-1 and w=24k-1. Both are positive and 2 mod 3, and 0<w<z. Equivalently w+1=8(z+1)/9. Direct legal shortcut paths give

    w=24k-1 -> 36k-1 -> 54k-1=2z+1
    6w+1=144k-5 -> 216k-7 -> 324k-10 -> 162k-5=6z+1.

Thus B(w) iff (2z+1) ~ (6z+1), without any assumption on B(z). At least bridge failure z, B(w) holds by strict descent. Transitivity of ~ then yields B(z) iff C(z), where C(z) means z ~ 2z+1. In particular, proving C(z) under this least-failure hypothesis excludes z. It is not valid to claim B(w) alone implies B(z).

The identity was discovered by searching exact affine paths with reverse edges as well as forward edges, then simplified to the two displayed forward paths. The replacement of a factor 9 by 8 in z+1 is an inverse arithmetic contraction, not a heuristic orbit estimate.

## Exhaust the companion relation

If z=4a+2, T^2(z)=3a+2=T^3(2z+1), so C(z) holds outright.

If z=4a, T^2(z)=a and T^2(2z+1)=6a+1. Thus C(z) iff B(a); a=2 mod 3 and 0<a<z, so the companion holds at least failure.

If z is odd, write z=2^r u-1 with r>=1 and u positive odd; g=v2(3^r u-1). If g=1, 2z+1 has r+1 opening odd steps followed by at least two pure halvings, and the prior arbitrary-climb identity gives T^(r+2)(z)=T^(r+3)(2z+1). Thus C(z) holds.

If g>=2, set t=(3^r u-1)/4. The opening odd runs followed by their respective halvings yield T^(r+2)(z)=t and T^(r+2)(2z+1)=6t+1. Indeed 3^r u=1 mod 4, so the lifted origin has exactly one pure halving. Consequently C(z) iff B(t), with t positive and 2 mod 3. For r<=3 the inequality (4*2^r-3^r)u>3 proves t<z, because the coefficients are 5,7,5 respectively. For r>=4, 3^r>4*2^r and hence t>z; no descent is claimed there.

**Exact remaining obligation for this supplement:** exclude the least failing bridge z on the complement of the above sufficient conditions. In particular, within z=26 mod 27, only odd z with r>=4 and g>=2 survive this construction. Other notes may exclude additional inputs; no disjoint global coverage or solution claim. The inverse contraction does not itself close the surviving odd case. Its new target is a smaller bridge transport for t, or a different inverse factor that closes this residual class. Principia's actual definition is still unavailable to this research track.

## Exact replay

Python 3, standard library. Executed across 65,536 consecutive positive parameters in z=26 mod 27. Counts are separate finite regression results; proof of the whole subclasses is the symbolic argument above.

```python
from collections import Counter

def T(x): return (3*x+1)//2 if x&1 else x//2
def it(x,k):
    for _ in range(k): x=T(x)
    return x
def v2(x): return (x&-x).bit_length()-1

c=Counter()
for j in range(65536):
    z=26+27*j; w=(8*z-1)//9
    assert (8*z-1)%9==0 and 0<w<z and w%3==2 and w%2==1
    assert it(w,2)==2*z+1 and it(6*w+1,3)==6*z+1
    if z%4==2:
        assert it(z,2)==it(2*z+1,3)
        c['direct_even']+=1
    elif z%4==0:
        t=z//4
        assert t%3==2 and 0<t<z
        assert it(z,2)==t and it(2*z+1,2)==6*t+1
        c['even_reduce']+=1
    else:
        r=v2(z+1); u=(z+1)//2**r; g=v2(3**r*u-1)
        if g==1:
            assert it(z,r+2)==it(2*z+1,r+3)
            c['direct_odd']+=1
        else:
            t=(3**r*u-1)//4
            assert t%3==2 and it(z,r+2)==t and it(2*z+1,r+2)==6*t+1
            if r<=3: assert t<z
            else: assert t>z
            c['odd_reduce' if t<z else 'nondecrease']+=1
print(c,sum(c.values()))
```

Observed: direct_even=16384, even_reduce=16384, direct_odd=16384, odd_reduce=14336, nondecrease=2048, total=65536.

Lean/lake not installed locally. The earlier successful Lean audit of the PR does not certify this new supplement. Certification order: exact bridge reduction, two explicit reverse-transport paths, C(z) cases, least-failure elimination. Record pinned commit, exact theorem signature, build and axiom output once checked.
