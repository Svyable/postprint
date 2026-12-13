# PP-0008: collapse and bridge across the one-halving frontier

Independent research supplement to 6cce04ff8bd999360afb27b50fc9cbfa07400230, PR #12. Elementary proof candidate and exact integer replay, not Lean-certified. No Principia equivalence or Collatz solution claim; no release metadata changes.

## 1. Collapse an arbitrary short-block chain in one formula

Use the shortcut T and the earlier arbitrary-climb coalescence lemma A. Suppose n=2^r u-1>1, r>=2, u positive odd, and g=v2(3^r u-1)=1. Set

    h=v2(3^(r-1)u-1) >= 2,
    w=(3^(r-1)u-1)/2^h (positive odd),
    k=floor((h-2)/2), m=3^(k+1)w.

The first odd endpoint y0=T^(r+1)(n)=(3^r u-1)/2 satisfies y0-1=3*2^(h-1)w. For any odd x, a block with exactly one odd step and one pure halving occurs iff x=1 mod 8. Its endpoint is F(x)=(3x+1)/4=1+3(x-1)/4. Thus for 0<=j<=k,

    T^(r+1+2j)(n)=y_j=1+3^(j+1)2^(h-1-2j)w.

Proof by induction: before j=k the power of two in y_j-1 is at least 3, so the two shortcut steps are legal and F divides that power by four while multiplying the odd coefficient by three. At j=k the exponent is 1 (h even) or 2 (h odd). Hence the run of (1,1) blocks is exactly k, not merely at least k. Positivity of w follows from r>=2; h>=2 follows from 3^r u=3 mod 4. All quantities are integers.

## 2. Bridge at the exit

If h is odd, y_k=4m+1 with m odd. Its next three shortcut steps are OEE: T(y_k)=6m+2, T²(y_k)=3m+1, T³(y_k)=(3m+1)/2=T(m). This proves the unconditional exact meeting

    T^(r+2k+4)(n)=T(m),     m=3^(k+1)w.

If h is even, y_k=2m+1 with m odd; its initial climb s=v2(y_k+1) is at least two. If its subsequent halving count is >=2, lemma A gives the exact meeting

    T^(r+1+2k+s+2)(n)=T^(s+1)(m).

These are sufficient conditions for termination of n whenever m terminates, without claiming forward descent. The remaining even-h, one-halving exit is explicitly NOT closed by this bridge. In particular, knowing m terminates does not imply that 2m+1 terminates in that exit.

## 3. Least-counterexample reductions

If n is a least positive nonterminating integer, both ordinary forward descent y_k<n and either certified meeting with m<n are impossible. In particular:

- h>=4r+2 is impossible: then k>=2r, and y_k-1=(3/4)^k(y0-1) <= (3/4)^(2r)(3/2)^r(n-1)=(27/32)^r(n-1)<n-1. The intermediate bound follows from y0-1=(3^r u-3)/2 <= (3/2)^r(2^r u-2) for r>=2,u>=1.
- Every odd h is excluded for 2<=r<=5: m=(y_k-1)/4 <= (3^r u-3)/8 < 2^r u-1 since (8*2^r-3^r)u>5 (the minimum coefficient over r=2,3,4,5 is 13).
- For r=4 and even h>=4, a multi-halving exit is excluded: k>=1, m=(y_k-1)/2 <= (81u*3-9)/16 <16u-1 since 13u>7.
- For r=2, h>=4 implies k>=1 and y_k<=y1=(27u-1)/8<n (u>=3 from g=1); h=3 is excluded by the odd-h bridge. Thus h=2.
- For r=3, h>=6 implies k>=2 and y_k<=y2=(243u+5)/32<n, since 13u>37 (u=1 has h=3, so admissible u=1 mod 4 is >=5 here). Odd h is already excluded. Thus h in {2,4}. In either case y_k<2n+1: y0=(27u-1)/2<16u-1=2n+1 for u>=1 (indeed 2n+1=16u-1). The low-envelope lemma then forces the exit to have exactly one halving.

