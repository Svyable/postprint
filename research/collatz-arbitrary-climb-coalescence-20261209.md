# PP-0008: arbitrary-climb meeting identity and remaining one-halving frontier

Date: 2026-12-09 (Chicago). Independent research supplement to commit 29805eff71a503d2cac18b541d670358b96475b4.
Status: elementary symbolic proof and finite exact replay; NOT Lean-certified, independently reviewed, or a novelty claim. No changes to released paper metadata. Principia's profile is neither assumed nor identified with ours.

## 1. Specification and high-leverage identity

Use the shortcut map T(n)=n/2 for even n, (3n+1)/2 for odd n, on positive integers. Let n=2^r u-1, r>=1, u positive odd. Set e=3^r u-1, g=v2(e). Thus T^r(n)=e, with r odd steps.

**Theorem candidate A (arbitrary-climb coalescence).** If g>=2, then m=(n-1)/2 is positive, m<n, and

    T^(r+2)(n) = T^(r+1)(m) = (3^r u-1)/4.

Proof. Since 3^r u=1 mod 4, 3^(r-1)u=3 mod 4. Hence e'=3^(r-1)u-1 is 2 mod 4 and z=e'/2 is positive odd. The first r-1 iterates of m=2^(r-1)u-1 follow the odd-run formula, ending at e' (when r=1 this is the empty run). One even step gives z and one odd step gives T(z)=(3^r u-1)/4. The n path takes r odd steps followed by two even steps to the same point. Positivity follows from e'>=2, and m<n. This proves the identity for every r, without a horizon search.

Equivalent local rewrite: for odd m, T(2m+1)=2T(m)+1; when m=2 mod 4, T^3(2m+1)=T^2(m). Transport the relation through the initial odd run, then coalesce at the first even m.

This eliminates the *entire* g=2 frontier (including r>=5), and every g>=2, in the least-counterexample formulation; it does NOT assert ordinary forward descent in a bounded horizon or eliminate every orbit visiting a two-halving block.

## 2. Exact remaining target and logical direction

Let Term(n) mean some iterate of T reaches 1. Meeting transfers Term in either direction. If a least positive nonterminating n exists, it is odd, n>1, and no smaller positive origin meets its orbit. By A it has g=1. If r=1, then T^2(n)=(3n+1)/4<n, so r>=2. Also n cannot be 2 mod 3, since the smaller positive odd origin (2n-1)/3 maps to n.

Thus define R(n) by n=2^r u-1, r>=2, u positive odd, 3^r u=3 mod 4, and n not 2 mod 3. Proving Term(n) for every positive n satisfying R(n) implies unrestricted Collatz by the least-counterexample argument. Conversely unrestricted Collatz implies that restricted assertion. This is an elementary reduction candidate, not a Lean-certified implication; it handles both cycle and escape counterexamples through nontermination, without assuming either excluded.

## 3. Propagation through the low orbit envelope

**Theorem candidate B.** If n is least positive nonterminating, then every odd orbit point x with n<=x<2n+1 has an initial odd climb followed by exactly one pure halving. Otherwise A supplies the smaller positive nonterminating origin (x-1)/2<n.

For initial g=1, r=2 or 3, the next odd point is y=(3^r u-1)/2, and n<=y<2n+1, since 3^r<4*2^r. Thus the next block must also have g=1.

For r=2, first g=1 implies u=3 mod 4 and u>=3. If the next climb length s=1, T^2(y)=(27u-1)/8<n because n-T^2(y)=(5u-7)/8>0. Hence s>=2. Equivalently y=3 mod 4, which forces u=7 mod 8 and n=27 mod 32. Therefore the r=2 least-counterexample branch is further narrowed to n=27 mod 32 with next g=1. This is a necessary condition, not sufficiency.

## 4. Exact replay (Python 3, no dependencies)

```python
def T(n):
    return (3*n+1)//2 if n&1 else n//2

def it(n,k):
    for _ in range(k):
        n=T(n)
    return n

count=exact2=0
for r in range(1,65):
    for u in range(1,4096,2):
        e=3**r*u-1
        n=2**r*u-1
        if e%4:
            continue
        m=(n-1)//2
        assert 0<m<n
        assert it(n,r+2)==it(m,r+1)==e//4
        count+=1
        exact2+=int(e%8==4)
assert (count,exact2)==(65536,32768)

c2=c3=0
for r in (2,3):
    for u in range(1,65536,2):
        e=3**r*u-1
        if e%4!=2:
            continue
        n=2**r*u-1
        y=e//2
        assert 1<y<2*n+1
        s=((y+1)&-(y+1)).bit_length()-1
        v=(y+1)//2**s
        if (3**s*v-1)%4==0:
            m=(y-1)//2
            assert 0<m<n and it(y,s+2)==it(m,s+1)
            c2+=1
        if r==2 and s==1:
            assert it(y,2)<n
            c3+=1
assert (c2,c3)==(16383,8192)
print(count, exact2, c2, c3)
```

Observed output: 65536 32768 16383 8192. Finite replay is supplementary, not certification.

## 5. Next gates

1. Pin a Lean toolchain; formalize the local odd transport, the local coalescence, the arbitrary climb identity, Term transport, and the well-ordering reduction. Run build and print axioms on the final implication; no proof placeholders.
2. Attack the one-halving chains inside the low orbit envelope, particularly r=2 with next climb >=2. Seek a coalescence that crosses the first one-halving boundary, rather than continuing to enumerate g>=2.
3. Extend the low-envelope criterion using independent inverse-origin certificates from PP-0008; any improvement must retain a strict smaller origin and exact implication.
4. Keep Principia separate. No public definition or global theorem is assumed.

Certification blocker: no Lean/lake in the current runtime, network unavailable for installation, connected MacBook offline. No build or axiom audit performed.
