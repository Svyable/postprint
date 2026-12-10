// Run: node check.js. Exact BigInt rational arithmetic, author-run checks.
function check(){
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a||1n}
  function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return [a/d,b/d]}
  const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const neg=x=>Q(-x[0],x[1]);
  const sub=(x,y)=>add(x,neg(y));
  const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
  const div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
  const eq=(x,y)=>sub(x,y)[0]===0n;
  const le=(x,y)=>sub(x,y)[0]<=0n;
  const pow=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
  const sum=xs=>xs.reduce(add,Q(0));
  const prod=xs=>xs.reduce(mul,Q(1));
  const fact=n=>{let a=1n;for(let k=2;k<=n;k++)a*=BigInt(k);return a};
  const choose=(n,k)=>fact(n)/(fact(k)*fact(n-k));
  const show=x=>`${x[0]}/${x[1]}`;
  function assert(b,label){if(!b)throw Error(label)}
  const out=[];
  // R179: at tangent to S=1/6, d1+5d2=0.
  const d1=Q(5,24),d2=Q(-1,24);
  assert(eq(add(d1,d2),Q(1,6)),"balance");
  assert(eq(add(d1,mul(Q(5),d2)),Q(0)),"tangent");
  assert(eq(add(d1,mul(Q(17),d2)),Q(-1,2)),"nonzero second derivative");
  out.push("R179: S=1/6; S'/a=0; S''/a^2=-1/2 (exact).");
  // R181: arbitrary positive atomic measures, polynomial removal and finite differences.
  const spectra=[
    [[Q(4),Q(1)]],
    [[Q(4),Q(1,3)],[Q(9),Q(2,7)]],
    [[Q(1,5),Q(1,11)],[Q(2),Q(3,4)],[Q(100),Q(1,2)]],
    [[Q(5),Q(0)],[Q(7),Q(0)]]
  ];
  let count=0;
  for(const atoms of spectra){
    const s0=atoms[0][0],L=sum(atoms.map(x=>x[1]));
    const M=z=>sum(atoms.map(([s,w])=>div(mul(w,s),add(s,z))));
    const f=z=>mul(pow(z,2),M(z));
    for(let n=2;n<=6;n++)for(const h of [Q(1,10),Q(1),Q(5,2)]){
      const D=sum(Array.from({length:n+1},(_,j)=>mul(Q((n-j)%2?-choose(n,j):choose(n,j)),f(mul(Q(j),h)))));
      const sign=n%2?-1:1;
      const exact=mul(Q(BigInt(sign)*fact(n)),mul(pow(h,n),sum(atoms.map(([s,w])=>div(mul(w,pow(s,3)),prod(Array.from({length:n+1},(_,j)=>add(s,mul(Q(j),h)))))))));
      assert(eq(D,exact),"finite-difference identity");
      const Ln=sum(atoms.map(([s,w])=>div(w,pow(s,n-2))));
      const scale=mul(Q(fact(n)),pow(h,n));
      const positive=mul(Q(sign),D);
      const lower=div(mul(scale,Ln),prod(Array.from({length:n},(_,j)=>add(Q(1),div(mul(Q(j+1),h),s0)))));
      assert(le(lower,positive)&&le(positive,mul(scale,Ln)),"moment bounds");
      // Arbitrary polynomial of degree n-1, with nonzero alternating coefficients.
      const P=z=>sum(Array.from({length:n},(_,j)=>mul(Q(j%2?-(j+1):j+1),pow(z,j))));
      const DP=sum(Array.from({length:n+1},(_,j)=>mul(Q((n-j)%2?-choose(n,j):choose(n,j)),P(mul(Q(j),h)))));
      assert(eq(DP,Q(0)),"polynomial cancellation");
      count++;
    }
    const h=Q(1,2),D=sub(f(mul(Q(2),h)),mul(Q(2),f(h)));
    const B=div(sub(neg(div(D,Q(3))),f(h)),h);
    assert(eq(add(mul(B,h),f(h)),neg(div(D,Q(3)))),"optimal first residual");
    assert(eq(add(mul(B,mul(Q(2),h)),f(mul(Q(2),h))),div(D,Q(3))),"optimal second residual");
    const A=Q(7,3),r=Q(3,4);
    for(const sign of [-1,1]){
      const B=neg(add(div(A,r),mul(Q(sign),mul(r,M(r)))));
      assert(eq(add(add(A,mul(B,r)),mul(Q(sign),f(r))),Q(0)),"arbitrary positive root");
    }
    out.push(`R181/R182: ${atoms.length} atoms, total weight ${show(L)}, optimal two-point error (h=1/2) ${show(div(D,Q(3)))}.`);
  }
  out.push(`${count} exact rational finite-difference/moment/polynomial tests; 4 optimal two-point checks; 8 arbitrary-root checks. All passed.`);
  out.push("No numerical graviton simulation, full propagator fit, or independent review claimed.");
  return out.join("\n")+"\n";
}
console.log(check().trimEnd());
