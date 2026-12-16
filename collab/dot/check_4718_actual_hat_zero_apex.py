"""Finite exact support/CRT tests and proof exponent checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

# The inputs represent outer short, inner short, outer and inner long
# selected with H/R^2 sufficiently large and V>H. Only the long-zero layer
# needs testing here, not the entire larger modulus.
cases=((5,7,10007,10039,2000),(7,11,20011,20021,2400),
       (11,13,30011,30013,3000))
checks=0
for p0,p,v0,v,H in cases:
    r=p0*v0;s=p*v
    assert gcd(s,r)==1
    invs=pow(s,-1,r)
    for yp in range(p0):
        Y=v0*yp
        # This Y enumerates y_v=0; y_p coordinate is a permutation.
        for d in (1,p,p0,p*p0):
            residue=(d*Y*invs)%r
            scale=F(H,d)
            for n in range(-2,3):
                xi=scale*(n-F(residue,r))
                assert not F(1,50)<=abs(xi)<=F(6,1)
                checks+=1
print("full/own-short/single-outer subtraction Poisson support",checks)

# Exact common shift in the shifted reduced-modulus bucket.
checks=0
for p0,v0,s in ((5,19,7*29),(7,23,5*31),(11,29,3*31)):
    for a in range(1,165):
        if gcd(a,s)!=1: continue
        lam=a*pow(s,-1,p0)%p0
        b=(a-lam*s)//p0
        assert p0*b+lam*s==a
        assert gcd(b,s)==1
        assert F(b,s)+F(lam,p0)==F(a,p0*s)
        for X in range(1,v0):
            assert (a*X*pow(p0*s,-1,v0)-lam*X*pow(p0,-1,v0)-
                    b*X*pow(s,-1,v0))%v0==0
            checks+=1
print("modulus-independent shifted m=1 bucket check",checks)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in bounds]):
    q=pi+eta;sig=q-d-j;h=y+sig+q-1;rho=eta-j
    f=y-d-j;v=sig-rho
    rows.append((2*rho-h,h-v,sig+h-rho-2*v,2*h-y-f-rho))
vals=list(map(max,zip(*rows)))
assert vals==list(map(F,("-.048124","-.110594","-.110594","-.031838")))
print("exact independent exponent gates", vals,[float(v) for v in vals])
