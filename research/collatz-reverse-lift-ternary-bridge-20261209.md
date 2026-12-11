# PP-0008: reverse-lift bridge and ternary shielding

Date: 2026-12-09/10 (Chicago). Independent supplement to the arbitrary-climb and mixed-word notes in PR #12. Written proofs and executed exact arithmetic replay only, not a full Collatz solution, Lean certification, priority claim, or identification with Principia's profile. No release changes.

## 1. Spec: coalescence rather than descent

Use the shortcut map T and write x ~ y if some forward iterates meet. This is an equivalence relation and preserves reaching 1 in both directions. All conclusions below apply to a least positive nonterminating origin, regardless of whether the eventual behavior is a cycle or escape.

Write odd n=2^r u-1 (u positive odd) and g=v2(3^r u-1). Earlier PR #12 proves that g>=2 gives a meeting with (n-1)/2<n. Thus a least nonterminating n has r>=2, g=1, n not 2 mod 3. Retain all other exclusions in the branch.

## 2. Reverse the two-halving identity: a lift through the one-halving boundary

For any odd x with g=1 define L(x)=2x+1. This has climb length r+1 with the same u and at least two pure halvings, since 3^r u=3 mod 4 implies 3^(r+1)u=1 mod 4. The arbitrary-climb identity gives

    T^(r+3)(L(x))=T^(r+2)(x)=(3^(r+1)u-1)/4.

Hence L(x) ~ x. The usual odd sibling B(x)=4x+1 also satisfies T^3(B(x))=T(x) since T(B(x))=4T(x). Consequently B^j(x) and (when g=1) B^j(L(x)) belong to the same equivalence class for every j>=0. The affine formulas are

    B^j(x)=4^j x+(4^j-1)/3;
    B^j(L(x))=2*4^j x+(4^(j+1)-1)/3.

