"""Exact finite identities and closed-frame powers for u^2 | reduced beta."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def crt_and_pin():
    completion = sub = score = 0
    for u, d, e, D in ((3,9,2,35),(3,18,5,77),(5,25,3,77),
                       (5,50,7,143),(7,49,2,55)):
        beta=e*d
        c=u*d
        assert beta % u**2 == 0 and gcd(u*beta,D)==1 and gcd(e,u)==1
        chi=pow(D,-1,c)
        for n,t,a in product(range(-13,14),range(1,u),range(1,u)):
            nu=-(n*chi + beta*t*a)%c
            nnu=n+nu*D
            assert nnu%u**2==0 and nnu%d==0
            assert (nnu//d + e*t*a*D)%u==0
            assert sum((nnu//d + e*t*ell*D)%u==0 for ell in range(u))==1
            for k in (0,1,2,u,u+1,c-1):
                rhs=F((n*chi+beta*t*a)*k,c)-F(n*k,c*D)
                lhs=-F(n*pow(c,-1,D)*k,D)+F(e*t*a*k,u)
                assert (rhs-lhs).denominator==1
                completion+=1
                kk=u*k
                new=F(n*pow(D,-1,d)*k,d)-F(n*k,d*D)
                old=-F(n*pow(c,-1,D)*kk,D)+F(e*t*a*kk,u)
                assert (new-old).denominator==1
                sub+=1
            nus=-n*pow(D,-1,d)%d
            assert (n+nus*D)%u**2==0
            score+=1
    return completion,sub,score


def center():
    cells=0
    for u in (3,5,7,11,13,17):
        for j,t in product(range(u),repeat=2):
            lhs=F(int(j==0))-F(1-int(j==0),u-1)
            # In the zeta_u basis the FT of [j=0]-1_[j!=0]/(u-1)
            # is zero at t=0, and the same factor u/(u-1) otherwise.
            nz=F(u-1 if t==0 else -1)
            rhs=1-nz/F(u-1)
            assert rhs==(0 if t==0 else F(u,u-1))
            assert lhs==(1 if j==0 else -F(1,u-1))
            cells+=1
        for r,t in product(range(u),repeat=2):
            assert (r*t)%u==0 if r==0 or t==0 else (r*t)%u!=0
    return cells


def determinant():
    cells=0
    for u,primes,H in ((7,(11,13),1),(11,(13,17,19),2),
                       (17,(19,23,29,31),3),(23,(29,31,37,41),5)):
        u2=u*u
        assert 2*max(primes)*H < u2
        for coef in range(u2):
            cand=[(p,a) for p in primes for a in range(-H,H+1)
                  if a and (coef*p+a)%u2==0]
            assert len(cand)<=1
            for p,a in cand:
                assert gcd(p,a)==1
            cells+=1
    return cells


def corners():
    params=((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
            (F(".5624"),F(".5625")))
    g=F(".2789")
    maxima=[]
    for z,s,q in product(*params):
        h=z+s+q-1
        v=s-h
        for m,b in ((F(0),F(0)),(F(".07"),F(".11")), (F(1),F(2))):
            x=3*s-g
            xi=s+g+m
            norm=2*z+4*s+2*v
            raw=(2*x-4*s-2*m)+(z+3*s+3*h-4*h)+(z+xi-b)-norm
            assert raw==h-g-m-b
        maxima.append((s+h-2*z,h-g))
    assert max(a for a,b in maxima)==F("-.12708")
    assert max(b for a,b in maxima)==F("-.126165")
    print("SH/N^2 exponent", float(max(a for a,b in maxima)))
    print("H/G exponent", float(max(b for a,b in maxima)))


if __name__=="__main__":
    c,s,p=crt_and_pin()
    print("exact reciprocal complete / u-multiple / ell-pin",c,s,p)
    print("left-center coefficients",center())
    print("primitive last-digit rays",determinant())
    corners()
