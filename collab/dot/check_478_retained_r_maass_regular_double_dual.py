#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

CEN=(146161,147033,147325,499179,60769,147650)
ROWS=(
    (26000,3700,20000,-548222,-268222,-8084130),
    (26000,3000,40000,-682622,-122622,-7938530),
    (26000,2500,50000,-778622,-78622,-7894530),
    (28000,1500,70000,-1126622,-146622,-7834530),
    (28000,2500,55000,-934622,-164622,-7852530),
    (18000,1550,20000,-337022,-57022,-8384930),
    (20000,2100,25000,-387422,-37422,-8237330),
    (27000,2000,60000,-952622,-112622,-7864530),
)
def corners():
    for offsets in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(x+dx for x,dx in zip(CEN,offsets))
        nu, q=a+b+c,pi+eta
        f,h=nu-q+s,nu+q+s-10**6
        yield nu,s,f,h,2*s-h

bad=l0=f40=-10**12
for g0,d0,z0,*goal in ROWS:
    mm=[-10**12]*3
    for nu,s,f,h,r0 in corners():
        assert g0 <= f
        f40=max(f40,4*f-s)
        for g,d,z in product((g0,f),(0,d0),(0,z0)):
            E0=128*(h+2*s-nu)-64*g+14*(f-g)+192*d-50*z
            vals=(E0+max(0,128*d+64*(g-h+z)+32*s),
                  E0+64*z,
                  E0-64*s+64*max(0,g+r0-s+z))
            mm=list(map(max,zip(mm,vals)))
            bad=max(bad,2*d+2*(r0+z)-3*s)
            l0=max(l0,g+r0+z-2*s)
    assert mm==goal and max(mm)<0,(g0,d0,z0,mm)
    print((g0,d0,z0),mm)
assert (bad,l0,f40)==(-5529,-49876,-34651), (bad,l0,f40)

def divs(x):
    return sorted({j for i in range(1,isqrt(x)+1) if x%i==0 for j in (i,x//i)})

# Before and after expansion, symbolic Fourier coefficients (clear e-1).
def nonzero(C):
    return {j:v for j,v in C.items() if v}
bc=matrix_cases=collisions=oldcases=0
for r,s in ((7,11),(11,17),(13,23),(17,31)):
    p=r*s
    def mul(P,Q):
        out=Counter()
        for i,u in P.items():
            for j,v in Q.items():
                out[(i+j)%p]+=u*v
        return nonzero(out)
    for x,h,m in product(range(1,11),range(-5,6),range(p)):
        if not h or gcd(x*h,p)!=1: continue
        units=tuple(pow(x*h*q,-1,l) for l,q in ((r,s),(s,r)))
        A=[]; B=[]
        for l,q,a in ((r,s,units[0]),(s,r,units[1])):
            phase=(q*a*m)%p
            L=Counter()
            if m%l: L.update({0:1}); L[phase]+=l-1
            R=Counter({0:1-l*(m%l==0)}); R[phase]+=l-1
            A.append(nonzero(L)); B.append(nonzero(R))
        assert mul(*A)==mul(*B)
        bc+=1
    # p composite, W exact divisor of C and numerator x unit.
    for ell in range(1,13):
        if gcd(ell,p)!=1: continue
        for g,x in product(divs(p),range(1,p)):
            if gcd(x,p)!=1: continue
            C=g*ell; W=C//g
            assert gcd(W,g)==1 and gcd(W,p)==1 and (p*W)%C==0
            k=pow(x*W,-1,p); b=(x*k*W-1)//p; D=p*p*W
            # M(x)(-k/p+i/(D*y))=x/p+i*y; clear real/imag.
            for y in (Fraction(1,2),Fraction(1),Fraction(3,2)):
                rZ=-Fraction(k,p); iZ=1/(D*y)
                den0=p*W*rZ+k*W; den1=p*W*iZ
                num0=x*W*rZ+b; num1=x*W*iZ
                assert den0==0 and num0==-den1*y and num1==den1*Fraction(x,p)
                matrix_cases+=1
    # The simultaneous collision is one product congruence at composite p.
    pairs=[(v,h) for v in range(1,14) for h in range(-5,6)
           if h and gcd(v*h,p)==1]
    for (v,h),(v2,h2) in product(pairs,repeat=2):
        key=(v*h2-v2*h)%p==0
        assert key==(v*pow(h,-1,p)%p==v2*pow(h2,-1,p)%p)
        assert key==(h*pow(v,-1,p)%p==h2*pow(v2,-1,p)%p)
        collisions+=1
    # Old neutral factors: k^(2θ) <= k, and k divides D0/κ.
    for D0 in (1,r,s,p,2*r,2*p,3*p,6*p):
        for kap in divs(gcd(D0,p)):
            for Do in divs(D0):
                for k,k2,b1,b2 in product(divs(Do),repeat=4):
                    if b1*b2!=Do*k*k2*k2 or b1%k or b2%k or gcd(b2,p)!=1:
                        continue
                    assert (D0//kap)%k==0
                    assert Do*k*kap<=D0*D0
                    assert Do*k<=D0*b2
                    # Z0 b1, Z0 b2 <=1 by the larger exponent k^1.
                    assert Do*k*b1<=D0*b1*b2
                    assert Do*k*b2<=D0*b1*b2
                    oldcases+=1
print("auxiliary maxima:",bad,l0,f40)
print("projection / composite matrices / joint collisions / old factors:",
      bc,matrix_cases,collisions,oldcases)