One elementary bridge: n=60 mod 81 gives m=(64n-33)/81, positive odd and smaller for odd n>1. Its first four accelerated odd exponents are (1,1,1,2), so T^5(m)=2n+1. When g=1 this meets n by L; when g>=2 the old identity already excludes n. This exact residue and inverse word are already in [Inverse minima and escape to smaller Collatz sources, Proposition 5](https://rstation.ai/problems/collatz/papers/1), so do not claim novelty. The point of this note is to use the lift at a *later* block boundary and to measure the limits of this entire inverse strategy.

## 3. Explicit bridge across the next block: r=2 and n=819 mod 2187

**Theorem candidate.** If odd n>1 starts with block (r,g)=(2,1) and n=819 mod 2187, then there is a positive m<n in its equivalence class.

Proof. Put y=T^3(n)=(9n+5)/8. We have n<y<2n+1 (n>=11). If y has g>=2, the earlier arbitrary-climb theorem gives (y-1)/2<n, so this case is closed.

Otherwise y has a single pure halving after its odd climb of length s. Hence L(y) ~ y, and z=B(L(y))=8y+5=9n+10 also meets n. Put

    m=(2048n+117)/2187.

The congruence n=819 mod 2187 is precisely integrality of this formula; 2048 is invertible modulo 2187. Since the numerator and denominator are odd, m is odd, and 0<m<n follows from 117<139n. Use the accelerated odd map U(x)=(3x+1)/2^v2(3x+1). The forward word of nine odd exponents

    w=(1,1,1,1,1,1,1,2,2)

has total division sum 11 and affine numerator 3^9 m+19427. Indeed the recurrence for its affine numerator is C <- 3C+2^K, K <- K+k. Substitution gives

    3^9 m+19427 = 2048(9n+10) = 2^11 z.

The inverse-word integrality lemma in section 4 proves that this is the *actual* word of m, not just a formal affine evaluation; thus T^11(m)=z. Transport the B and L meetings to obtain

    T^(s+16)(m)=T^(s+5)(n).

This excludes the entire indicated residue subclass of the r=2 frontier; no bound on s or later trajectories is needed. If y instead has g>=2 the earlier branch supplies the different smaller origin. In particular the surviving r=2 initial class n=27 mod 32 can be narrowed by excluding its CRT intersection with n=819 mod 2187, namely n=53307 mod 69984.

Example with both blocks (2,1): n=193275, y=217435, z=1739485, m=180991. Both origins meet; the old low-envelope g>=2 test does not fire at y. No assertion that these n lack other certificates. The specific 819 class was not found in the cited paper by text search; this is not an exhaustive priority check.

## 4. General finite affine certificate and exact coverage

A word w=(k_1,...,k_a) of positive accelerated exponents has total K=sum k_i and formal numerator 3^a m+C, where C starts at 0 and updates C<-3C+2^(previous K). Let y=A n+B be an allowed lift from section 2 (A a power of two). If

    2^K A < 3^a,
    n = (C*2^(-K)-B)*A^(-1) mod 3^a,

then m=(2^K(A n+B)-C)/3^a is integral. All inverses are legal: strip the last exponent using x=(2^k y-1)/3, whose numerator is divisible by 3 by the original congruence reduced modulo 3; its remaining congruence is exactly that for the shortened word, since powers of 2 are units modulo powers of 3. Induct backwards. The endpoint y is positive odd; at each legal inverse the state is positive odd, and its forward valuation is exactly k because the next state is odd. Hence T^K(m)=y. If m<n at the smallest positive odd representative n>1, the strict slope inequality preserves it throughout that odd cylinder (step 2*3^a), as well as positivity. For the L-lifts we apply the certificate only when g=1; all g>=2 candidates have already been excluded.

The script in section 6 enumerates all words with a<=12 and strict slope condition, and all lifts B^j and B^j L allowed by that condition. It retains disjoint ternary cylinders (coarser cylinders suppress finer ones). Exact coverage counts, expressed as classes mod 3^12, are:

    direct inverse words only      247889 / 531441
    direct plus allowed lifts      268653 / 531441
    incremental classes             20764 / 531441

These are arithmetic residue counts, not the proportion of actual counterexamples or mathematical difficulty removed. They do not subtract overlaps with forward/mixed-word/other PP-0008 exclusions. Because CRT allows each ternary class on a fixed admissible binary cylinder, the count is meaningful as a separate filter there. The finite search examined 68722 words and independently replayed 3123 retained whole-cylinder certificates at two representatives (including a g=1 representative). The slope/congruence proof, not the sampling, certifies the entire cylinders in written mathematics. The 819 class is not covered by any retained cylinder of precision at most seven in this initial-origin search; it is an example of a subsequent-boundary filter, not a claim about all higher-depth inverse certificates.

## 5. Shielding: why increasing the inverse depth alone cannot close this route

For every positive a, no contracting word (2^K A<3^a) from an allowed lift A n+B can have residue n=0 mod 3^a. For the identity lift, applying the required inverse congruence to n=0 would make the first inverse of 0 integral, impossible since (2^k*0-1)/3=-1/3. For every other lift 0<B<A and B is positive odd. If n=0 satisfies the congruence, run the same inverse word on B. The integrality lemma gives a positive odd integer m_0. But

    m_0=(2^K B-C)/3^a < B/A < 1,

a contradiction. Here C>0 for a>=1. Thus every odd n divisible by 3^D escapes all such strict-slope certificates of depth at most D, independently of its binary pattern; CRT supplies such n on any admissible binary cylinder. This simple lift-specific barrier is consistent with the substantially broader ternary shielding theorem in [Inverse minima and escape to smaller Collatz sources, Theorem 6](https://rstation.ai/problems/collatz/papers/1). It is not evidence of divergence.

**Remaining exact obligation:** prove every n satisfying the earlier least-counterexample predicate and escaping all certified bridges reaches 1. This implies unrestricted Collatz by least nontermination; the converse is immediate. The bounded ternary search is not an adequate universal method. Highest-leverage direction is to transport a mixed-run exit to a new coalescent pair whose fractional affine intercept changes the ternary obstruction, or prove a well-founded descent for the bridge parameter z in the independent affine-bridge note. Do not simply increase inverse-word depth and call it a solution.

## 6. Reproducible Python 3.8+ exact replay

Run the following without -O. Observed last lines:
    12 247889 268653 531441
    words 68722 selected certificates replayed 3123
    next block: old g>=2 closure, new bridge 513 511

```python
def T(x):
    return (3*x+1)//2 if x&1 else x//2

def it(x,k):
    for _ in range(k): x=T(x)
    return x

def v2(x):
    assert x>0
    return (x&-x).bit_length()-1

def block(x):
    r=v2(x+1); u=(x+1)>>r
    return r,v2(3**r*u-1)

def verify_word(m,word,y):
    x=m
    for k in word:
        assert x>0 and x&1 and v2(3*x+1)==k
        x=(3*x+1)>>k
    assert x==y

def words(a,extra,K=0,C=0,w=()):
    if a==0:
        yield K,C,w
    else:
        for k in range(1,extra+2):
            yield from words(a-1,extra-k+1,K+k,3*C+(1<<K),w+(k,))

def add(cov,a,r,w):
    if any(r%3**j in d for j,d in enumerate(cov[:a],1)):
        return False
    cov[a-1][r]=w
    return True

def count(cov,a):
    return sum(len(d)*3**(a-j) for j,d in enumerate(cov[:a],1))

def audit(depth=12):
    lifts=[]
    for j in range(depth+1):
        A=4**j; B=(A-1)//3
        if A*2**depth>=3**depth: break
        lifts.extend([(A,B,j,False),(2*A,A+B,j,True)])
    both=[{} for _ in range(depth)]; direct=[{} for _ in range(depth)]
    scanned=0
    for a in range(1,depth+1):
        p=3**a
        for K,C,w in words(a,p.bit_length()-1-a):
            scanned+=1; two=1<<K; sig=C*pow(two,-1,p)%p
            for A,B,j,lift in lifts:
                if A*two>=p: continue
                r=(sig-B)*pow(A,-1,p)%p
                n=r if r&1 else r+p
                if n<=1: n+=2*p
                num=two*(A*n+B)-C
                assert num%p==0
                m=num//p
                if not 0<m<n: continue
                cert=(A,B,j,lift,K,C,w)
                if A==1: add(direct,a,r,cert)
                add(both,a,r,cert)
        print(a,count(direct,a),count(both,a),p)
    checked=0
    for a,d in enumerate(both,1):
        p=3**a
        for r,(A,B,j,lift,K,C,w) in d.items():
            n=r if r&1 else r+p
            if n<=1:n+=2*p
            m=((1<<K)*(A*n+B)-C)//p
            assert (1<<K)*A<p and 0<m<n
            verify_word(m,w,A*n+B)
            n=r+((11-r)*pow(p,-1,16)%16)*p
            assert block(n)==(2,1)
            num=(1<<K)*(A*n+B)-C
            assert num%p==0 and 0<num//p<n
            x=n
            if lift:
                x=2*n+1
                assert it(x,5)==it(n,4)
            for _ in range(j):
                assert T(4*x+1)==4*T(x)
                x=4*x+1
            assert x==A*n+B
            verify_word(num//p,w,x)
            checked+=1
    print('words',scanned,'selected certificates replayed',checked)
    assert all(0 not in d for d in both)
    assert all(819%3**a not in d for a,d in enumerate(both[:7],1))
    return count(direct,depth),count(both,depth),checked,scanned

def next_block():
    c=[0,0]
    for t in range(1024):
        n=53307+69984*t
        assert block(n)==(2,1)
        y=it(n,3)
        assert y==(9*n+5)//8 and n<y<2*n+1
        s,g=block(y)
        if g>=2:
            m=(y-1)//2
            assert 0<m<n and it(y,s+2)==it(m,s+1)
            c[0]+=1
        else:
            num=2048*n+117
            assert num%2187==0
            m=num//2187
            assert 0<m<n
            z=8*y+5
            assert z==9*n+10
            verify_word(m,(1,)*7+(2,2),z)
            assert it(2*y+1,s+3)==it(y,s+2)
            assert it(z,3)==T(2*y+1)
            c[1]+=1
    print('next block: old g>=2 closure, new bridge',*c)
    return tuple(c)

if __name__=='__main__':
    assert audit()==(247889,268653,3123,68722)
    assert next_block()==(513,511)
```

Certification: no Lean or lake binary available in this runtime; no pinned Lean build, transitive axiom audit, or independent referee. Formalize orbit-meeting equivalence, L and B, inverse-word congruence and positivity, explicit 819 theorem, then least-counterexample implication. The Python audit is supplementary, not kernel certification.
