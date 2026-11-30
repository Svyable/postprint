"""Exact audit of depth constants and moving smooth-modulus routing."""
from fractions import Fraction
import json


def T(n): return (3*n+1)//2 if n&1 else n//2

def S(n):
    x=3*n+1
    return x//(x&-x)

def oddpart(n): return n//(n&-n)

def route(u,a,b,r,v):
    z=r;s=C=0
    for i in range(a):
        if z&1:s+=1;C=3*C+2**i
        z=T(z)
    M=3**(b+s);m=3*M
    h=((3**s*v+C)*pow(2**a,-1,M))%M if M>1 else 0
    period=2*M
    j=next(j for j in range(s+3,s+3+period) if (pow(2,j,m)*u-3*h-1)%m==0)
    x=(2**j*u-1)//3;n=(2**a*x-C)//3**s
    assert x%2==1 and (2**j*u-1)%3==0
    assert (2**a*x-C)%3**s==0 and n>=u
    assert n%2**a==r%2**a and n%3**b==v
    K=2**(a+2+2*3**(a+b))
    assert n<=K*u
    z=n
    for _ in range(a):z=T(z);assert z<=2**a*n
    assert z==x and S(x)==u
    z=oddpart(n)
    for _ in range(s+1):z=S(z)
    assert z==u
    return n,j


def depth():
    rows=[]
    for p,epsilon,wmax,B in [(Fraction(109,125),Fraction(1,4000),433020087,3400),(Fraction(87,100),Fraction(3,2000),422515846,3300)]:
        assert Fraction(wmax,10**6)/(1-p)<B
        lam=1+epsilon; a,b=lam.numerator,lam.denominator
        m=1
        while a**m<2*b**m:m+=1
        assert a**(m-1)<2*b**(m-1)
        rows.append(dict(exponent=str(p),surplus=str(epsilon),mass_bound_constant=B,depth_multiplier=m))
    # The high-exponent certificate also proves at least p+1/100000.
    assert 3*4001**100000>=2**36*4000**100000
    return rows


def audit():
    roots=[1,5,7,11,13,17,19,23,25,101,1001,10001]
    checks=classes=0;maxj=0
    for a in range(5):
        for b in range(3):
            for r in range(1,2**a+1):
                for v in range(3**b):
                    seen=set();classes+=1
                    for u in roots:
                        assert u%6 in (1,5)
                        n,j=route(u,a,b,r,v)
                        assert n not in seen;seen.add(n);checks+=1;maxj=max(maxj,j)
    return dict(route_cases=checks,injectivity_classes=classes,max_exponent=maxj,depth_constants=depth(),automatic_exponent_increment='1/100000')

if __name__=='__main__':print(json.dumps(audit(),indent=2))
