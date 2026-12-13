"""Exact integer replay of the PP-0008 growing one-halving bridge."""
X = 'OEOOEOEOEOO'
Y = 'OOOOOOEOEEE'


def T(n):
    return (3*n+1)//2 if n&1 else n//2


def run(n, word):
    for p in word:
        assert bool(n&1) == (p=='O'), (n,p,word)
        n=T(n)
    return n


def valid(n,word):
    for p in word:
        if bool(n&1) != (p=='O'):
            return False
        n=T(n)
    return True


def affine(word):
    a,b,d=1,0,1
    for p in word:
        if p=='O': a,b=3*a,3*b+d
        d*=2
    return a,b,d


def bridge_residue(L):
    b,M=12,64
    for _ in range(L):
        b=191+2048*((b-205)*pow(2187,-1,M)%M)
        M*=2048
    return b,M


def origin(r,L,j):
    b,M=bridge_residue(L)
    H=3**(r+2)
    t=((49*pow(32,-1,H)-b)*pow(M,-1,H))%H
    y=b+M*(t+(j+1)*H)
    v=(32*y-49)//27
    assert 27*v+49==32*y and v%32==29 and v%3**(r-1)==0
    u=v//3**(r-1)
    assert u>0 and u%2==1
    n=2**r*u-1
    return n,(n-1)//2,v,y


def trace(n,word):
    out=[]
    for p in word:
        assert bool(n&1)==(p=='O')
        n=T(n);out.append(n)
    return n,out


assert affine(X)==(2187,6925,2048)
assert affine(Y)==(2187,2123,2048)
assert [y for y in range(2048) if valid(y,Y)]==[191]
assert run(3*191-4,X)==3*run(191,Y)-4
assert run(191,Y)==205
assert [y for y in range(64) if valid(y,'EEOOEE')]==[12]
assert run(3*12-4,'EEEEEO')==run(12,'EEOOEE')==2
assert [v for v in range(1,32,2) if valid(v-1,'EEOOO')]==[29]
assert run(3*29-1,'EOOEO')==3*run(29-1,'EEOOO')-4
cases=delayed=0
for r in range(1,65):
    for L in range(17):
        for j in range(3):
            n,m,v,y=origin(r,L,j)
            assert 0<m<n
            a,xs=trace(n,'O'*r+'EOOEO'+X*L+'EEEEEO')
            b=run(m,'O'*(r-1)+'EEOOO'+Y*L+'EEOOEE')
            end_y=run(y,Y*L)
            assert a==b==(9*end_y+20)//64
            D=139*y+2123
            assert ((D & -D).bit_length()-1)//11==L
            assert 2187**L*D==2048**L*(139*end_y+2123)
            assert (139*end_y+2123)%64==15
            if r>=2:
                z=(v-1)//4
                assert z%3==2 and z%8==7
                assert run(6*z+1,"OOEO"+X*L+"EEEEEO")==run(z,"OOO"+Y*L+"EEOOEE")==a
            assert len(xs)==r+11+11*L
            if r>=20:
                assert min(xs)>n
                delayed+=1
            cases+=1
print(f'{cases} bridge cases; {delayed} no-forward-descent cases; exact affine and residue checks passed')
