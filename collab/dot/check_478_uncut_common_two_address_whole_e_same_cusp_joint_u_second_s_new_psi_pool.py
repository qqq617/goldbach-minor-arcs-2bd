#!/usr/bin/env python3
"""Exact corners, rational cusp gauge and finite signed character arithmetic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

TH = F(7, 64)
SIG = tuple(map(F, (".147645", ".147655")))
G = tuple(map(F, (".027200", ".028250")))
rows = (
    (0, 3, None, ".193000", "0", "-.001136250"),
    (1, 2, None, ".326000", "0", "-.000602500"),
    (0, 2, ".325000", None, ".047000", "-.001920625"),
    (1, 2, ".310000", None, ".076000", "-.001506875"),
)
H = F("-.0006075")
assert max((7*s-1)/2-F(".017400") for s in SIG) == H
for i, j, KK, VV, XX, answer in rows:
    ee, hh = [], []
    assert 2*TH*(j-1)/j <= F(1,2*j)
    for s, g in product(SIG, G):
        q = (4+i)*s
        k = 3*s if KK is None else F(KK)
        v = (2+i)*s+g if VV is None else F(VV)
        x = F(XX)
        d = (5+i)*s+g-k-v
        D = (7*s-1)/2
        assert max(3*s, (2+i)*s+g) + s/2 < q
        assert (1+s)/2 < q
        # Lower affine A-radius so the remaining max is uniformly convex.
        Y_A = F(j-1,2*j)*(2*q-s-1)
        Y_linear = (q-k)/2+Y_A
        # Keep the B-radius, then use an affine selected branch valid at all
        # sigma,g corners for this rectangle, before maximizing final debt.
        Y = Y_linear+max(F(0),q-j*v)/(2*j)
        Y0 = Y_linear
        Y1 = Y_linear+(q-j*v)/(2*j)
        Y_branch = Y0 if VV is None else Y1
        # All caps are affine in sigma,g. At these four corners, the sign
        # of q-jv confirms this selected branch across the cap rectangle.
        assert Y_branch == Y
        ee.append(D-d/2-x+TH/j+max(F(0),j*v+s/2-q)/(2*j)
                          +2*TH*max(F(0),x+d/2-Y_branch))
        hh.append(D-d-2*x)
    assert max(ee)==F(answer), (i,j,KK,VV,XX,max(ee))
    assert max(hh)<H
    print(i,j,KK,VV,XX,max(ee),max(hh))

def matrix_mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                 for j in range(2)) for i in range(2))

nmat=0
for p,r0,m in product((5,7,11),(6,19,23),(2,3,8,13)):
    from math import gcd
    q=p*p*r0
    if gcd(q,m)!=1 or gcd(r0,p)!=1:
        continue
    B=pow(m,-1,q)
    Aq=(1-m*B)//q
    inverse=((Aq,F(B,q)),(-m,1))
    W=((0,1),(-1,0))
    w0=((m,-1),(p*p*Aq,F(B,r0)))
    assert matrix_mul(((F(1,p*p),0),(0,1)),matrix_mul(W,w0))==inverse
    assert w0[0][0]*w0[1][1]-w0[0][1]*w0[1][0]==F(1,r0)
    assert B*m%p==1
    nmat+=1
print("rational gauge matrices",nmat)

nc=0
for p in (5,7,11,13,17,19):
    d=p-1
    root=next(r for r in range(2,p) if len({pow(r,i,p) for i in range(d)})==d)
    log={pow(root,i,p):i for i in range(d)}
    l=log.__getitem__
    units=range(1,p)
    inv=lambda n:pow(n,-1,p)
    for r,k,t,I,A,m,sig,x,nu in product((1,2),(2,3),(1,4),(1,2),(1,2),(1,3),(-1,1),(1,2),(1,2)):
        r0=r*t*I%p; B=inv(m); n=sig*nu%p
        v=(-l(A*sig*x*k*inv(r)%p)+2*l(m)+l(A*x%p)
                  -l(n)+l(r0)+2*l(n*B*inv(r0)%p))%d
        assert v==l(nu*inv(k*t*I%p)%p)
    for r in range(1,d):
        if 2*r%d==0:
            continue
        for T in units:
            # Formal character orthogonality with no floating point.
            # If its address vanishes the finite sum equals p-1, otherwise
            # it vanishes, grouped by the cyclic subgroup generated there.
            for D in range(d):
                counts=Counter(j*D%d for j in range(d))
                assert len(set(counts.values()))==1
                assert (D==0)==(len(counts)==1)
            L,R,Z=Counter(),Counter(),Counter()
            for y,z in product(units,repeat=2):
                x=y*z*inv(T)%p
                assert x*T%p==y*z%p
                h=(r*(l(y)-l(z)))%d
                a=(x+y+z)%p
                if (z+T)%p==0: Z[h,a]+=1
                else: L[h,a]+=1
            # At z=-T all y-dependent additive terms dropped. The
            # nonprincipal multiplicative character sums to exactly zero.
            assert {a for _,a in Z}=={(-T)%p}
            assert len(Z)>1 and len(set(Z.values()))==1
            for z,u in product(units,repeat=2):
                B=(1+z*inv(T))%p
                if not B: continue
                h=(r*(l(u)-l(z*B%p)))%d
                R[h,(u+z)%p]+=1
            assert L==R
            for j in range(d):
                retained=(2*j%d!=0 and (j+r)%d!=0 and (j-r)%d!=0)
                exceptional=j in {0,d//2,r,(-r)%d}
                assert retained== (not exceptional)
                assert ((-j+r)+(-j-r))%2==0  # simultaneous additive sign
            nc+=1
print("exact compact-type/alias cases",nc)
