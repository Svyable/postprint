# PP-0008 / Principia: exact rank-connectivity reduction

2026-12-10. Upstream pin 11eed2df36508618af4ec2a3df933af752e8d6d2 (PR #8). Builds on Postprint c04c46a2455e625f61787450802f33aeef74dcbd. Written proof and executed BigInt regression, not Lean-certified or independently reviewed. Local lean and lake unavailable. No novelty, full solution, or global coverage claim.

## 1. Exact equivalence: replace the callback by one path

Let S be the upstream sparse set, K=196609, V(c)=c for c in S and 9*K*c otherwise, Q(P,c)=P(c) iff P(9*c-1). Let B in S. Define G_B on positive naturals with undirected edges:
- x -- T(x) for every positive x (ordinary shortcut edges);
- c -- 9*c-1 for every c in S with c<B (paid sparse gate edges).

Let Conn_B be existence of a finite path. Claim: the upstream Step callback at B (for every shortcut-invariant predicate P and its Below at B) holds iff Conn_B(B,9*B-1).

Forward soundness of a path: each ordinary edge preserves P by invariance; each paid sparse edge preserves P by q_of_sparse_below, since V(c)=c<B=V(B) and c has the requisite profile. Transitivity along a finite path proves Q(P,B).

Converse: take P(x) to be Conn_B(B,x) for positive x and false for zero. This is invariant under shortcutStep (zero is fixed and positive inputs stay positive). It agrees across every paid sparse gate. To see that this P satisfies the full original Below at B, take any admissible positive c with V(c)<B. If c is sparse, the gate is present. Otherwise 9*K*c<B. For any positive x<=floor(B/K), prove P(x) iff P(1) by strong induction: if drops succeeds use drops_sound; otherwise all actual requests of x are sparse and have parent<K*x<=B by paper_ray_bounds. All these gates are in G_B. The source rule supplies a strictly smaller positive equivalent label. Thus both c and 9*c-1 lie in this proved interval, so Q(P,c) holds. This establishes the full Below, not just its sparse fragment. Applying the callback now gives P(B) iff P(9*B-1), and P(B) by the empty path, hence the claimed connectivity.

The exact global target, conditional on upstream reductions, is therefore: for every B in S intersect Residual11, Conn_B(B,9*B-1). No paid labels or one-arm/two-arm condition is required as a premise. The reverse implication follows directly from the upstream collatz_iff_stepOn_residual11. This is a mathematical reduction to finite-path existence in an infinite graph, not a decision procedure or proof that all such paths exist.

A useful equivalent global view: adjoining every sparse gate to the ordinary graph connects all positive integers (apply constant_of_sparse to the component indicator). Collatz asks whether all those gates are redundant in increasing numerical order. At a first nonredundant gate, its two endpoints lie in different components even after earlier gates. It is incorrect to use the current or later gate as an edge in its own certificate.

## 2. Finite certificate graph and minimax interpretation

We may retain any finite subset of ordinary edges, with no restriction on which origin supplied an ordinary edge. At rank B, add only sparse gates c<B. Add virtual edges x--1 for all represented x within a rigorously justified adaptive wallet W(B). These virtual edges preserve P by the adaptive interval lemma, and could in principle be expanded into paths in G_B by the component-indicator argument above. W(B) is maximal for the particular contiguous request-envelope sufficient test, not necessarily the maximal set of actually payable labels.

Process B in increasing order. Ordinary edges have cost zero, gate c has activation threshold c+1, and a wallet edge for x has threshold 1+max live requested parent at sources 2..x (when within the enumerated source cap). At B, all edges with threshold<=B are sound. Union-find answers connectivity in one shared graph; equivalently the minimum over paths of their maximum edge threshold is a rank-compatible certificate. Keep successful union edges in a separate witness forest for path extraction; DSU compression pointers themselves are not mathematical certificates. A disconnected result in the finite graph says nothing about disconnection in the infinite graph.

For the adjacent family B=3178+4608*j, c=298+432*j, the upstream normalizations give T^9(B)=T^4(c). They also give T^9(9B-1)=4525+6561*j, T^4(9c-1)=4526+6561*j. The earlier adjacent collapse supplies direct coalescence on 173 of the 1179 targets; there we add an unconditional high-arm relation. These are ordinary path macros, not paid gates.

## 3. Executed audit

Decode the same 18,822 rays, same j=0..65535 sample, same source cap 2,000,000 and same original per-origin binary horizon. See adaptive-wallet note for exact reimplementation of S and Residual11; all 1179 sampled sparse B were residual in that audit. Use all sparse B and sparse smaller-family c (12,845 distinct gate parents), plus every smaller c for a target B, even when not sparse, as ordinary route origins. At each origin c take size(c) ordinary steps from each endpoint; no enlarged per-origin clock. Note that composing multiple ordinary routes can produce a longer overall path.

Observed: 13,803 origins, 27,606 routes, 662,606 ordinary steps, 616,737 represented nodes, 163,158 represented labels at most source cap. All adjacent macro identities replayed. Graph closes 145 targets: 137 connect both endpoints to 1 and 8 connect the endpoints without either connecting to 1 in the finite graph. Among the remaining graph-only failures 827 have exactly one root-connected endpoint and 207 neither. This is not evidence that any actual orbit fails to reach 1.

Exact overlap with prior 116-certificate method: 105 shared, 40 graph-only, 11 previous-only (the latter retain inverse searches not inserted in this graph). Thus union=156; 1023 remain, of which 816 have one root-connected endpoint in this graph and 207 neither. These are bounded exact replay counts, not percentage of Collatz solved.

Examples of graph-only closed B: 1316458 (j=285, W=44286); 3417706 (j=741, W=65022); 36793450 (j=7984, W=497822). Examples of endpoint-only connection: B=63068266,119691370,137943658,145989226,218823274,250093162,290431594,299638378. A graph path using paid gates is NOT necessarily an ordinary orbit meeting. Individual witness forests have not been exported in this run; the algorithm below reconstructs the connectivity decisions.

## 4. Reproduce

Use the standalone Node listing in collatz-principia-adaptive-wallet-20261210.md through the definition of function adj, replacing its final census block (starting let counts=) with the following. This extension uses identical algorithms to the executed scan; the consolidated standalone file has not been run separately. The previous listing includes the decoded table digest output, which still requires independent comparison to the upstream published SHA-256.

```javascript
function it(x,d){for(let i=0;i<d;i++)x=T(x);return x}
const targets=[...SB].map(j=>({j,B:3178n+4608n*BigInt(j),c:298n+432n*BigInt(j),direct:adj(j)==='direct'})).sort((a,b)=>a.B<b.B?-1:1);
const gs=[...new Set([...targets.map(o=>o.B),...[...SC].map(j=>298n+432n*BigInt(j))])].sort((a,b)=>a<b?-1:1);
const ids=new Map(),parents=[],sz=[],vals=[];
function id(x){if(!ids.has(x)){ids.set(x,parents.length);parents.push(parents.length);sz.push(1);vals.push(x)}return ids.get(x)}
function root(a){while(parents[a]!==a){parents[a]=parents[parents[a]];a=parents[a]}return a}
function union(x,y){let a=root(id(x)),b=root(id(y));if(a===b)return;if(sz[a]<sz[b])[a,b]=[b,a];parents[b]=a;sz[a]+=sz[b]}
function connected(x,y){return root(id(x))===root(id(y))}
id(1n);
const origins=new Set([...gs,...targets.map(o=>o.c)]);
let steps=0;
for(const c of origins)for(let x of [c,9n*c-1n])for(let i=0;i<size(c);i++){let y=T(x);union(x,y);x=y;steps++}
for(const {j,B,c,direct} of targets){
 assert.equal(it(B,9),it(c,4));
 let a=4525n+6561n*BigInt(j);
 assert.equal(it(9n*B-1n,9),a);
 assert.equal(it(9n*c-1n,4),a+1n);
 union(B,c);
 if(direct)union(9n*B-1n,9n*c-1n);
}
const labels=vals.filter(x=>x<=BigInt(limit)).sort((a,b)=>a<b?-1:a>b?1:0);
assert.deepEqual([gs.length,origins.size,steps,vals.length,labels.length],[12845,13803,662606,616737,163158]);
let gi=0,li=0,count={old:0,graph:0,overlap:0,union:0,graphOnly:0,oldOnly:0,oneAfterUnion:0,neitherAfterUnion:0},both=0,meetingOnly=0;
for(const {j,B,c,direct} of targets){
 assert(residual(B));
 const w=wallet(B),d=size(B);
 let old=(label(B,w,d)&&label(9n*B-1n,w,d))||direct&&(SC.has(j)||(label(c,w,d)&&label(9n*c-1n,w,d)));
 while(gi<gs.length&&gs[gi]<B){let g=gs[gi++];union(g,9n*g-1n)}
 while(li<labels.length&&labels[li]<=w)union(labels[li++],1n);
 let l=connected(B,1n),r=connected(9n*B-1n,1n),m=connected(B,9n*B-1n);
 if(old)count.old++;
 if(m){count.graph++;if(l&&r)both++;else meetingOnly++}
 if(old&&m)count.overlap++;
 if(old||m)count.union++;
 else if(l||r)count.oneAfterUnion++;
 else count.neitherAfterUnion++;
 if(m&&!old)count.graphOnly++;
 if(old&&!m)count.oldOnly++;
}
assert.deepEqual(count,{old:116,graph:145,overlap:105,union:156,graphOnly:40,oldOnly:11,oneAfterUnion:816,neitherAfterUnion:207});
assert.deepEqual([both,meetingOnly],[137,8]);
console.log(count,both,meetingOnly);
```

## 5. Next exact gates

Formalize Conn_B and the component-indicator converse in upstream Lean; prove adaptive wallet by the same source rule, then certify finite witness paths rather than treating a DSU result as a proof artifact. Verify packed data digest and upstream axiom closure independently. Highest-value remaining target is a symbolic redundancy theorem for all sparse gates (especially the cofinal Mersenne family), or a strictly decreasing transformation of a failing connectivity instance. More finite graph edges without a uniform argument do not establish Collatz. Do not require connecting to 1 when the two endpoints already connect under the same smaller rank.
