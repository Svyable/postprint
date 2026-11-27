"use strict";
function field(q){
 if(!Number.isInteger(q)||q<2||q>127)throw Error("implementation supports small fields only");
 const binary=q===4||q===8;
 if(!binary){for(let j=2;j*j<=q;j++)if(q%j===0)throw Error("prime fields or F4/F8 only")}
 const mod=x=>(x%q+q)%q;
 const add=binary?(a,b)=>a^b:(a,b)=>mod(a+b);
 const sub=binary?add:(a,b)=>mod(a-b);
 const mul=binary?(a,b)=>{let c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&q)a^=q===4?7:11}return c}:(a,b)=>a*b%q;
 const inverse=Array(q).fill(0);for(let a=1;a<q;a++){for(let b=1;b<q;b++)if(mul(a,b)===1){inverse[a]=b;break}if(!inverse[a])throw Error("nonfield")}
 return {q,add,sub,mul,inverse};
}

function prepare(q,U,m){
 const K=field(q);
 if(!Number.isInteger(m)||m<1||m>32||!Array.isArray(U)||U.length<1||U.length>q||new Set(U).size!==U.length||!U.every(x=>Number.isInteger(x)&&x>=0&&x<q))throw Error("invalid instance");
 const T=BigInt(U.length),g=BigInt(q-1),Q=BigInt(q),A=T*(Q-T),B=T*(T-1n),L=A+g*B;
 const weights=Array.from({length:m+1},(_,i)=>{const l=BigInt(i),a=A**l;return [a,(L**l-a)/g]});
 const translated=b=>U.map(u=>K.sub(u,b)).filter(x=>x!==0);
 const pairList=b=>{const F=translated(b),list=[];for(const x of F)for(const y of F)list.push(K.mul(x,K.inverse[y]));return list};
 const identity=Array(q).fill(0n);identity[1]=1n;
 const sum=P=>P.reduce((a,b)=>a+b,0n);
 function score(P,b,left){const [a,c]=weights[left];let z=0n;const F=translated(b);for(const x of F)for(const y of F)z+=P[K.mul(y,K.inverse[x])];return a*z+c*sum(P)*BigInt(F.length)**2n}
 function update(P,b){const next=Array(q).fill(0n);const pairs=pairList(b);for(let r=1;r<q;r++)if(P[r]!==0n)for(const t of pairs)next[K.mul(r,t)]+=P[r];return next}
 function potential(P,left){const [a,c]=weights[left];return a*P[1]+c*sum(P)}
 return {K,translated,identity,score,update,potential,Q,m,U};
}

function construct(q,U,m){
 const ctx=prepare(q,U,m);let P=ctx.identity,trace=[];
 for(let i=0;i<m;i++){const left=m-i-1;let best=null,beta=0;
  for(let b=0;b<q;b++){const s=ctx.score(P,b,left);if(best===null||s<best){best=s;beta=b}}
  const old=ctx.potential(P,left+1);
  if(best*ctx.Q>old)throw Error("conditional expectation increased");
  P=ctx.update(P,beta);
  if(ctx.potential(P,left)!==best)throw Error("score mismatch");
  trace.push({beta,scaled_before:old.toString(),scaled_after:best.toString(),remaining:left});
 }
 return {q,U:U.slice(),m,trace,collision_count:P[1].toString(),initial_scaled_expectation:ctx.potential(ctx.identity,m).toString(),denominator:(ctx.Q**BigInt(m)).toString()};
}

function verify(cert){
 try{
 const {q,U,m,trace}=cert,ctx=prepare(q,U,m);if(!Array.isArray(trace)||trace.length!==m)return false;let P=ctx.identity;
 if(cert.initial_scaled_expectation!==ctx.potential(P,m).toString()||cert.denominator!==(ctx.Q**BigInt(m)).toString())return false;
 for(let i=0;i<m;i++){const row=trace[i],left=m-i-1,b=row.beta;if(!Number.isInteger(b)||b<0||b>=q||row.remaining!==left)return false;
  const old=ctx.potential(P,left+1),next=ctx.update(P,b),v=ctx.potential(next,left);
  if(row.scaled_before!==old.toString()||row.scaled_after!==v.toString()||v*ctx.Q>old)return false;P=next}
 return cert.collision_count===P[1].toString();
 }catch{return false}
}

