"""Finite replay of the smooth-modulus inverse routing lemma."""
import json

def T(n): return (3*n+1)//2 if n%2 else n//2

def advance(n,a):
    for _ in range(a): n=T(n)
    return n

def route(w,a,b,r,v):
    assert w>0 and w%2 and w%3
    z=r; s=c=0
    for i in range(a):
        if z%2: s+=1; c=3*c+2**i
        z=T(z)
    M=3**(b+s); J=2*M
    u=((3**s*v+c)*pow(2**a,-1,M))%M if M>1 else 0
    # Least positive exponent in the required class; shift by the period
    # until the resulting n is positive.
    m=3*M; j=next(j for j in range(1,J+1) if (pow(2,j,m)*w-3*u-1)%m==0)
    while True:
        x=(2**j*w-1)//3
        n=(2**a*x-c)//3**s
        if n>0: break
        j+=J
    assert (2**j*w-1)%3==0 and x%2 and x%M==u
    assert (2**a*x-c)%3**s==0 and n%2**a==r%2**a and n%3**b==v
    assert advance(n,a)==x and advance(x,j)==w
    return n,j

def audit():
    cases=0; injection=0; max_extra=0; targets=0
    roots=[n for n in range(1,26,2) if n%3]
    for a in range(5):
        for b in range(3):
            for r in range(1,2**a+1):
                for v in range(3**b):
                    out=set()
                    for w in roots:
                        n,j=route(w,a,b,r,v)
                        assert n not in out
                        out.add(n); cases+=1
                        # Period shifts only needed for very small w.
                        max_extra=max(max_extra,j)
                    injection+=1
    for t in range(1,101):
        if t%3==0: continue
        j=next(j for j in range(1,7) if (2**j*t-1)%3==0 and (2**j*t-1)%9!=0)
        w=(2**j*t-1)//3
        assert w>0 and w%2 and w%3 and advance(w,j)==t
        targets+=1
    return dict(route_cases=cases,injective_class_checks=injection,max_exponent=max_extra,target_routes=targets)

if __name__=='__main__': print(json.dumps(audit(),indent=2))
