"""Exact signed-cycle bridge synthesis; no assumption on unclassified orbits."""
from fractions import Fraction as F
from math import lcm
from collections import Counter


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def walk(x, word):
    for c in word:
        if c == 'H':
            assert x%2 == 0; y=x//2; assert step(x)==y
        elif c == 'O':
            assert x%2 == 1; y=(3*x+1)//2; assert step(x)==y
        elif c == 'D':
            y=2*x; assert step(y)==x
        elif c == 'I':
            assert x%3==2; y=(2*x-1)//3; assert step(y)==x
        else: raise ValueError(c)
        x=y
    return x


def to_cycle(x, cap=1000):
    seen=set(); word=''
    while x not in (-1,-5):
        if x in seen or len(word)>=cap:return None
        seen.add(x);word+='O' if x%2 else 'H';x=step(x)
    return x,word


def winding(k,forward,reverse):
    return forward*k if k>=0 else reverse*(-k)


def synthesize(n):
    # Start at z=-n, upper at 1-6*n. Both signed endpoints are negative.
    low,high=to_cycle(-n),to_cycle(1-6*n)
    if low is None or high is None or low[0]==high[0]:return None
    swap=low[0]==-5
    L,R=(high,low) if swap else (low,high)
    a,b=len(L[1]),len(R[1]);p,q=L[1].count('O'),R[1].count('O')
    j=q-p+a-b-(4 if swap else 0)
    i=q-p+2*j-(2 if swap else 0)
    f=F(3)**(p+i)/F(2)**(a+i)
    g=F(3)**(q+2*j)/F(2)**(b+3*j)
    assert g==f*(36 if swap else 1)
    rho=f*(6 if swap else 1)
    Lw=L[1]+winding(i,'O','I');Rw=R[1]+winding(j,'OOH','DII')
    P,Q=(Rw,Lw) if swap else (Lw,Rw)
    return rho,swap,P,Q,i,j


def affine_trace(x,s,word):
    # Center x is signed; slope s is relative to z+n.
    M=1;rows=[(x,F(s))]
    for c in word:
        if c in 'HO':M=lcm(M,(s/2).denominator)
        elif c=='I':M=lcm(M,(s/3).denominator)
        else:M=lcm(M,s.denominator)
        x=walk(x,c)
        s*= {'H':F(1,2),'O':F(3,2),'D':F(2),'I':F(2,3)}[c]
        rows.append((x,s))
    return M,rows


def lift(n,res):
    rho,swap,P,Q,i,j=res
    assert n%3==1 and 0<rho<1
    A,X=affine_trace(-n,F(1),P);B,Y=affine_trace(1-6*n,F(6),Q)
    assert (X[-1],Y[-1])==(((-5,6*rho),(-1,rho)) if swap else ((-1,rho),(-5,6*rho)))
    M=lcm(A,B,3,(rho/3).denominator)
    # All signed affine states become strictly positive at t>=t0.
    t0=max(1,*(int(F(-x,M*s))+1 for x,s in X+Y if x<=0))
    t0=max(t0,int(F(n-1,M*(1-rho)))+1)
    z=-n+M*t0;w=-1+rho*M*t0;stride=rho*M
    assert w.denominator==stride.denominator==1
    w=int(w);stride=int(stride)
    assert 0<w<z and 0<stride<M and z%3==w%3==2 and M%3==stride%3==0
    # Check every affine edge, not just the endpoints, at t0 and its slope.
    for rows,word in [(X,P),(Y,Q)]:
        for k,c in enumerate(word):
            x,s=rows[k];y,r=rows[k+1];x=x+s*M*t0;y=y+r*M*t0
            S=s*M;R=r*M
            assert x.denominator==y.denominator==S.denominator==R.denominator==1
            assert min(x,y,S,R)>0
            if c=='H':assert x%2==S%2==0 and 2*y==x and 2*R==S
            elif c=='O':assert x%2==1 and S%2==0 and 2*y==3*x+1 and 2*R==3*S
            elif c=='D':assert y==2*x and R==2*S
            elif c=='I':assert x%3==2 and S%3==0 and 3*y==2*x-1 and 3*R==2*S
    for t in (0,1,19,2**80):
        x=z+M*t;y=w+stride*t
        assert 0<y<x and x%3==y%3==2
        lo=walk(x,P);hi=walk(6*x+1,Q)
        assert (lo,hi)==((6*y+1,y) if swap else (y,6*y+1))
    return z,M,w,stride


def main():
    stats=Counter();examples={}
    for n in range(1,20000,3):
        res=synthesize(n)
        if res is None:stats['unclassified_or_same_cycle']+=1;continue
        rho,swap,P,Q,i,j=res;stats['distinct_cycles']+=1
        if rho>=1:stats['noncontracting']+=1;continue
        chart=lift(n,res);stats['contracting']+=1
        stats['swapped' if swap else 'aligned']+=1
        stats['mixed' if ('D' in P+Q or 'I' in P+Q) else 'forward_only']+=1
        if n in (10,13,64,79,190,7552):examples[n]=(str(rho),swap,P,Q,i,j,chart)
    assert stats=={'unclassified_or_same_cycle':5444,'distinct_cycles':1223,'noncontracting':1,'contracting':1222,'swapped':658,'aligned':564,'mixed':571,'forward_only':651},stats
    print(dict(stats))
    for n,data in examples.items(): print(n,data)
    # A fixed forward clock cannot bridge deep dyadic-zero cylinders.
    for H in range(1,65):
        z=2**(H+1)*(2 if H%2 else 1)
        z += 2**(H+1)*((2-z)*pow(2**(H+1),-1,3)%3)
        assert z%3==2 and z%2**(H+1)==0
        x,y=z,6*z+1
        for k in range(H+1):
            assert x%2**(H+1-k)==0 and y%2**(H+1-k)==(1 if k%2==0 else 2)%2**(H+1-k)
            x,y=step(x),step(y)
    print('all exact checks passed')


if __name__=='__main__':main()
