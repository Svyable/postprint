"""Exact checks for depth constants, effective exponent and parity-window barrier."""
import json
from pathlib import Path
from fractions import Fraction
from math import comb

HERE=Path(__file__).resolve().parent

def T(n): return (3*n+1)//2 if n&1 else n//2

def ballot(j):
    s=0
    while 3**s<2**j:s+=1
    total=comb(j,s); good=0; bad_forward=0; words=set()
    for n in range(2**j+1,2**(j+1)+1):
        x=n;k=word=0;drift=True;small=False
        for a in range(1,j+1):
            bit=x&1;word|=bit<<(a-1);k+=bit;x=T(x)
            drift &= 3**k>=2**a
            small |= x<=2**j
        assert word not in words;words.add(word)
        if not small:bad_forward+=1
        if drift and k==s:
            assert n&1 and not small;good+=1
    assert len(words)==2**j and j*good>=total
    return dict(j=j,s=s,words_at_count=total,nonnegative_prefix_words=good,forward_exceptions=bad_forward)

def depth(row):
    p=Fraction(row['exponent']);lam=1+Fraction(row['relative_margin_lower'])
    assert lam>1 and row['failures']==0
    B=-(-row['max_weight']*p.denominator//(row['min_weight']*(p.denominator-p.numerator)))
    a,b=lam.numerator,lam.denominator;d=1
    while a**d<2*b**d:d+=1
    return dict(exponent=str(p),slack=str(lam-1),mass_bound_constant=B,macro_depth_multiplier=d,accelerated_depth_multiplier=2*d)

def audit():
    files=('results.json','results-876.json','results-8765.json','results-870.json')
    reports=[json.loads((HERE/f).read_text()) for f in files]
    # For p=1753/2000, certify eta >= 1/200000:
    # (1+13/50000)^200000 >= (2^36/3)^2.
    assert 9*50013**200000>=2**72*50000**200000
    return dict(depth=[depth(r) for r in reports],effective_exponent='175301/200000',ballot=[ballot(j) for j in range(2,17)])

if __name__=='__main__':print(json.dumps(audit(),indent=2))
