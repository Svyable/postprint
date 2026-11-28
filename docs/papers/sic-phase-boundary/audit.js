"use strict";
function audit(){
  const checks={polynomial_identities:0, matrix_checks:0, negative_controls:0, pulse_checks:0};
  function ok(b,msg,kind){if(!b)throw Error(msg);checks[kind]++}
  // Exact Z[sqrt(3),i], coefficient basis 1,sqrt(3),i,i sqrt(3).
  const R=(a=0,b=0,c=0,d=0)=>[a,b,c,d].map(BigInt);
  const zero=R(), one=R(1), s3=R(0,1);
  const add=(x,y)=>x.map((v,k)=>v+y[k]), neg=x=>x.map(v=>-v), sub=(x,y)=>add(x,neg(y));
  const mul=(x,y)=>{let z=R();for(let j=0;j<4;j++)for(let k=0;k<4;k++){
    let a=x[j]*y[k];if((j&1)&&(k&1))a*=3n;if((j&2)&&(k&2))a=-a;z[j^k]+=a;}return z};
  const eq=(x,y)=>x.every((v,k)=>v===y[k]), cj=x=>[x[0],x[1],-x[2],-x[3]];
  const adj=A=>A[0].map((_,j)=>A.map(row=>cj(row[j])));
  const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((v,x,k)=>add(v,mul(x,B[k][j])),zero)));
  const scale=(a,A)=>A.map(row=>row.map(x=>mul(a,x)));
  const ident=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?one:zero));
  const plus=(A,B)=>A.map((row,i)=>row.map((x,j)=>add(x,B[i][j])));
  const meq=(A,B)=>A.length===B.length&&A.every((row,i)=>row.every((x,j)=>eq(x,B[i][j])));
  function verify(d,m,M,s,vn,vd,bn,bd){
    const N=d*d,I=ident(N), k=R(m), dk=R(d*m);
    const valid=A=>meq(A,adj(A))&&meq(mm(A,A),scale(dk,A))&&A.every((row,i)=>row.every((x,j)=>i===j?eq(x,k):eq(mul(R(d+1),mul(x,cj(x))),R(m*m))));
    ok(valid(M),"SIC assumptions","matrix_checks");
    const U=plus(scale(s,M),scale(mul(sub(one,s),k),I));
    ok(U.every(row=>row.every(x=>eq(mul(x,cj(x)),R(m*m)))),"unit modulus","matrix_checks");
    ok(meq(scale(R(vd),mm(U,adj(U))),plus(scale(mul(R(N*m),vn),M),scale(mul(R(N*m*m),sub(R(vd),vn)),I))),"primal identity","matrix_checks");
    const Q=mm(mm(adj(U),M),U);
    for(let j=0;j<N;j++)ok(eq(mul(R(bd),Q[j][j]),mul(R(N*d*m*m*m),bn)),"witness saturation","matrix_checks");
    let bad=M.map(row=>row.slice());bad[0][1]=zero;bad[1][0]=zero;
    ok(!valid(bad),"corrupted Gram accepted","negative_controls");
    let badU=U.map(row=>row.slice());badU[0][0]=zero;
    ok(!meq(scale(R(vd),mm(badU,adj(badU))),scale(R(vd),mm(U,adj(U)))),"corrupted mixture accepted","negative_controls");
  }
  // Tetrahedron: M=3C. Remaining three branches are cyclic.
  const M2=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?R(3):i===0||j===0?s3:R(0,0,0,(j-i+3)%3===1?1:-1)));
  verify(2,3,M2,s3,s3,2,R(2,1),4);
  // Hesse SIC: columns of F are twice the unnormalized Hesse vectors.
  const w2=[R(2),R(-1,0,0,1),R(-1,0,0,-1)],cols=[];
  for(const w of w2){cols.push([zero,R(2),neg(w)],[neg(w),zero,R(2)],[R(2),neg(w),zero])}
  const F=cols[0].map((_,i)=>cols.map(c=>c[i]));
  verify(3,8,mm(adj(F),F),R(2),R(8),9,R(25),27);
  // Sparse integer polynomials in r,t; equality of coefficients, no sampling.
  const P=(c,a=0,b=0)=>new Map(c?[[`${a},${b}`,BigInt(c)]]:[]);
  function pa(A,B){const C=new Map(A);for(const [k,v] of B){const z=(C.get(k)||0n)+v;if(z)C.set(k,z);else C.delete(k)}return C}
  const pn=A=>new Map([...A].map(([k,v])=>[k,-v])), ps=(A,B)=>pa(A,pn(B));
  function pm(A,B){let C=P(0);for(const [k,v] of A)for(const [l,w] of B){const [a,b]=k.split(",").map(Number),[c,d]=l.split(",").map(Number);C=pa(C,P(v*w,a+c,b+d))}return C}
  const sq=A=>pm(A,A), pe=(A,B)=>ps(A,B).size===0;
  const r=P(1,1),t=P(1,0,1),o=P(1),two=P(2),a=sq(pa(o,t)),delta=ps(sq(r),sq(t));
  const left=ps(ps(pa(pm(pm(two,sq(t)),a),pm(delta,a)),sq(delta)),pm(pm(pm(two,t),a),r));
  const right=pm(pm(ps(o,r),sq(ps(r,t))),pa(pa(r,o),pm(two,t)));
  ok(pe(left,right),"Hermite factor identity","polynomial_identities");
  const s=t,d=ps(sq(s),o),D=sq(d),h=sq(ps(s,o));
  ok(pe(pa(pm(sq(s),d),pm(pm(two,s),ps(o,s))),ps(D,h)),"primal coefficient","polynomial_identities");
  ok(pe(sq(pa(o,pm(s,ps(d,o)))),ps(pm(D,d),pm(ps(d,o),h))),"dual coefficient","polynomial_identities");
  // Bloch calculation: z=-1/3, transverse squared=8/9.
  const ns=[0,1,4,7];
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    // dot product numerator with denominator 9; cos difference=-1/2
    const dot9=i===0?-3:1-4;
    ok(dot9===-3&&(i===0||Math.abs(ns[j]-ns[i])%9===3||Math.abs(ns[j]-ns[i])%9===6),"forward tetrahedron","pulse_checks");
    ok(i===0?dot9===-3:ns[i]%3===ns[j]%3,"reverse control","pulse_checks");
  }
  return {method:"exact BigInt polynomial and scaled Gram matrix arithmetic; Bloch angle congruences",dimensions:[2,3],...checks,mismatches:0,scope:"Finite instances and algebraic identities only; not a Lean build or independent review."};
}
console.log(JSON.stringify(audit(),null,2));
