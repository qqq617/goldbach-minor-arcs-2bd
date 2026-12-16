"""Verify exact h-g congruence release, joint projections, divisor cut and endpoints."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def mu(n):
    ans=1
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            ans=-ans
    return -ans if n>1 else ans


def check():
    Q,d,g=5*7*11,5,6
    count=0
    for a,D,u in product(divisors(g),divisors(Q),range(-35,110)):
        b=g//a
        modulus=Q//D
        lhs=[l for l in range(Q) if (u-d-g*l)%(b*modulus)==0]
        assert len(lhs)==D*int((u-d)%b==0)
        assert all((u-d-g*l)%modulus==0 for l in lhs)
        assert F(len(lhs),a*D)==F(int((u-d)%b==0),a)
        count+=len(lhs)
    patterns=0
    for g,L,h in product(range(1,37),range(1,12),range(-30,45)):
        gamma={a:sum(mu(a//b) for b in divisors(a) if b>=L) for a in divisors(g)}
        assert sum(gamma[a] for a in divisors(gcd(h,g)))==int(gcd(h,g)>=L)
        patterns+=1
    R,L=303000,16000
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert F(3*R-L,2)+h-2*s<=-840
        assert F(2*h-s-6000,2)<=F(-715,2)
        assert 2*(z+R-4000)-(3*s+h)>100000
        assert R-s-4000<=-890
    print(count,"exact congruence representatives,",patterns,"gcd projections, 8 corners")


if __name__=="__main__":
    check()

