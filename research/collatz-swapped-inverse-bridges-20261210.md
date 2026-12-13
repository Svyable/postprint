# PP-0008: swapped-endpoint inverse bridges

2026-12-10 Chicago. Independent supplement at base dd1521415a30a413c54040438d5f5f860507ac48. Elementary symbolic proof and executed exact-integer replay; not Lean-certified, independently reviewed or a priority claim. No release changes or identification with Principia's reported profile.

## Specification and attack

Let T be the shortcut Collatz map, ~ denote orbit meeting, and B(z) mean z~6z+1 for positive z=2 mod 3. Earlier affine-bridge note gives a prose equivalence to unrestricted Collatz. The least failing B parameter need not be the least nonterminating origin.

The previous 8/9 contraction requires a second companion relation and leaves odd z with r=v2(z+1)>=4 and g=v2(3^r*(z+1)/2^r-1)>=2 unresolved within z=26 mod 27. Instead invert both endpoints with their roles swapped. If positive w,z=2 mod 3 satisfy

    T^(d-2)(w)=6z+1,  T^d(6w+1)=z,  w<z,

then B(z) iff B(w) by orbit equivalence, and z is excluded from least failure. No auxiliary conjecture remains.

## Four shortest certificates found

Let w=w0+6144k, z=z0+6561k, k>=0. P and Q denote the legal shortcut parity words at w and 6w+1, respectively (1 odd, 0 even).

| w0 | z0 | P | Q |
|---:|---:|---|---|
| 959 | 1025 | 1111110110 | 110110100001 |
| 1307 | 1397 | 1101111110 | 110000111100 |
| 3743 | 3998 | 1111101110 | 110110010001 |
| 5630 | 6014 | 0111111110 | 100001111100 |

Proof for the first row: applying the displayed legal words at the base gives T^10(959)=6151=6*1025+1 and T^12(5755)=1025. The word P has 8 odds and Q has 6. The perturbation 6144k is divisible by 2^10, and its sixfold multiple is divisible by 2^12. Thus all input parities are preserved, and endpoints change by 3^8*6144k/2^10=6*6561k and 3^6*6*6144k/2^12=6561k, respectively. This proves the two identities for every k. The other rows have the same odd counts and verification applies verbatim, with their base values. All w0,z0 are 2 mod 3 and 0<w0<z0; z-w=(z0-w0)+417k>0. Each z0 is the least positive representative of its residue modulo 6561. All four entire ternary cylinders are therefore excluded from least failure, with no binary restriction.

The first cylinder lies in z=26 mod 27. Concrete previous residual example z=92879, w=86975, r=4, g=2. It is now strictly reduced by the first swapped-endpoint certificate. This is not evidence that it escaped every earlier certificate or that Collatz itself is near solution.

## General certificate and exact search specification

For a shortcut word P write its affine action (a x+c)/D, where D=2^len(P), a=3^odd(P), and the constants obey c<-3c+D on odd steps, D<-2D each step. For Q use (b x+e)/E. A swapped-endpoint transport with Q length d and P length d-2, and odd(P)=odd(Q)+2, requires exactly

    a E = 36 b D
    c E = 6(b+e)D + ED.

When these identities hold on a legal common origin cylinder, the endpoints obey T^len(P)(w)=6T^len(Q)(6w+1)+1. A perturbation of w by 2^(d-1) preserves both parity words, since P is shorter and the input of Q is 6w+1. Impose w=2 mod 3 by choosing w0 in 1..3*2^(d-1). Set z0=T^d(6w0+1), retain z0=2 mod 3, and let M=9b. Then

    w=w0+3*2^(d-1)k, z=z0+Mk.

Strict slope 6b>2^d ensures z>w (the intercept (b+e)/E is positive). If z0<=M the certificate covers its entire residue modulo M, otherwise the finite initial segment must be handled separately. The search only covers this particular two-clock swapped family; it is not a universal search for arbitrary orbit equivalences.

