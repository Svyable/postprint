"use strict";
function audit(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 const C=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z};
 const pop=x=>{let s=0;while(x){x&=x-1n;s++}return s};
 const subset=(n,t)=>{let a=[];function f(start,s){if(s.length===t){a.push(s);return}for(let i=start;i<=n-t+s.length;i++)f(i+1,[...s,i])}f(0,[]);return a};
 let results={single_orbit_checks:0,hypergeometric_moment_checks:0,simplex_erasure_sets:0,simplex_pattern_checks:0,simplex_distance_checks:0,affine_erasure_sets:0,affine_pattern_checks:0,affine_distance_checks:0,examples:[],sufficient_examples:[],mismatches:0};
 function verify(n,t,lo,hi,label){
  const all=[...lo,...hi],k=(n-1)/2;
  for(let i=0;i<all.length;i++)for(let j=0;j<i;j++){assert(pop(all[i]^all[j])>t,"support distance");results[label+"_distance_checks"]++}
  for(const E of subset(n,t)){
   results[label+"_erasure_sets"]++;
   for(const [b,S] of [lo,hi].entries()){
    let counts=Array(1<<t).fill(0);for(const x of S){let z=0;for(let i=0;i<t;i++)if(x&(1n<<BigInt(E[i])))z|=1<<i;counts[z]++}
    for(let z=0;z<counts.length;z++){const r=pop(BigInt(z));assert(BigInt(counts[z])*C(n,k+b)===BigInt(S.length)*C(n-t,k+b-r),"pattern marginal");results[label+"_pattern_checks"]++}
   }
  }
  results.examples.push({family:label,n,t,support_per_sector:lo.length,fidelity:fid(n,t)});
 }
 function fid(n,t){let k=(n-1)/2,B=0;for(let r=0;r<=t;r++){let p=Number(C(k,r)*C(k+1,t-r))/Number(C(n,t)),q=Number(C(k+1,r)*C(k,t-r))/Number(C(n,t));B+=Math.sqrt(p*q)}return (1+B)/2}
 for(let n=5;n<=15;n+=2){
  const k=(n-1)/2,all=(1n<<BigInt(n))-1n,seen=new Set();
  for(const S of subset(n,k+1)){let x=S.reduce((a,i)=>a|(1n<<BigInt(i)),0n);if(seen.has(x))continue;const orbit=[];let y=x;do{orbit.push(y);seen.add(y);y=((y<<1n)&all)|(y>>BigInt(n-1))}while(y!==x);assert(orbit.length===n,"orbit length");for(let i=0;i<n;i++){assert(orbit.filter(y=>y&(1n<<BigInt(i))).length===k+1,"site balance");results.single_orbit_checks++}}
 }
 for(let n=5;n<=101;n+=2)for(let t=1;t<n;t++){
  const k=(n-1)/2,D=C(n,t);let moment=0n;
  for(let r=0;r<=t;r++){const p=C(k,r)*C(k+1,t-r),q=C(k+1,r)*C(k,t-r);assert((q-p)*BigInt(n+1-t)===(q+p)*BigInt(2*r-t),"likelihood contrast");moment+=(p+q)*BigInt((2*r-t)**2)}
  assert(moment*BigInt(n)===2n*D*BigInt(t*(n+1-t)),"second moment");results.hypergeometric_moment_checks++;
 }
 for(let m=3;m<=6;m++){
  const n=(1<<m)-1,full=(1n<<BigInt(n))-1n,hi=[];
  for(let a=1;a<=n;a++){let x=0n;for(let i=1;i<=n;i++)if(pop(BigInt(a&i))%2)x|=1n<<BigInt(i-1);hi.push(x)}
  verify(n,2,hi.map(x=>x^full),hi,"simplex");
 }
 for(const [n,S] of [[11,[0,1,2,3,7]],[13,[0,1,2,3,7,9]],[17,[0,1,2,3,4,5,7,13]]]){
  let O=new Set();for(let a=1;a<n;a++)for(let b=0;b<n;b++)O.add(S.reduce((x,i)=>x|(1n<<BigInt((a*i+b)%n)),0n));
  let lo=[...O],full=(1n<<BigInt(n))-1n;verify(n,2,lo,lo.map(x=>x^full),"affine");
 }
 for(let t=1;t<=4;t++){for(let n=2*t+1;n<=1001;n+=2){let d=0n;for(let j=0;j<=t;j++)d+=C(n,j);let M=64n*d**3n;if(2n*M*(M-1n)*d<C(n,(n-1)/2)){results.sufficient_examples.push({t,n,dimension_upper:d.toString(),sample_budget:M.toString()});break}}}
 return results;
}
console.log(JSON.stringify(audit(),null,2));
