#!/usr/bin/env python3
"""Exact finite checks for the common shift, Ramanujan mean and high output gcd."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def divisors(n):
    return [e for e in range(1,n+1) if n%e==0]
def mobius(n):
    m=n
    ans=1
    for p in range(2,n+1):
        if p*p>m:break
        if m%p==0:
            m//=p
            ans=-ans
            if m%p==0:return 0
    return -ans if m>1 else ans

shift=ram=compat=endpoints=marks=0
for d in (4,8,9,12,16,21,25,27,35):
    units=[y for y in range(-d,d) if gcd(y,d)==1]
    ds=divisors(d)
    for y,f,xi,Z in product(units,(1,11),(-3,-2,-1,1,2,3),range(-d,d+1)):
        if gcd(f,d)>1:continue
        if xi%d==0:continue
        # Q=13, chi=xi*h; t' is whole full arithmetic residue, even when xi not a unit.
        Q=13
        assert gcd(Q,d)==1
        x=f*xi*pow(Q,-1,d)
        sm=F(0)
        for a in ds:
            for t in range(a):
                tau=d//a*t
                z=Z-f*y*tau
                old=(z+x)%d==0
                new=(Z+x-f*y*tau)%d==0
                assert old==new
                if old:
                    assert (Z+x)%(d//a)==0 and z%d!=0
                    sm+=F(mobius(a),a)
                for A in (-2,0,1):
                    assert z+f*y*(d*A+tau)==Z+f*y*d*A
                    shift+=1
        cd=sum(b*mobius(d//b) for b in ds if (Z+x)%b==0)
        assert sm==F(cd,d)
        ram+=1
        bd,by=gcd(Z,d),gcd(Z,y)
        assert gcd(bd,by)==1 and bd*by==gcd(Z,d*y)
        for d0 in ds:
            if (Z+x)%d0:continue
            assert xi%gcd(bd,d0)==0
            m=by*lcm(bd,d0)
            assert all((Z+w*m)%(bd*by)==0 and (Z+w*m+x)%d0==0 for w in (-2,-1,0,1,2))
            compat+=1
        for p in (11,17,19):
            for A in (-2,1,2):
                if y%p==0 and (Z+f*y*d*A)%p==0:
                    assert Z%p==0
                    marks+=1
# Nonzero signed interval count (including a subunit endpoint) and translated AP density
# once interval length exceeds its actual period.
for p,Y in product(range(1,30),(F(1,5),F(1,2),F(1),F(3,2),F(17,3),F(30))):
    n=sum(1 for k in range(-30,31) if k and abs(k)<=Y and k%p==0)
    assert n<=2*Y/p
    for phase in (-30,0,29):
        m=sum(1 for j in range(phase,phase+3*p+1) if j%p==0)
        assert m<=4
        endpoints+=2

sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".055"),("0","1")]
bound={}
N=0
for sig,z,q,B,b,g,h,l,ic in product(*(map(F,t) for t in sets)):
    N+=1
    K=(sig/2,z+q+sig-1)[int(ic)]
    R=sig-K-l
    W=z-g; M=b+W-h-B
    Lell=3*sig+b-h-B-R
    Hraw= h # dyadic H, not pointwise h exponent before aggregation
    base=-b-2*g+3*sig/2-K/2-B+l
    hoofd=base+(W-M-Lell-Hraw)/2 # actual raw h^{-2} and H terms per dyad
    zero=base-(M+2*sig)/2
    vals={"centered unsigned":hoofd,"nominal Fourier and arch errors":hoofd-R/2,
          "true high gcd":hoofd-F(".0920")/2,"active-prime factor":hoofd-sig/2,
          "zero carriers conservative":zero,
          "negative R":-R,"y/S^2":W-M-2*sig}
    for k,v in vals.items():
        bound[k]=max(bound.get(k,-100),v)
expect={"centered unsigned":".0390","nominal Fourier and arch errors":"-.0084725",
        "true high gcd":"-.0070","active-prime factor":"-.110945",
        "zero carriers conservative":"-.14837875",
        "negative R":"-.09245","y/S^2":"-.28648"}
assert all(bound[k]==F(v) for k,v in expect.items()),bound
print("finite checks:",shift,ram,compat,endpoints,marks)
print(N,"exact corners:",{k:str(v) for k,v in bound.items()})
