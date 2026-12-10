# PP-0008 / Principia handoff: adjacent-pair valuation collapse

2026-12-10. Pinned upstream sync: https://github.com/PrincipiaMathOrg/collatz-low-clocks/tree/11eed2df36508618af4ec2a3df933af752e8d6d2 (PR #8, open when inspected). Lean v4.36.0; Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842, as specified by upstream toolchain and manifest. This is a source inspection and new elementary prose calculation, with executed exact Python replay. Neither upstream nor new theorems were independently compiled in this run; local Lean/lake absent and git network DNS unavailable. No priority or solution claim.

## Pinned upstream contract

The source files are under Collatz/Community/Ledger at the pinned SHA:
- OneFamilyReduction.lean: `collatz_iff_profile214 : (∀ n, 0 < n → ReachesOne n) ↔ ∀ k, ReachesOne (10 + 144 * k) ↔ ReachesOne (9 * (10 + 144 * k) - 1)`.
- OneFamilyStepBridge.lean: `collatz_iff_stepOn_residual11 : (∀ n, 0 < n → ReachesOne n) ↔ OneFamilyResidual.StepOn Residual11`.
- OneFamilyResidual.lean defines StepOn R as the universal shortcut-invariant predicate comparison at positive B in S ∩ R, given TriplingAgreementBelowWith V P B.
- TriplingFullHorizonResidual.lean defines fullPair k as the AND of two short-ancestor searches for B and 9B-1 at horizon B.log2+1, test4 k as TriplingSymmetricResidual.test k OR fullPair k, and Residual4 B as test4 (B/144)=false.
- Residual11 B is Residual4 B AND NOT Class11 B. Class11 B requires B=10+144*(12374+19683*t) AND membership in S of both gateA(t)=10+144*(10300+16384*t) and gateB(t)=10+144*(7725+12288*t).
- OneFamilyNormalForm.lean: `adjacent` reduces the comparison at B=3178+4608*j, conditional on the comparison at c=298+432*j, to P(a) ↔ P(a+1), a=4525+6561*j.

The upstream sync description reports a server-side no-sorry compilation and axiom check for landed files. Its GitHub CI only rebuilds the main low-clocks theorem import closure, not necessarily the one-family modules. The source contains #print axioms commands, not independently observed output. Audit on a machine with enough memory: checkout the pinned SHA; lake exe cache get; lake build Collatz.Community.Ledger.OneFamilyReduction Collatz.Community.Ledger.OneFamilyStepBridge Collatz.Community.Ledger.OneFamilyNormalForm; then lake env lean an audit file importing those modules and printing axioms for the full qualified names of the two equivalences and adjacent. Retain exact build logs and actual axiom lines; do not infer the allowlist from source text.

## Rank boundary

At B in S the rank is B. OneFamilyStepBridge.q_of_sparse_below pays Q(P,c) if c is in S and c<B. Although c=298+432*j < B, smaller numerical size alone is NOT enough to use sparse Below for arbitrary c outside S. The following result conditionally closes the original parent if c is paid by a valid rank proof. It proves unconditional orbit equivalences on the adjacent pair itself, not unconditional StepOn on the parent class.

## Exact collapse of arbitrary adjacent pairs

T is the shortcut map. P is any predicate with P(n) iff P(T(n)). Write A(x) for P(x) iff P(x+1). For x=4t+1,
T²(x)=3t+1 and T²(x+1)=3t+2. Therefore A(4t+1) iff A(3t+1), a strict contraction for t>0. In coordinates x-1 the map is multiplication by 3/4.

For a=4525+6561*j>1 let h=floor(v2(a-1)/2), x=1+3^h*(a-1)/4^h. Then T^(2h)(a)=x and T^(2h)(a+1)=x+1, and x is not 1 mod 4. This follows by iterating the exact two-step identity h times; valuation of x-1 falls by two each time. Thus A(a) iff A(x), no uniform horizon assumption. Also x=1 mod 3.