Executed search at d<=20: 522 raw admissible certificates, reduced to 243 disjoint entire ternary cylinders; 29 of those lie inside z=26 mod 27. Exact additional coverage within that progression (and separately within its former residual binary class by CRT): 2635/531441, about 0.496%, before overlaps with other research tracks. This is a limited but genuinely unconditional arithmetic filter on least failure, not a solution percentage. The 243 certificates were replayed on 1024 lifts each (248832 checks); 927 checked lifts lay inside the former residual, including the example above. No same-orientation contracting transport was observed in a separate d<=20 scan; no impossibility claim.

## Reproduce

Python 3 with NumPy. The vector scan uses int64, safe for L=20 (each intermediate is bounded by the initial value times (3/2)^20 plus a small geometric sum); all candidate affine equalities and replay use Python unbounded integers. Do not increase L without checking overflow and memory.

```python
import numpy as np
from fractions import Fraction
from collections import Counter

def T(x): return (3*x+1)//2 if x&1 else x//2
def path(x,d):
    p='';a=1;c=0;D=1
    for _ in range(d):
        bit=x&1;p+=str(bit);x=T(x)
        if bit:a,c=3*a,3*c+D
        D*=2
    return x,p,a,c,D
L=20
w=np.arange(1,2**(L-1)+1,dtype=np.int64)
x=w.copy();y=6*w+1
ax=np.zeros(len(w),dtype=np.int8);ay=ax.copy()
hist=[];certs=[]
for d in range(1,L+1):
    ox=x&1;oy=y&1;ax+=ox;ay+=oy
    x=np.where(ox,(3*x+1)//2,x//2)
    y=np.where(oy,(3*y+1)//2,y//2)
    hist.append((x.copy(),ax.copy()))
    if d>=3:
        xx,aa=hist[-3];period=2**(d-1)
        good=(aa[:period]==ay[:period]+2)&(xx[:period]==6*y[:period]+1)&(6*3**ay[:period].astype(np.int64)>2**d)
        for idx in np.flatnonzero(good):
            w0=int(w[idx]);w0+=period*((2-w0)*pow(period,-1,3)%3)
            z,Q,b,e,E=path(6*w0+1,d)
            xx0,P,a,c,D=path(w0,d-2)
            assert a*E==36*b*D and c*E==6*(b+e)*D+E*D and xx0==6*z+1
            M=9*b
            assert 0<w0<z and w0%3==2
            if z%3!=2:continue
            assert z<=M
            certs.append((M,z,w0,d,P,Q))
    if len(hist)>3:hist.pop(0)
assert len(certs)==522
unique=[]
for c in sorted(certs):
    M,z,*_=c
    if not any(M%m==0 and z%m==r%m and z>=r for m,r,*_ in unique):
        unique.append(c)
assert len(unique)==243
target=[c for c in unique if c[1]%27==26]
assert len(target)==29
assert sum((Fraction(27,c[0]) for c in target),Fraction(0))==Fraction(2635,531441)
surv=count=0
for M,z,w,d,P,Q in unique:
    for k in range(1024):
        zz=z+M*k;ww=w+3*2**(d-1)*k
        assert ww<zz and path(ww,d-2)[0]==6*zz+1 and path(6*ww+1,d)[0]==zz
        count+=1
        if zz%27==26 and zz%16==15:
            r=((zz+1)&-(zz+1)).bit_length()-1
            u=(zz+1)>>r
            if (3**r*u-1)%4==0:surv+=1
assert (count,surv)==(248832,927)
print(len(certs),len(unique),len(target),count,surv)
```

## Verdict and priority

No Lean binary in local runtime. Earlier audited conditional reduction does not certify these new statements. Formalize the two affine transport identities, their legality and the least-failure implication first. Then seek a compositional grammar for swapped paths or an obstruction to universal coverage; do not simply increase d. Present search provides only sparse additional coverage, including on the old residual, and no proof of the complement. Principia access failure remains distinct from invalidity; pinned external theorem and axiom output still needed.
