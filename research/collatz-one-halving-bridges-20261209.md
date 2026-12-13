# PP-0008: one-halving bridge certificates

Date: 2026-12-09 (Chicago). Follow-up to 6cce04ff8bd999360afb27b50fc9cbfa07400230.
Status: elementary algebra and executed exact Python replay; not Lean-certified, not a novelty claim, not a Collatz proof. Principia remains separate.

## Spec

T is the shortcut map. For n=2^r u-1, r>=1, u positive odd, put w=3^(r-1)u. The remaining g=1 branch means w=1 mod 4. The smaller origin m=(n-1)/2 satisfies

    T^r(n)=3w-1; T^(r-1)(m)=w-1.

Assume n>1 so that m is positive; n=1 itself has g=1 and is already terminating. To bridge, find equal-length parity words P,Q with corresponding iterates from 3w-1,w-1 meeting. If w is in a fixed residue modulo 2^k, both k-step words are fixed, and each affine iterate has form (A*x+B)/2^k, where A=3^(number of odd steps), B is an integer. For word bit i (zero-based), update (A,B) to (3A,3B+2^i) on odd, unchanged on even. The exact universal certificate equations are

    3 A_P=A_Q, B_P-A_P=B_Q-A_Q.

Then T^(r+k)(n)=T^(r-1+k)(m), so n cannot be the least nonterminating origin. For a uniform affine meeting at unequal suffix lengths the slopes force the lengths equal (unique prime factorization); the synchronous search does not miss such universal identities for these two fixed suffix origins. It does not exhaust all possible smaller origins or pointwise meetings.

## A bridge across two consecutive one-halving blocks

For w=1757 mod 2048, P=01101000001 and Q=00111001100 (0 even, 1 odd). Both words are valid on the entire cylinder, as verified at its least representative; parity is invariant under adding 2^11 to w for these 11 steps.

    T^11(3w-1)=(81(3w-1)+1162)/2048
    T^11(w-1)=(243(w-1)+1324)/2048
              =(243w+1081)/2048.

The original n path contains the initial r odd steps, one halving, two odd steps, one halving, then another odd step. Thus the bridge crosses two one-halving boundaries. For every r>=1 with admissible u this is a smaller-origin meeting. Such u exist for each r by invertibility of 3 modulo 2048, and can be chosen not divisible by 3.

This is not merely the earlier low-envelope criterion. For r>=12, n/w=2^r/3^(r-1)-1/w. Every point of the 11-step original suffix is at least (81/1024)w-1, which exceeds 2n+1 since 2*2^r/3^(r-1)<81/1024. The initial climb is increasing and its odd tails have g=1. Hence neither direct forward descent nor the prior low-envelope g>=2 test fires along this prefix. Example r=12,u=263,w=46589661,n=1077247,m=538623; both suffix paths meet at 5527973. Minimum original suffix value 3685315 exceeds 2n+1=2154495. This is incremental leverage relative to those tests on this prefix only, not a claim the origin is otherwise unresolved globally.

## Collapse count

The exact cylinder search through k=18 finds 787 prefix-disjoint certificates covering 6882 of 65536 residues w=1 mod 4 (10.5011% of this residue space, NOT 10.5% of Collatz difficulty or counterexamples). Depth histogram: 8:1, 9:2, 10:3, 11:6, 12:10, 13:17, 14:31, 15:56, 16:105, 17:194, 18:362. Among w=1 mod 8, covered 3829/32768; among w=5 mod 8, covered 3053/32768. Overlap with previous closure tests is not subtracted. Certificates have arbitrary-lift algebraic proofs, not just sampled numerical trajectories.

## Reduction to full Collatz

Define R18(n) as the previous least-counterexample predicate (odd n>1, r>=2, w=1 mod4, n not 2 mod3), excluding every cylinder in the exact 18-step certificate list. If every n satisfying R18 terminates, then unrestricted Collatz follows by well-ordering: a least nonterminating origin satisfies the old predicate and cannot have any certified bridge to a smaller origin. Conversely unrestricted Collatz implies the restricted statement. This is an elementary conditional implication, not formal certification. Both nontrivial cycles and divergence remain covered as nontermination.

## Structural obstruction and next target

No fixed synchronous horizon H for this fixed pair of origins can close the entire g=1 branch. Choose w>1 with w=1 mod 2^(H+2), and w divisible by 3^(r-1) but not 3^r (CRT). For 0<=j<=H, T^j(w-1)=(w-1)/2^j, whereas T^j(3w-1)>=(3w-1)/2^j > T^j(w-1). Consequently bounded synchronous extension alone cannot provide universal closure. This is not evidence that the paths never meet, nor does it rule out other origins or asynchronous pointwise meetings.

Highest-value next target: a smaller-origin bridge that depends on the next odd-climb valuation, rather than a fixed pair and fixed search horizon; or prove an induction invariant across successive unresolved cylinders. No further brute-force horizon escalation until this structural bottleneck is addressed.

## Reproduction

Python 3, standard library only. Save the following as bridge.py and run python3 bridge.py.

```python
from collections import Counter

def affine(word):
    a,b=1,0
    for i,c in enumerate(word):
        if c=='1': a,b=3*a,3*b+2**i
    return a,b

def step(x): return (3*x+1)//2 if x%2 else x//2

def enumerate_bridges(K):
    M=1<<K; leaves={}
    for a in range(1,M,4):
        A,B=3*M,3*a-1; C,D=M,a-1;p=q=''
        for j in range(1,K+1):
            p+=str(B%2);q+=str(D%2)
            if B%2:A,B=3*A//2,(3*B+1)//2
            else:A,B=A//2,B//2
            if D%2:C,D=3*C//2,(3*D+1)//2
            else:C,D=C//2,D//2
            if A==C and B==D:
                key=(j,a%(1<<j))
                assert leaves.setdefault(key,(p,q))==(p,q)
                break
    return leaves

def audit(leaves,K):
    seen=set(); hist=Counter(); counts=Counter()
    for (k,a),(p,q) in sorted(leaves.items()):
        assert a%4==1 and 0<a<2**k and len(p)==len(q)==k
        x,z=3*a-1,a-1
        for c,d in zip(p,q):
            assert x%2==int(c) and z%2==int(d)
            x,z=step(x),step(z)
        A,B=affine(p);C,D=affine(q)
        assert 3*A==C and B-A==D-C and x==z
        for b in range(a,1<<K,1<<k):
            assert b not in seen;seen.add(b)
        hist[k]+=1;counts[a%8]+=1<<(K-k)
    return len(seen),dict(sorted(hist.items())),dict(counts)

K=18; L=enumerate_bridges(K)
assert L[(11,1757)]==('01101000001','00111001100')
assert len(L)==787 and audit(L,K)[0]==6882
print(len(L),audit(L,K))
```

Observed replay: 787 (6882, {8: 1, 9: 2, 10: 3, 11: 6, 12: 10, 13: 17, 14: 31, 15: 56, 16: 105, 17: 194, 18: 362}, {1: 3829, 5: 3053}). Prior arbitrary-climb replay also independently rerun: 65536 32768 16383 8192. No Lean or lake binary present in this runtime. No build or axiom audit performed. Release metadata unchanged.
