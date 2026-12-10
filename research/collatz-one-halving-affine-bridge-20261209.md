# PP-0008: collapse to an affine bridge, and recursive transport across one halving

Independent research supplement to `6cce04ff8bd999360afb27b50fc9cbfa07400230` (PR #12). Elementary symbolic proof and finite exact-integer replay, not Lean-certified, independently reviewed, or a novelty claim. No claim of equivalence to Principia's undefined profile. No release changes.

## 1. Spec: orbit meeting and exact remaining frontier

For positive integers let T be the shortcut Collatz map. Write x ~ y when there are nonnegative i,j with T^i(x)=T^j(y). This is an equivalence relation: two meetings sharing an orbit can be transported forward to the later meeting. Replacing either origin by any forward iterate preserves ~ in both directions. In particular x ~ 1 iff an iterate of x reaches 1 (the orbit of 1 is 1,2,1,...). Thus this is a nontermination reduction, not a divergence-only reduction.

Use the preceding note's arbitrary-climb coalescence for g>=2. Any least positive nonterminating n is odd, >1, has n=2^r u-1 with positive odd u, r>=2, 3^r u=3 mod 4, and n!=2 mod 3. The last condition follows from the smaller odd predecessor (2n-1)/3 when n=2 mod 3; it is equivalent to 3 not dividing u. The r=1 case descends or is covered by g>=2.

## 2. Exact one-halving bridge and bijection

For such n set m=(n-1)/2 and z=(3^(r-1)u-1)/4. Since 3^r u=3 mod 4, the numerator defining z is divisible by 4; r>=2 ensures z>0. The first r odd steps on n end at 3^r u-1, and one halving gives 6z+1. The first r-1 odd steps on m end at 4z; two halvings give z. Thus

    T^(r+1)(n)=6z+1,    T^(r+1)(m)=z,
    n ~ m  iff  6z+1 ~ z.

Also 4z+1=3^(r-1)u, so z=2 mod 3. Conversely for every positive z=2 mod 3, set

    r=1+v3(4z+1),    u=(4z+1)/3^(r-1),    n=2^r u-1.

Then r>=2, u is positive odd and not divisible by 3, and 3^r u=12z+3=3 mod 4. This inverts the map n -> z exactly. In particular the full remaining starting-point class is in bijection with one arithmetic progression, with no bound on r.

Define B(z) := (z ~ 6z+1). The following are equivalent:
* unrestricted Collatz;
* for every positive z=2 mod 3, B(z);
* for every positive z=2 mod 3, Term(z) implies Term(6z+1);
* every positive integer y=13 mod 18 terminates.

Proof: Collatz implies all three restricted assertions. If either bridge assertion holds, a least nonterminating n in the class above yields a terminating smaller m and therefore terminating z, and the assertion then forces n to terminate. If the progression assertion holds, n's forward image 6z+1=13 mod 18 terminates directly. All converses follow by contradiction via least n. These are exact logical reductions, NOT proofs of the restricted assertions.

## 3. Two infinite transport families, no horizon search

For an odd x=2^a v-1 (v positive odd) write w=(x-1)/2 and h=v2(3^a v-1). Below, both templates have a>=2 and x=1 mod 3 when z=2 mod 3; hence 3 does not divide v. Define F(x)=(3^(a-1)v-1)/4 only in the h=1 case. Section 2 applies to x, giving x ~ w iff B(F(x)), with F(x)>0 and F(x)=2 mod 3. If h>=2, the preceding note gives x ~ w outright.

### Template A: z=14 mod 16

Take x=z/2, w=(z-2)/4. Then x=2w+1, a=v2(x+1)>=3, w=3 mod 4, and

    T(z)=x,
    T^5(6z+1)=(9z+2)/16=T^2(w).

Indeed the first odd shortcut on 6z+1 gives 9z+2, divisible by 16; then four halvings give the middle expression. The two odd shortcuts on w give (9w+5)/4, the same expression. Consequently B(z) iff x ~ w. If h>=2, B(z) holds with an explicit meeting T^(a+3)(z)=T^(a+4)(6z+1). This covers unbounded a (take any a>=3 and positive odd v with 3^a v=1 mod 4 and 3 not dividing v, and z=2(2^a v-1)=2 mod 3 when 2^a v=2 mod 3; compatible conditions by CRT).

If h=1, B(z) iff B(F(x)). For a<=7, F(x)<z, since

    F(x)=3^(a-1)(z+2)/2^(a+3)-1/4
        <=729(z+2)/1024-1/4 < z  (z>=14).

The coefficient increases with a and is maximized at a=7.

### Template B: z=27 mod 32

Take x=(9z+5)/8 and w=(9z-3)/16. Then x=2w+1, w odd, a=v2(x+1)>=2, and

    T^3(z)=x,
    T^6(6z+1)=(27z+7)/32=T(w).

The z path takes two odd shortcuts then one halving. The other path takes two odd shortcuts to (27z+7)/2, divisible by 16, then four halvings. The right hand equality follows from odd w. Consequently B(z) iff x ~ w. If h>=2, B(z) holds with T^(a+5)(z)=T^(a+6)(6z+1). If h=1, B(z) iff B(F(x)), and for a<=5,

    F(x)=3^(a-1)(9z+13)/2^(a+5)-1/4
        <=81(9z+13)/1024-1/4 < z  (z>=27).

The coefficient is maximized at a=5.

Both templates are exact orbit equivalences, not just finite search certificates. The h=1 branches transport an unresolved bridge to a new bridge with the same arithmetic specification; h>=2 closes the bridge immediately.

## 4. Collapse the bridge frontier by least failure

If any B(z) fails for positive z=2 mod 3, choose the least such z. It cannot be in template A with h>=2 or with h=1 and a<=7; it cannot be in template B with h>=2 or with h=1 and a<=5. In both h=1 low-a cases the bridge is equivalent to a strictly smaller B(F(x)), contradiction. Therefore it suffices to prove B(z) on the complement of those excluded cases, by least failure. This reduction is in the correct direction (restricted B implies unrestricted B implies Collatz); it does not assert B(z) for every descending transport input without an induction hypothesis. One may additionally exclude any h=1 instance for which F(x)<z by the same argument, using the exact inequality rather than the sufficient a bounds. The remaining cases include z outside both templates and large-climb nondecreasing transports. Least failing bridge parameter z need not correspond to the least nonterminating n; do not combine their minimality assumptions.

## 5. Exact replay (Python 3, no dependencies)

```python
def T(x):
    return (3*x+1)//2 if x%2 else x//2

def it(x,k):
    for _ in range(k): x=T(x)
    return x

def val(x,p):
    assert x>0
    k=0
    while x%p==0: x//=p; k+=1
    return k

def block(x):
    a=val(x+1,2); v=(x+1)//2**a
    return a,v,val(3**a*v-1,2)

def F(a,v): return (3**(a-1)*v-1)//4

bijections=0
for z in range(2,65536,3):
    a=1+val(4*z+1,3); v=(4*z+1)//3**(a-1)
    x=2**a*v-1; w=(x-1)//2
    assert block(x)==(a,v,1) and x%3!=2 and 0<w<x
    assert F(a,v)==z and it(x,a+1)==6*z+1 and it(w,a+1)==z
    bijections+=1

for label,start,step,k,p,q,limit in [('A',14,16,1,5,2,7),('B',27,32,3,6,1,5)]:
    closed=recursive=descending=0
    for z in range(start,2**18,step):
        if z%3!=2: continue
        x=it(z,k); w=(x-1)//2
        a,v,g=block(x)
        assert x%3==1 and a >= (3 if label=='A' else 2)
        assert it(6*z+1,p)==it(w,q)
        if g>=2:
            assert it(z,k+a+2)==it(6*z+1,p+a+1-q)
            closed+=1
        else:
            zz=F(a,v)
            assert zz%3==2 and it(z,k+a+1)==6*zz+1 and it(6*z+1,p+a+1-q)==zz
            recursive+=1
            if a<=limit:
                assert zz<z
                descending+=1
    print(label,closed,recursive,descending)

for a in range(3,65):
    for v in range(1,128,2):
        x=2**a*v-1; z=2*x; w=(x-1)//2
        assert z%16==14 and it(6*z+1,5)==it(w,2)
        if (3**a*v-1)%4==0:
            assert it(z,a+3)==it(6*z+1,a+4)
print('bijections',bijections,'parameter checks',62*64)
```

Observed in local Python replay:

```
A 2730 2732 2646
B 1364 1367 1280
bijections 21845 parameter checks 3968
```

Columns: unconditional meetings, recursive transports, and the subset of recursive transports verified strictly descending under the sufficient a bounds. The parameter checks include inputs outside the restricted progression and demonstrate arithmetic identities only, not proof by enumeration.

## 6. Certification and next exact target

No Lean/lake executable in the current runtime, no Lean build or axiom audit performed. Pin the Lean specification for positive shortcut iteration, meeting equivalence and its invariance, arbitrary-climb meeting, exact bridge bijection, both transport identities, and least-failure reduction; compile and audit before treating any result as certified. The next attack is a decreasing bridge transport on the complement in section 4, or a well-founded ranking that also absorbs nondecreasing transports. Do not merely enumerate two-halving blocks or assert every bridge terminates. No historical priority or independent referee review claimed.
