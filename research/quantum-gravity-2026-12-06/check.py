"""Author-run checks, not independent review or a continuum gravity simulation.
Python 3 standard library only. Run: python3 check.py
"""
import math
import itertools
import hashlib
from fractions import Fraction as F


def rank(A,p):
    A=[list(row) for row in A]; r=0
    if not A: return 0
    for j in range(len(A[0])):
        pivot=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if pivot is None: continue
        A[r],A[pivot]=A[pivot],A[r]
        v=pow(A[r][j]%p,-1,p); A[r]=[(x*v)%p for x in A[r]]
        for i in range(r+1,len(A)):
            v=A[i][j]%p
            if v: A[i]=[(x-v*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r


def check_code(L,p):
    sites=list(itertools.product(range(L),repeat=3)); n=len(sites); ix={s:i for i,s in enumerate(sites)}
    pairs=list(itertools.combinations_with_replacement(range(3),2)); pairix={s:i for i,s in enumerate(pairs)}
    inv=pow(2,-1,p)
    # sparse differences; D_i output at x reads input at x +/- e_i
    D=[]
    for i in range(3):
        rows=[]
        for x in sites:
            row={}
            for d,sgn in [(1,1),(-1,-1)]:
                y=list(x);y[i]=(y[i]+d)%L;j=ix[tuple(y)];row[j]=(row.get(j,0)+sgn*inv)%p
            rows.append(row)
        D.append(rows)
    C=[[0]*(6*n) for _ in sites]; G=[[0]*(3*n) for _ in range(6*n)]
    for x in range(n):
        for i,j in pairs:
            t=pairix[i,j]
            for q,c in D[i][x].items():G[6*x+t][3*q+j]=(G[6*x+t][3*q+j]+c)%p
            for q,c in D[j][x].items():G[6*x+t][3*q+i]=(G[6*x+t][3*q+i]+c)%p
            terms=[(i,j,1 if i==j else 2)]
            if i==j: terms += [(k,k,-1) for k in range(3)]
            for a,b,w in terms:
                for y,c in D[a][x].items():
                    for z,d in D[b][y].items(): C[x][6*z+t]=(C[x][6*z+t]+w*c*d)%p
    for row in C:
        accum=[0]*(3*n)
        for j,c in enumerate(row):
            if c: accum=[(a+c*b)%p for a,b in zip(accum,G[j])]
        assert not any(accum), 'CG nonzero'
    rc,rg=rank(C,p),rank(G,p)
    return rc,rg,6*n-rc-rg


def simpson(f,a,b,n=20000):
    h=(b-a)/n
    return h/3*(f(a)+f(b)+4*sum(f(a+i*h) for i in range(1,n,2))+2*sum(f(a+i*h) for i in range(2,n,2)))


def main():
    for L,p in [(3,5),(3,7),(5,3),(5,7),(4,5),(3,3)]:
        v=check_code(L,p); print('code',L,p,v)
        if L%2 and L%p: assert v==(L**3-1,3*(L**3-1),2*L**3+4)
    for n in [17,33,65,129,257]:
        a=2*math.pi/n; s=lambda r: math.sin(a*r)/a
        coeff=-(s(3)+s(5))*(s(5)+s(6))/4+(s(3)+s(4))*(s(4)+s(6))/4
        print('R159',n,coeff,abs(coeff+4.5),abs(coeff+4.5)/a**2)
    f=lambda s: .5 if s==0 else .5*math.exp(-s)*(math.expm1(-s)/s)**2
    exact=.5*math.log(27/16); numerical=simpson(f,0,50)
    assert abs(numerical-exact)<1e-10
    print('R168 I1',exact,numerical,'G^-1',exact/(2*math.pi))
    # R173: sharp bounded-weight result via chord gap, affine residual.
    a,b=1.,3.; w=.5; xstar=math.exp((b*math.log(b)-a*math.log(a))/(b-a)-1)
    f=lambda x:x*math.log(x); chord=lambda x:f(a)+(x-a)*(f(b)-f(a))/(b-a)
    gap=chord(xstar)-f(xstar)
    lam=(b-xstar)/(b-a); weights=[w*lam,w*(1-lam),-w]; xs=[a,b,xstar]
    assert abs(sum(weights))<1e-14 and abs(sum(t*x for t,x in zip(weights,xs)))<1e-14
    val=sum(t*f(x) for t,x in zip(weights,xs))
    assert abs(val-w*gap)<1e-14
    for i in range(1001):
        x=a+(b-a)*i/1000; assert abs(f(x)-chord(x)+gap/2)<=gap/2+1e-12
    print('R173 xstar',xstar,'gap',gap,'attaining I1',val)
    # R174: common positive squared-mass shift preserves balance and suppresses I1.
    vals=[]
    for t in [0,1,10,100,1000]:
        z=.5*((1+t)*math.log(1+t)-2*(2+t)*math.log(2+t)+(3+t)*math.log(3+t))
        assert 0<z<=.5/(1+t)+1e-12
        vals.append(z); print('R174 shift',t,z,'t*I1',t*z)
    assert all(a>b for a,b in zip(vals,vals[1:]))
    print('All asserted checks passed.')


if __name__=='__main__': main()
