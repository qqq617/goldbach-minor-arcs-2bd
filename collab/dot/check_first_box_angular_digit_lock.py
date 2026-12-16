"""Exact left integer lock and signed short-fraction aperture corners."""
from itertools import product
from fractions import Fraction as Q
from math import gcd


def locks():
    count=0
    for u,ps,am,e,b in ((5,(7,11,13,17),3,2,4),(7,(11,13,17,19),5,2,3),
                         (11,(13,17,19,23),7,3,2),(13,(17,19,23,29),11,3,5),
                         (17,(19,23,29,31),13,3,7)):
        D=ps[0]*ps[1]*ps[2]*ps[3]
        assert gcd(am*e*b*u,D)==1
        for digits,nu,d in product(product((-2,-1,1,2),repeat=4),range(-2,3),range(1,31)):
            n=sum(a*(D//p) for p,a in zip(ps,digits))
            nn=n+nu*D
            if nn%d or gcd(D,d)>1:
                continue
            assert nn and all(nn % p for p in ps)
            for ell,t,sg in product(range(1,u),range(1,u),(-1,1)):
                beta=sg*e*d
                pin=am*(nn//d)+sg*e*b*t*ell*D
                assert pin and all(pin % p for p in ps)
                rhs=(nn+beta*b*t*ell*D*pow(am,-1,u))%(u*d)
                assert (rhs==0)==(pin%u==0)
                if d%u==0:
                    assert nn%u==0
                count+=1
    return count


def spacing():
    primes=(11,13,17,19,23,29,31)
    pool=sorted(Q(a,p) for p in primes for a in range(-5,6) if a)
    S=max(primes)
    assert all(y-x>=Q(1,S*S) for x,y in zip(pool,pool[1:]))
    c=0
    for lo,span in product(pool,(Q(0),Q(1,2*S*S),Q(1,S*S),Q(1,S),Q(1,3))):
        hits=sum(lo<=v<=lo+span for v in pool)
        assert hits<=1+span*S*S
        c+=1
    return c


def corners():
    params=((Q(".28995"),Q(".29005")),(Q(".29989"),Q(".300185")),
            (Q(".5624"),Q(".5625")))
    g=Q(".2789")
    delta=Q(".0062")
    exps=[]
    for z,s,q in product(*params):
        h=z+s+q-1
        p=q-s
        v=s-h
        x=3*s-g
        for m,b in ((Q(0),Q(0)),(Q(".09"),Q(".11"))):
            xi=s+g+m
            T=2*z+4*s+2*v
            raw=(2*x-4*s-2*m)+(3*s+3*h-4*h)+(z+xi-b)-T
            assert raw==h-z-g-m-b
            allb=raw+p
            cut0=z+g+2*s-h-p-delta
            cut1=z+g+2*s-h-delta
            assert allb+cut0-2*s==-delta-m-b
            assert raw+cut1-2*s==-delta-m-b
        exps.append((h+p-z-g,h-z-g))
    assert max(a for a,b in exps)==Q("-.1539")
    assert max(b for a,b in exps)==Q("-.416215")
    print("constant exponents",float(max(a for a,b in exps)),float(max(b for a,b in exps)))
    print("linear exponent",float(-delta))


if __name__=="__main__":
    print("shifted exact integer pin cells", locks())
    print("signed reduced-fraction spacing windows", spacing())
    corners()
