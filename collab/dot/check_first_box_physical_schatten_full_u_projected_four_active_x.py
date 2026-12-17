from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def crt(read):
    m=prod(read)
    return sum(v*(m//p)*pow(m//p,-1,p) for p,v in read.items())%m


def e(a,n):
    return F(a%n,n)


u=5
for a,b in product(range(u),repeat=2):
    polynomial=Counter((a-b)*x%u for x in range(u))
    rank=Counter((a*x-b*y)%u for x,y in product(range(u),repeat=2))
    diff=[F(polynomial[k])-F(rank[k],u) for k in range(u)]
    target=u*((a-b)%u==0)-u*(a%u==b%u==0)
    diff[0]-=target
    assert len(set(diff))==1  # rational multiple of cyclotomic polynomial

def prange(e):
    return range(u) if e else (0,)


rst=0
for e1,e2 in product(range(2),repeat=2):
    for nd,t,s,j1,j2 in product(product(range(u),repeat=4),range(u),range(u),prange(e1),prange(e2)):
        n1,n2,n3,n4=nd
        A=(n1-n2)+(n3-n4)
        E1=n1-n4
        E2=n3-n2
        x=s*A+t*E1+j1*n1+j2*n2
        xp=(s+t+j1)*A+(-t-j1-j2)*E2+j2*n3+j1*n4
        assert (x-xp)%u==0
        rst+=1

P1,P3=7*11,13*17
k=0
exceptions=set()
for e1,e2 in product(range(2),repeat=2):
    # For each prescribed T there are exactly u^e t/j choices.
    for T in range(u):
        assert sum((t+j2-T)%u==0 for t,j1,j2 in product(range(u),prange(e1),prange(e2)))==u**(e1+e2)
    for R,t,j1,j2,H1h,H3h,nu,xi in product((1,u,7,11,77,221),(0,1,2,3,4),prange(e1),prange(e2),(-2,-1,0,1,2),(-2,-1,0,1,2),range(-2,3),range(-2,3)):
        T=(t+j2)%u
        U=(T+j1)%u
        H1,H3=u*H1h-U,u*H3h+t
        if (P3*xi-P1*nu+R*T)%u:
            continue
        if R%u:
            assert T==(P1*nu-P3*xi)*pow(R,-1,u)%u
        for d1,d3 in ((0,0),(-1,1)):
            Z1,Z3=H1+u*d1,H3+u*d3
            left=P1*nu+R*Z1==0
            right=P3*xi+R*Z3==0
            if left:
                assert (P3*xi-R*j1)%u==0
                if not j1 or not R%u:
                    assert xi==0
                if Z1==0:
                    assert nu==U==0
            if right:
                assert (P1*nu-R*j2)%u==0
                if not j2 or not R%u:
                    assert nu==0
                if Z3==0:
                    assert xi==t==0
            if left and right and R%u:
                assert (j1+t)%u==0 and (j2-T+t)%u==0
                if Z1 and Z3:
                    assert e1==e2==1
                if not Z1 and Z3:
                    assert j2==0 and e1==1
                if Z1 and not Z3:
                    assert j1==0 and e2==1
                if not Z1 and not Z3:
                    assert nu==xi==t==T==j1==j2==0
                exceptions.add((bool(Z1),bool(Z3)))
        k+=1
# Explicit nonempty instances of every double-zero type, with both
# frequencies strictly shorter than a period. Small denominators let
# nonzero exact matching integers occur in this finite-size model.
for Z1,Z3 in product((0,1),repeat=2):
    rr,pp,qq=6,2,3
    n,x=-3*Z1,-2*Z3
    tt=Z3%u
    TT=(Z3-Z1)%u
    jj1,jj2=(-tt)%u,(TT-tt)%u
    UU=(TT+jj1)%u
    assert pp*n+rr*Z1==qq*x+rr*Z3==0
    assert abs(n)<u and abs(x)<u
    assert (qq*x-pp*n+rr*TT)%u==0
    assert (Z1+UU)%u==(Z3-tt)%u==0
    assert bool(jj1)==bool(Z3) and bool(jj2)==bool(Z1)
    exceptions.add((bool(Z1),bool(Z3)))
assert exceptions=={(False,False),(False,True),(True,False),(True,True)}
print(f'{rst} exact swapped Fourier masks, {k} short linked cases and every double-zero type; cyclotomic projection kernels pass')
