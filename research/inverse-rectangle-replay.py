from collections import Counter
from fractions import Fraction

def T(n):
    assert n>0
    return (3*n+1)//2 if n&1 else n//2

def walk(n, word):
    for bit in word:
        assert n%2==int(bit)
        n=T(n)
    return n

def val(n,p):
    assert n>0
    k=0
    while n%p==0:
        n//=p;k+=1
    return k

def P(x): return x-1
def Q(x): return 6*x-5

def rectangle(x,i,j):
    assert i>=1 and j>=1 and x%3**(i+2*j)==0
    a=x*2**i//3**i
    b=x*8**j//9**j
    c=a*8**j//9**j
    assert c==b*2**i//3**i
    assert 1<c<a<x and 1<c<b<x
    assert walk(P(a),'1'*i)==P(x)
    assert walk(P(c),'1'*i)==P(b)
    assert walk(Q(b),'110'*j)==Q(x)
    assert walk(Q(c),'110'*j)==Q(a)
    return a,b,c

counts=Counter()
for k in range(1,65537):
    x=27*k;z=x-1
    a,b,c=rectangle(x,1,1)
    assert a%3==0 and b%3==0
    assert (c%3==0)==(x%81==0)
    counts['unit rectangle']+=1
    if c%3==0:counts['three eligible corners']+=1
    else:counts['corner outside progression']+=1
    if z&1:
        r=val(z+1,2);u=(z+1)//2**r;g=val(3**r*u-1,2)
        if r>=4 and g>=2:
            counts['old residual']+=1
            if c%3==0:counts['old residual excluded by rectangle']+=1
            else:counts['old residual remaining']+=1
for i in range(1,17):
    for j in range(1,17):
        for extra in range(4):
            for k in (1,2,5,16,31,127):
                x=3**(i+2*j+extra)*k
                a,b,c=rectangle(x,i,j)
                assert (c%3==0)==(x%3**(i+2*j+1)==0)
                counts['general rectangle']+=1
# Exact rational check of the low-valuation graph obstruction, deliberately
# over a finite box; the written proof is for the full integer lattice.
for s in (1,2,3):
    for p in range(-48,49):
        for q in range(-48,49):
            if s-p-2*q<1:continue
            ratio=Fraction(2,3)**p*Fraction(8,9)**q
            if ratio>=1:continue
            if p==0: assert s==3 and q==1
            if s==3 and q==1: assert p==0
            counts['low valuation lattice']+=1
print(dict(counts))
