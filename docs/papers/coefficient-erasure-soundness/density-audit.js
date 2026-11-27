"use strict";
function densityAudit(){
 const cases=[];let seeds=0,momentChecks=0,existenceChecks=0;
 const binom=(n,k)=>{let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return b};
 for(const q of [2,3,4,5,7]){
  const g=q-1,add=(a,b)=>q===4?a^b:(a+b)%q,mul=(a,b)=>{if(q!==4)return a*b%q;let z=0;while(b){if(b&1)z^=a;b>>=1;a<<=1;if(a&4)a^=7}return z};
  for(const m of [2,3])for(let T=1;T<=q;T++){
   const sets=[];for(let a=1;a<q;a++)for(let b=0;b<q;b++)sets.push(Array.from({length:g},(_,i)=>i+1).filter(x=>add(mul(a,x),b)<T));
   let total=0n,n=0n,best=0,minC=Infinity;
   function visit(i,hist){if(i===m){let c=0,size=0;for(let x=1;x<q;x++){c+=hist[x]*hist[x];if(hist[x])size++}total+=BigInt(c);n++;best=Math.max(best,size);minC=Math.min(minC,c);return}
    for(const f of sets){const next=Array(q).fill(0);for(let x=1;x<q;x++)for(const y of f)next[mul(x,y)]+=hist[x];visit(i+1,next)}}
   const init=Array(q).fill(0);init[1]=1;visit(0,init);
   const Q=BigInt(q),G=BigInt(g),U=BigInt(g*T),M=BigInt(m);
   // Bound times g*q^(2m), using exact integers.
   let bound=G*U**M*Q**M;for(let h=2;h<=m;h++)bound+=binom(m,h)*U**BigInt(m+h)*Q**BigInt(m-h);
   if(total*G*Q**(2n*M)>n*bound)throw Error("moment bound");
   if(BigInt(best)*bound<BigInt(T-1)**(2n*M)*G*Q**(2n*M))throw Error("existence bound");
   seeds+=Number(n);momentChecks++;existenceChecks++;cases.push({q,m,T,seeds:Number(n),best_product_size:best,minimum_collision_count:minC});
  }
 }
 return {seed_evaluations:seeds,exact_moment_inequalities:momentChecks,existence_inequalities:existenceChecks,mismatches:0,fields:"prime fields F2,F3,F5,F7 and F4 = F2[x]/(x^2+x+1)",subset:"first T elements in the chosen representation",cases};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(densityAudit(),null,2));