function oracle(q,U,betas){
 const K=field(q);let hist=Array(q).fill(0n);hist[1]=1n;
 for(const b of betas){const next=Array(q).fill(0n);for(let x=1;x<q;x++)for(const u of U){const y=K.sub(u,b);if(y)next[K.mul(x,y)]+=hist[x]}hist=next}
 return {collision:hist.reduce((a,b)=>a+b*b,0n),size:hist.filter(x=>x>0n).length,tuples:hist.reduce((a,b)=>a+b,0n)};
}

function audit(){
 let cases=0,choices=0,oracleSeeds=0,certs=0,tamper=0,expectations=0,coverage=0;
 for(const q of [2,3,4,5,7,8])for(let mask=1;mask<2**q;mask++){const U=Array.from({length:q},(_,i)=>i).filter(i=>mask&(1<<i));for(const m of [1,2,3]){
 const c=construct(q,U,m),ctx=prepare(q,U,m);if(!verify(c))throw Error("certificate");certs++;
 if(verify({...c,collision_count:(BigInt(c.collision_count)+1n).toString()}))throw Error("bad count accepted");tamper++;
 const betas=c.trace.map(x=>x.beta),actual=oracle(q,U,betas);
 if(actual.collision!==BigInt(c.collision_count))throw Error("independent collision oracle");if(actual.tuples*actual.tuples>BigInt(actual.size)*actual.collision)throw Error("Cauchy Schwarz");
 if(actual.size>(q-1)/2){const K=field(q),S=[1];let a=S;for(const b of betas){a=[...new Set(a.flatMap(x=>U.map(u=>K.sub(u,b)).filter(y=>y!==0).map(y=>K.mul(x,y))))]}const all=new Set(a.flatMap(x=>a.map(y=>K.mul(x,y))));if(all.size!==q-1)throw Error("coverage");coverage++}
 // Exact independent expectation via enumeration for q<=5; larger fields test all subsets and certificates.
 if(q<=5){let total=0n,n=0n;function visit(prefix){if(prefix.length===m){total+=oracle(q,U,prefix).collision;n++;return}for(let b=0;b<q;b++)visit([...prefix,b])}visit([]);if(total!==BigInt(c.initial_scaled_expectation)||n!==BigInt(c.denominator))throw Error("exact expectation");oracleSeeds+=Number(n);expectations++}
 // Check the full greedy score against independently enumerated product multiplicities for each candidate at each prefix.
 for(let i=0;i<m;i++){let total=0n;for(let b=0;b<q;b++){const prefix=[...betas.slice(0,i),b];let subtotal=0n;function visit(a){if(a.length===m){subtotal+=oracle(q,U,a).collision;return}for(let j=0;j<q;j++)visit([...a,j])}
 if(q<=5){visit(prefix);total+=subtotal;if(b===betas[i]&&subtotal!==BigInt(c.trace[i].scaled_after))throw Error("conditional score");choices++}}
 if(q<=5&&total!==BigInt(c.trace[i].scaled_before))throw Error("conditional mean")}
 cases++;
 }}
 return {instances:cases,certificates:certs,tampered_counts_rejected:tamper,exact_expectations:expectations,enumerated_seed_tuples:oracleSeeds,conditional_candidate_checks:choices,coverage_checks:coverage,mismatches:0,scope:"Every nonempty subset of F2,F3,F4,F5,F7,F8; m=1,2,3. Full independent expectation enumeration for q<=5. Exact BigInt counts."};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
