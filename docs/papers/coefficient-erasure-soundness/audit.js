"use strict";
function mod(x,p){return ((x%p)+p)%p}

function prime(p){if(!Number.isInteger(p)||p<2||p>65521)return false;for(let i=2;i*i<=p;i++)if(p%i===0)return false;return true}

function inv(x,p){let a=mod(x,p),b=p,u=1,v=0;while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1)throw Error("nonunit");return mod(u,p)}

function digits(n,p,d){const x=[];for(let i=0;i<d;i++){x.push(n%p);n=Math.floor(n/p)}return x}

function mul(a,b,p,n){const c=Array(n).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)if(i+j<n)c[i+j]=mod(c[i+j]+a[i]*b[j],p);return c}

function rem(a,f,p){const d=f.length-1,c=a.slice();while(c.length<d)c.push(0);for(let i=c.length-1;i>=d;i--){const q=c[i];for(let j=0;j<=d;j++)c[i-d+j]=mod(c[i-d+j]-q*f[j],p)}return c.slice(0,d)}

function matrix(p,f,erased){const d=f.length-1;if(!prime(p)||d<1||f[d]!==1||!f.every(x=>Number.isInteger(x)&&x>=0&&x<p)||!Array.isArray(erased)||new Set(erased).size!==erased.length||!erased.every(j=>Number.isInteger(j)&&j>=0&&j<2*d))throw Error("invalid parameters");const cols=erased.map(j=>{const a=Array(2*d).fill(0);a[j]=1;return rem(a,f,p)});return Array.from({length:d},(_,i)=>cols.map(c=>c[i]))}

function certificate(p,f,erased){const M=matrix(p,f,erased),A=M.map(r=>r.slice()),ops=[];let rank=0;
 for(let j=0;j<erased.length&&rank<A.length;j++){
  let k=rank;while(k<A.length&&!A[k][j])k++;if(k===A.length)continue;
  if(k!==rank){[A[k],A[rank]]=[A[rank],A[k]];ops.push(["swap",k,rank])}
  const t=inv(A[rank][j],p);A[rank]=A[rank].map(x=>mod(x*t,p));ops.push(["scale",rank,t]);
  for(let i=rank+1;i<A.length;i++)if(A[i][j]){const z=mod(-A[i][j],p);A[i]=A[i].map((x,h)=>mod(x+z*A[rank][h],p));ops.push(["add",i,rank,z])}
  rank++;
 }
 return {p,f,erased,rank,ops}
}

function verify(c){const {p,f,erased,rank,ops}=c,A=matrix(p,f,erased),d=A.length,s=erased.length;const row=i=>Number.isInteger(i)&&i>=0&&i<d,scalar=x=>Number.isInteger(x)&&x>=0&&x<p;if(!Number.isInteger(rank)||rank<0||rank>Math.min(d,s)||!Array.isArray(ops))return false;
 for(const op of ops){if(!Array.isArray(op))return false;const [kind,i,j,t]=op;if(!row(i))return false;
  if(kind==="swap"&&op.length===3&&row(j)&&i!==j){[A[i],A[j]]=[A[j],A[i]]}
  else if(kind==="scale"&&op.length===3&&scalar(j)&&j!==0){A[i]=A[i].map(x=>mod(x*j,p))}
  else if(kind==="add"&&op.length===4&&row(j)&&i!==j&&scalar(t)){A[i]=A[i].map((x,h)=>mod(x+t*A[j][h],p))}
  else return false;
 }
 let prev=-1,r=0,zero=false;for(const line of A){const j=line.findIndex(x=>x!==0);if(j===-1){zero=true;continue}if(zero||j<=prev)return false;prev=j;r++}
 return r===rank
}

function run(){
 let instances=0,certificates=0,tamper=0,witnesses=0,comparisons=0,consecutive=0;
 for(const [p,d] of [[2,1],[3,1],[2,2],[3,2],[2,3]]){const n=p**d,L=2*d;
  for(let fi=0;fi<n;fi++){const f=[...digits(fi,p,d),1];
   const tests=[];for(let mask=0;mask<2**L;mask++){const erased=Array.from({length:L},(_,i)=>i).filter(i=>mask&(1<<i));const c=certificate(p,f,erased);if(!verify(c))throw Error("invalid cert");certificates++;if(verify({...c,rank:c.rank+1}))throw Error("tampered rank accepted");tamper++;tests.push({mask,rank:c.rank,s:erased.length});
   if(f[0]!==0&&erased.length&&erased.every((x,i)=>x===erased[0]+i)){if(c.rank!==Math.min(d,erased.length))throw Error("consecutive");consecutive++}}
   // Enumerate every pair of input polynomials and every Q,R directly; no division or rank in this oracle.
   const qr=[];for(let q=0;q<n;q++){const prod=mul(digits(q,p,d),f,p,L);for(let r=0;r<n;r++){const sum=prod.slice();const rv=digits(r,p,d);for(let j=0;j<d;j++)sum[j]=mod(sum[j]+rv[j],p);qr.push([sum,r])}}
   for(let a=0;a<n;a++)for(let b=0;b<n;b++){const ab=mul(digits(a,p,d),digits(b,p,d),p,L),hist=tests.map(()=>new Uint32Array(n));for(const [sum,r] of qr){let diff=0;for(let j=0;j<L;j++)if(ab[j]!==sum[j])diff|=1<<j;for(const t of tests)if((diff&~t.mask)===0){hist[t.mask][r]++;witnesses++}comparisons++}
    for(const t of tests){const h=hist[t.mask],nonzero=[...h].filter(x=>x>0);if(nonzero.length!==p**t.rank||nonzero.some(x=>x!==p**(t.s-t.rank))||nonzero.reduce((a,b)=>a+b,0)!==p**t.s)throw Error("fiber theorem");instances++}
   }
  }
 }
 return {field_cases:[[2,1],[3,1],[2,2],[3,2],[2,3]],monic_polynomials:"all, including reducible",input_pairs:"all",erasure_patterns:"all",fiber_checks:instances,rank_certificates:certificates,rejected_tampered_ranks:tamper,consecutive_checks:consecutive,direct_witness_comparisons:comparisons,accepted_witness_occurrences:witnesses,mismatches:0};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module){console.log(JSON.stringify(run(),null,2));}