The exit types are exhaustive:
1. x=8s+4: T³(x)=T³(x+1)=3s+2. A(x) holds outright.
2. x=8s: T³(x)=s, T²(x+1)=6s+1. Thus A(x) iff PP(s):= P(s) iff P(6s+1), and s>0, s=2 mod 3.
3. x=4t+2: T²(x)=z=3t+2, T²(x+1)=3z+2. Let r=v2(z+1) (possibly zero), y=3^r*(z+1)/2^r-1. For any odd z, T(3z+2)=3T(z)+2. Iterate exactly r times to get T^r(z)=y even, T^r(3z+2)=3y+2. If y=4s+2 then T²(y)=T²(3y+2)=3s+2 and A(x) holds outright. If y=4s then T²(y)=s, T(3y+2)=6s+1, so A(x) iff PP(s). Here y=2 mod 3 by invariance of that residue under the odd steps, hence s=2 mod 3.
4. x=4t+3: T²(x)=9(t+1)-1, T²(x+1)=t+1. Thus A(x) iff Q'(s):= P(s) iff P(9s-1), s=(x+1)/4>0. This is a 9s-1 comparison, but NOT the Principia profile: a=7 mod 9, so if h=0, s=2 mod 9; if h>=1, 3 divides a-1 and x=1 mod 9, so s=5 mod 9. Neither equals 10 mod 9. A naive same-family induction on this branch is invalid.

For the direct meeting branches, combining the upstream adjacent theorem with q_of_sparse_below proves the parent Step whenever B in S and c in S (regardless of Residual11 membership), using no paid label budget. If c is outside S, the required smaller-rank payment remains separate. The PP(s) branches give an exact connection to the earlier PP-0008 bridge, not a license to use its least-failure induction: the least failing sparse parent and least failing PP bridge are different ranks. Only an unconditional meeting certificate or correctly paid transport at s can close those branches here. No global coverage count, no assertion that these direct classes intersect S ∩ Residual11.

## Executed replay

Standard-library Python 3. Observed over j=0..65535:
direct 21847; PP bridge 21844; 9z-1 off-profile 21845; maximum h=12.
These count adjacent normalization exits, not residual membership, global progress, or proofs by sampling.

```python
from collections import Counter
def T(x): return (3*x+1)//2 if x%2 else x//2
def it(x,k):
    for _ in range(k): x=T(x)
    return x
def v2(x): return (x&-x).bit_length()-1
c=Counter(); mx=0
for j in range(65536):
    a=4525+6561*j; h=v2(a-1)//2; x=1+3**h*((a-1)//4**h)
    B=3178+4608*j; small=298+432*j
    assert small<B and it(a,2*h)==x and it(a+1,2*h)==x+1 and x%4!=1
    if x%8==4:
        assert it(x,3)==it(x+1,3); kind='direct'
    elif x%8==0:
        z=x//8
        assert z%3==2 and it(x,3)==z and it(x+1,2)==6*z+1
        kind='PP bridge'
    elif x%4==2:
        z=(3*x+2)//4
        assert it(x,2)==z and it(x+1,2)==3*z+2
        r=v2(z+1); y=3**r*((z+1)//2**r)-1
        assert it(z,r)==y and it(3*z+2,r)==3*y+2 and y%2==0
        if y%4==2:
            assert it(y,2)==it(3*y+2,2); kind='direct'
        else:
            z=y//4
            assert z%3==2 and it(y,2)==z and it(3*y+2,1)==6*z+1
            kind='PP bridge'
    else:
        z=(x+1)//4
        assert it(x,2)==9*z-1 and it(x+1,2)==z and z%9 in (2,5)
        kind='9z-1 off-profile'
    c[kind]+=1; mx=max(mx,h)
assert c=={'direct':21847,'PP bridge':21844,'9z-1 off-profile':21845}
assert mx==12
print(c,mx)
```

## Next gate, not another unrestricted scan

First certify the two-step adjacent contraction and the odd-run identity in the upstream convention. Then test actual S and Residual11 membership, and c's rank, on the direct branches; prioritize a symbolic membership proof or a verified cofinal witness over counting arbitrary j. For the off-profile exit, seek a rank-compatible transport to a genuine S parent or an unconditional meeting. Audit the external equivalences independently before labeling their reduction certified. This note leaves the release unchanged.
