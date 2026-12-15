// Run: node check.js. Deterministic author-run checks only.
function check() {
  const out=[];
  const ok=(b,msg)=>{if(!b)throw new Error(msg)};
  const sum=a=>a.reduce((s,x)=>s+x,0);
  // Exact Gaussian contractions in integer-scaled units.
  const b1=24*1-8*4,b2=-8*1+24*4;
  const flow=2*(b1+4*b2), wick=3*1*1+3*4*4-2*1*4;
  ok(b1===-8&&b2===88&&flow===688&&flow===16*wick,'negative cross term');
  out.push(`R176: mass beta (times 16 pi^2) = ${b1}, ${b2}; supertrace beta (times 16 pi^2) = ${flow}; Gaussian quartic = ${wick}`);
  // Negative control: unstable quartic may have negative contraction.
  ok(-16*3<0,'unstable potential control');
  // Rank-one quartic V=(u.phi)^4 with non-diagonal SPD covariance.
  const X=[[2,1],[1,3]],u=[2,-1],q=sum(u.map((v,i)=>v*sum(u.map((w,j)=>X[i][j]*w))));
  const B=X.map((row,i)=>row.map((_,j)=>24*u[i]*u[j]*q));
  const contraction=2*sum(X.flatMap((row,i)=>row.map((x,j)=>x*B[i][j])));
  ok(contraction===16*3*q*q&&q>0,'off diagonal covariance');
  out.push(`R176: off-diagonal covariance: u^T X u = ${q}; supertrace beta (times 16 pi^2) = ${contraction}`);
  const f=x=>x*Math.log(x);
  const gap=(a,b)=>{const slope=(f(b)-f(a))/(b-a),z=Math.exp(slope-1);return f(a)+slope*(z-a)-f(z)};
  function spectral(xs,ws) {
    const N=xs.length,a=Math.min(...xs),b=Math.max(...xs),D=gap(a,b),I=sum(xs.map((x,i)=>ws[i]*f(x))),w2=sum(ws.map(w=>w*w)),cR=N/144+w2/4;
    const lowerR=N/144+I*I/(N*D*D);
    ok(Math.abs(sum(ws))<1e-10&&Math.abs(sum(xs.map((x,i)=>x*ws[i])))<1e-10,'moments');
    ok(cR>=lowerR-1e-10&&cR>=Math.abs(I)/(6*D)-1e-10,'R2 bounds');
    const d=ws.map(w=>1/12-w/2);
    ok(Math.abs(sum(d.map(x=>x*x))-cR)<1e-9,'R2 identity');
    let rows=[];
    for(const ratio of [1.01,2,10,100]) {
      const s=4*b*ratio, r=Math.sqrt(1-4*b/s);
      const t=xs.map((x,i)=>x-3*s*d[i]);
      const lhs=sum(t.map(x=>x*x)),rhs=sum(xs.map(x=>(x-s/4)**2))+9*s*s*w2/4;
      ok(Math.abs(lhs-rhs)<=1e-10*Math.max(1,rhs),'orthogonality');
      const rho=sum(xs.map((x,i)=>Math.sqrt(1-4*x/s)*t[i]**2))/(12*Math.PI**2);
      const lower=r*(N*(s/4-b)**2+9*s*s*I*I/(N*D*D))/(12*Math.PI**2);
      ok(rho>=lower-1e-10*Math.max(1,rho),'absorptive bound');
      rows.push([s,rho,lower]);
    }
    const slope=sum(xs.map((x,i)=>(16/105-32*d[i]/5+96*d[i]**2)/x))/(768*Math.PI**2);
    const lowerSlope=N/(2688*Math.PI**2*b)+I*I/(8*Math.PI**2*b*N*D*D);
    ok(slope>=lowerSlope-1e-12,'dispersive slope');
    // Numeric quadrature of the threshold integral after u=1-t^2.
    const integrand=t=>sum(xs.map((x,i)=>2*t*t*(1-t*t-12*d[i])**2/x))/(768*Math.PI**2);
    const n=2000,h=1/n;
    let q=integrand(0)+integrand(1);
    for(let j=1;j<n;j++)q+=(j%2?4:2)*integrand(j*h);
    q*=h/3;
    ok(Math.abs(q-slope)<1e-11*Math.max(1,slope),'dispersive quadrature');
    return {I,D,cR,lowerR,rows,slope,lowerSlope,quadrature:q};
  }
  const result=spectral([1,2,3],[.5,-1,.5]);
  out.push('R177/R178, three-package model: '+JSON.stringify(result));
  // Deterministic exhaustive integer triple scan, including both signs,
  // and superpositions of two independently moment-balanced triples.
  let n=0;
  for(let a=1;a<=6;a++)for(let y=a+1;y<=7;y++)for(let b=y+1;b<=8;b++)for(let scale of [-2,-1,1,2]){
    const x=[a,y,b],w=[scale*(b-y),-scale*(b-a),scale*(y-a)];
    spectral(x,w);
    spectral([...x,2,4,9],[...w,5,-7,2]);
    n+=2;
  }
  out.push(`R177/R178: ${n} deterministic balanced spectra passed all inequalities, orthogonality identities and quadrature checks.`);
  out.push('All assertions passed. Same-author checks, not proof of a physical quantum-gravity phase.');
  return out.join('\n')+'\n';
}
console.log(check().trimEnd());