A second independent compression concerns consecutive (2,1) blocks. These occur exactly at x=11 mod 16, and their map is G(x)=(9x+5)/8, so G(x)+5=9(x+5)/8. Two consecutive blocks occur iff n=123 mod 128: equivalently 128 divides n+5, which implies the legal first and second block congruences. Their endpoint z=(81n+85)/64. If z=1 mod 4, then T²(z)=(3z+1)/4=(243n+319)/256<n for n>=123. In this residue class, z=1 mod 4 iff n=123 mod 256. Therefore a least counterexample with two consecutive (2,1) blocks must lie in n=251 mod 256, and its third climb must have length >=2. This is a bridge across two one-halving boundaries, not an enumeration of the already closed two-halving class.

More generally put H=v2(n+5)>=4. The maximal consecutive (2,1) chain has length ell=floor((H-1)/3), with endpoint z+5=(9/8)^ell(n+5) and v2(z+5) in {1,2,3}. The exit valuation 1 means climb 1; valuation 2 means climb >=3; valuation 3 means climb 2 and g>=2. This follows directly by checking z+5 modulo 16; each legal G step reduces the valuation by 3. When ell<=5 the last exit type is impossible for a least origin: z<2n+1 because (2-(9/8)^ell)(n+5)>=2(2*8^ell-9^ell)>4 for ell=1,...,5, so lemma A supplies a smaller origin. This leaves explicitly named exit types and longer chains, rather than assuming a uniform finite horizon.

## 4. Reproducible integer replay

The script below constructs u by modular inversion, enforcing h exactly, rather than relying on chance samples of high valuations. It uses only Python integers.

```python
def T(n): return (3*n+1)//2 if n&1 else n//2
def it(n,j):
    for _ in range(j): n=T(n)
    return n
def v2(n):
    assert n>0
    return (n&-n).bit_length()-1

counts=[0]*8
for r in range(2,65):
    for h in range(2,129):
        mod=2**(h+1)
        u0=((1+2**h)*pow(3**(r-1),-1,mod))%mod
        for u in (u0,u0+mod,u0+3*mod):
            n=2**r*u-1; e=3**r*u-1
            assert v2(e)==1 and v2(3**(r-1)*u-1)==h
            k=(h-2)//2
            w=(3**(r-1)*u-1)//2**h
            m=3**(k+1)*w
            y=e//2
            assert it(n,r+1)==y
            for j in range(k):
                assert v2(y+1)==1 and v2(3*((y+1)//2)-1)==1
                y=it(y,2)
            assert y==1+2**(h-1-2*k)*m
            counts[0]+=1
            if h%2:
                assert y==4*m+1 and it(y,3)==T(m)
                counts[1]+=1
                if r<=5:
                    assert m<n
                    counts[6]+=1
            else:
                assert y==2*m+1 and v2(y+1)>=2
                s=v2(y+1); g=v2(3**s*((y+1)//2**s)-1)
                if g>=2:
                    assert it(y,s+2)==it(m,s+1)
                    counts[2]+=1
                    if r==4 and h>=4:
                        assert m<n
                        counts[7]+=1
            if h>=4*r+2:
                assert y<n
                counts[3]+=1
            if r==2 and h!=2:
                assert y<n or (h%2 and m<n)
                counts[4]+=1
            if r==3 and h not in (2,4):
                assert y<n or (h%2 and m<n)
                counts[5]+=1
assert counts==[24003,11907,5973,5490,378,375,756,98]
c=0
for n in range(123,2**20,128):
    y=it(n,3); z=it(y,3)
    assert v2(n+1)==v2(y+1)==2
    assert v2(9*((n+1)//4)-1)==v2(9*((y+1)//4)-1)==1
    if z%4==1:
        assert it(z,2)<n
        c+=1
assert c==4096
print(counts,c)
```

Observed exact replay: [24003,11907,5973,5490,378,375,756,98], 4096. Counts overlap; they are checks, not distinct theorem classes. The general (2,1) valuation-chain identity is a written deduction; the replay above specifically checks two consecutive such blocks. Lean unavailable in the execution runtime; no Lean build or axiom audit performed.

## 5. Remaining target

The exact implication is unrestricted Collatz iff termination of the old restricted origins satisfying all the additional necessary conditions here (least-counterexample argument). The strongest unresolved branch is even h with a one-halving exit, in particular r=2,h=2 and r=3,h in {2,4}; arbitrary longer climbs and chains remain. Prove a smaller-origin meeting for that branch, or an exact further reduction; do not treat m terminating as an implication without a meeting. Formalize the two block identities, integer inequalities and well-ordering bridge under a pinned Lean toolchain before labeling any reduction certified. Novelty and relation to Principia remain unverified.
