"""Exact signed CRT readback and closed corners for the pure-product n_u zero."""
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, pi

@lru_cache(None)
def units(m):
    return tuple(i for i in range(m) if gcd(i,m)==1)

@lru_cache(None)
def e(m,x):
    return exp(2j*pi*(x%m)/m)

@lru_cache(None)
def S(m,a,b):
    return sum(e(m,a*x+b*pow(x,-1,m)) for x in units(m))

def Ram(m,k):
    return sum(e(m,k*x) for x in units(m))

checks=0
for u,p,q in ((11,3,5),(13,3,7),(17,5,7)):
    r=p*q
    for B in (-35,-17,-11,-7,-5,-3,-1,0,1,3,5,7,13,15,35):
        z=Ram(u,B)/(u*r*r)
        ks=[(n,b,z*S(r,u*n%r,b)*S(r,-n%r,B*pow(u,-1,r)%r))
            for n,b in product(units(r),repeat=2)]
        for ell,g in product((-r,-q,-p,-1,0,1,p,q,r,u+1),(-2,-1,1,2)):
            lhs=sum(w*e(r,-n*ell-b*g) for n,b,w in ks)
            rhs=0j
            for v,a in product((1,p,q,r),repeat=2):
                x=0
                matches=[t for t in (p,q) if a%t==0]
                for t in matches:
                    xt=((u*pow(g,-1,t) if v%t==0 else 0)-ell)%t
                    x+=xt*(a//t)*pow(a//t,-1,t)
                if gcd(x,a)>1:
                    continue
                coeff=v*a/(r*r)*Ram(u,B)/u
                for t in (p,q):
                    if a%t:
                        coeff*=-Ram(t,B)
                rhs+=coeff*e(a,B*pow((r//a)*u*x,-1,a))
            assert abs(lhs-rhs)<1e-8
            checks+=1
assert checks==1800

corners=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
diag=vol=zero=-1
for n,d,j,pi,po,ei,eo in corners:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S0=J+R
    FF=n-P; H=P+I+S0+n-1; K=H+I; target=2*n+2*I+S0
    def w(i):
        return (J if i&1 else 0)+(R if i&2 else 0)
    for a,v,lam,U in product(range(4),range(4),range(4),range(2)):
        if (a&lam) or (U and lam&2):
            continue
        energy=H if U or lam&2 else 2*H-J if lam&1 else 2*H
        active=w(lam)+U*n
        density=w(v)-S0+w(a|lam)-S0
        if not a:
            zero=max(zero,energy+(U-1)*n+density)
            continue
        L=n+(R if a&2 else 0)
        W=J+(0 if a&2 else R)+U*n+density
        if a==3:
            mult=0 if v in (1,3) else P-J if v==2 else FF
        elif v&a:
            mult=max(0,FF+n-w(a))
        else:
            mult=FF+max(0,P-w(a))
        base=W+(L+mult+energy)/2+I-target
        diag=max(diag,base+w(a))
        vol=max(vol,base+I+(K-active)/2)
assert (diag,vol,zero)==tuple(map(F,("-.177240","-.0360725","-.074815")))
print(checks,len(corners),(diag,vol,zero))
