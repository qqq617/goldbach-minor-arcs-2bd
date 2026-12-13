"""Finite tests for the divisor averaging and shifted CRT of note 430."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod


def phi(n):
    return sum(gcd(m,n)==1 for m in range(n))


def shifts():
    tests=0
    for primes in [(5,7),(5,7,11),(7,11,13,17)]:
        T=prod(primes)
        V=sum(F(1,a) for a in primes)
        for length in range(1,5):
            for hs in combinations(range(1,5),length):
                row=[sum(z%a in hs for a in primes) for z in range(1,T+1)]
                assert sum(row)==T*length*V
                var=sum(F(length,a)*(1-F(length,a)) for a in primes)
                assert F(sum(t*t for t in row),T)-(length*V)**2==var
                for Z in [1,13,41,T-1,T]:
                    err=sum(t*t for t in row[:Z])-2*length*V*sum(row[:Z])+Z*(length*V)**2
                    assert abs(err-Z*var)<=3*(len(primes)*length)**2
                    tests+=1
    print("translated blocks",tests)


def periods():
    trials=bad=0
    for l,a in [(2,3),(3,5),(4,3),(5,2),(3,3)]:
        L=l*a
        for p,q in [(5,7),(7,7),(7,11)]:
            if gcd(L,p*q)>1:
                continue
            P=L*lcm(p,q)
            J=L*gcd(p,q)
            for A,h in product([1,6],[0,1,2]):
                labels=[(m,b) for m in range(P) for b in range(L)
                        if gcd(b,L)==1 and (m*b-A+l*h)%L==0]
                for s,t in product(range(1,18),repeat=2):
                    if gcd(s,L*p)>1 or gcd(t,L*q)>1:
                        continue
                    xy=xv=uy=uv=0
                    for m,b in labels:
                        x=s%L==b and (m*s-A)%p==0
                        y=t%L==b and (m*t-A)%q==0
                        u=m%p!=0
                        v=m%q!=0
                        xy+=x*y
                        xv+=x*v
                        uy+=u*y
                        uv+=u*v
                    assert xy==int((s-t)%J==0)
                    assert xv*phi(J)==phi(L*q)
                    assert uy*phi(J)==phi(L*p)
                    assert uv*phi(J)==phi(L*q)*phi(L*p)
                    trials+=1
                    bad+=int(gcd(A-l*h,L)>1)
    print("period products",trials,"including nonunits",bad)


def crt():
    trials=zeros=0
    for l,a,u,v in [(2,3,5,7),(3,5,7,11),(5,11,2,3),(4,7,3,5)]:
        for A,d,s,g in product([1,6,13],range(1,12),[13,17,19],range(1,6)):
            c0=d*s+l*a*g
            c=c0*v
            if gcd(d*u*s,c)>1 or gcd(c0,l*a)>1 or gcd(A,u*v)>1:
                continue
            i=pow(d*u*s,-1,c)
            y=A*(1+l*a*g*u*i)
            assert y%c0==0
            mA=y//c0
            for h in [-3,-1,0,1,2,4]:
                z=-h*pow(c*u,-1,a)%a
                m=mA+l*u*v*z
                for U,p in [(c0,u),(d*s,v)]:
                    assert (m*U-A+l*h)%(l*a)==0
                    assert (m*U-A)%(l*p)==0
                for j in [-a,-2,-1,1,2,a,3*a]:
                    lhs=F(j*m,l*a*u*v)
                    rhs=F(j*A,c0*l*a*u*v)+F(A*g*j*i,c)-F(h*j*pow(c*u,-1,a),a)
                    assert (lhs-rhs).denominator==1
                    trials+=1
                    if j%a==0:
                        assert (lhs-F((j//a)*mA,l*u*v)).denominator==1
                        zeros+=1
    print("phase tests",trials,"including multiples",zeros)


def finite():
    shifts()
    periods()
    crt()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(430,'TranslatedCofactor')
