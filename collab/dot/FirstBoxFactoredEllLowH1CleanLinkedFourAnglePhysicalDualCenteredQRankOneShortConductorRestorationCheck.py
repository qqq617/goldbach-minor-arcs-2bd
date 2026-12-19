from fractions import Fraction as F
from itertools import product
from math import gcd, prod

# Literal reduced shift, spatial carrier and content signs, including negative a,h and m>1.
sign_checks = carrier_checks = phase_checks = 0
for pp in ((5,7,11),(7,11,13)):
    N = prod(pp)
    for bits in product((0,1), repeat=len(pp)):
        kk = prod(p for p,hit in zip(pp,bits) if hit)
        for dp,c,x,R,j in product((4,9,17,19),(2,3),(-3,-2,-1,1,2,3),
                                  range(-9,10),(-5,-3,-2,-1,1,2,3,5)):
            if gcd(dp*c*x*j,N) != 1 or gcd(R,dp*x) != 1 or gcd(j,dp) != 1:
                continue
            z = [(-R*pow(c*dp*x,-1,p)+hit)%p for p,hit in zip(pp,bits)]
            assert all((kk*R+c*y*kk*dp*x)%p == 0 for p,y in zip(pp,z))
            for p,y,hit in zip(pp,z,bits):
                if hit:
                    assert ((kk//p)*R+c*y*(kk//p)*dp*x)%p != 0
            A1 = (j*R + dp//2)%dp - dp//2
            assert gcd(A1,dp)==1
            h = (A1-j*R)//dp
            a = j*x
            assert gcd(a,N) == 1 and x*(dp*h-A1)+a*R==0
            factors = []
            for p,y,hit in zip(pp,z,bits):
                C = dp*h-A1-dp*a*c*y
                assert C == -j*(R+c*y*dp*x)
                assert (C%p==0) != bool(hit)
                factors.append(F(p-1,p) if C%p==0 else F(-1,p))
                carrier_checks += 1
            assert prod(factors) == F((-1)**sum(bits),kk)*prod(
                F(p-1,p) for p,hit in zip(pp,bits) if not hit)
            sign_checks += 1
            for m in (1,2,3):
                if gcd(m,N) != 1:
                    continue
                d = dp*m
                A0 = A1*m
                Xb = kk*dp*x
                assert F(A0*Xb*pow(N,-1,d),d)%1==0
                assert F(A0,d)==F(A1,dp)
                phase_checks += 1

# Both endpoints of the actual j,R0 AP, with no assumed nonzero-integer
# occupancy in a subunit interval. The comparison is O(T) uniformly.
def signed_floor(H):
    u = H.numerator//H.denominator
    return (*range(-u,0), *range(1,u+1))
ap_checks = 0
for dp,T,k,num,den in product((2,5,9,17),(19,40,81),(1,5,11,35,77),
                               (1,2,5),(3,7,19,61)):
    lam = F(num,den)
    if T < dp or dp*lam >= 1:
        continue
    Rvals = signed_floor(F(T,1)/(k*lam))
    js = signed_floor(k*dp*lam)
    for A1 in range(1,dp):
        if gcd(A1,dp)>1:
            continue
        count = sum(j*R%dp==A1 for j,R in product(js,Rvals))
        assert count <= 8*T
        if k==1: assert count==0
        ap_checks += 1

gcd_checks=0
for d in range(2,110):
    tau = sum(d%m==0 for m in range(1,d+1))
    for J in range(1,55):
        assert sum(gcd(v,d) for v in range(1,J+1)) <= J*tau
        gcd_checks+=1

for s in (0,1):
    corner=F("1.350")+2*F(".290050")+3*F(".0320")-(8-s)*F(".299890")-s*F(".299890")
    assert corner==F("-.37302")
    assert F("1.350")+F(".290050")+F(".0320") < (8-s)*F(".299890")
    lead=F(".0320")-2*F(".299890")
    assert lead==F("-.56778")
    final=(F(".0085")-F(".1340"))/2+F(".1500925")+corner/4
    assert final==F("-.0059125") < F("-.0054")
print(dict(carrier_checks=carrier_checks, signed_rows=sign_checks, phase_checks=phase_checks,
           ap_checks=ap_checks,gcd_checks=gcd_checks, raw_error=str(corner),
           raw_leading=str(lead), linear=str(final)))
