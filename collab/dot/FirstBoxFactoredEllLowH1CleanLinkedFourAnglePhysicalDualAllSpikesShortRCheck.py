"""Exact left-unipotent V-Poisson phases and new low-r cap."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def check():
    counts = dict(crt=0, q_divisible_V=0, negative_k=0, negative_r=0, nonzero_carrier=0)
    for q, (p0,p1,p2), c, xi, k, Gamma, n in product(
        (17, 19, 23), ((3,5,7), (5,7,11), (7,11,13)),
        (1,2,4,8,17), (-13,-8,-3,-1,1,2,5,8,11,13,17), range(-4, 5),
        (-17,-8,-4,0,1,5,8,17), (-2,-1,0,1,2)):
        P=p0*p1*p2
        if gcd(c*xi,q*P)!=1:
            continue
        U0=(k*P*pow(c*xi,-1,q))%q
        V0=c*U0
        R0=(V0*xi-k*P)//q
        assert V0*xi-k*P==q*R0
        r=P*n-c*xi*Gamma
        original=Q(Gamma*R0,P)+Q(V0*r,c*q*P)
        assert original==Q(U0*n-Gamma*k,q)
        uq=pow(c*xi,-1,q)
        target=Q(k*r*uq,q)
        assert (original-target).denominator==1
        y=(-r*uq) % q
        if 2*y > q:
            y -= q
        assert (r+c*xi*y)%q==0
        carriers=[]
        for p in (p0,p1,p2):
            gp=Gamma%p
            if 2*gp>p:
                gp -= p
            cp=r+c*xi*gp
            assert cp%p==0
            carriers.append(cp)
        carriers.append(r+c*xi*y)
        if all(carriers):
            assert r != 0
            counts["nonzero_carrier"]+=1
        counts["crt"]+=1
        counts["q_divisible_V"]+=(V0%q==0)
        counts["negative_k"]+=(k<0)
        counts["negative_r"]+=(r<0)

    margin=(Q(".0085")+Q(".300185")/2-Q(".1340")-Q(".0170")-Q(".018990"))/2
    assert margin==Q("-0.00569875")
    assert margin<Q("-.0054")
    return counts, margin


if __name__=="__main__":
    print(check())
