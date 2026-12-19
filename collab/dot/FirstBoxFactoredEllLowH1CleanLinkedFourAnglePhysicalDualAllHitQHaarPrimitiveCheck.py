"""Exact primitive q-Haar r-Poisson frequencies and two-zero packing."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter


def check():
    counts=Counter()
    for primes,f in product(((3,5,7),(5,7,11),(7,11,13)),(17,19,23,323)):
        P=primes[0]*primes[1]*primes[2]
        for b in range(1,f+1):
            if f%b: continue
            for u0,G,n in product((-9,-3,-1,1,2,5,8),(-6,-1,0,1,7),(-2,0,2)):
                if gcd(u0,P)>1: continue
                u=P*n-b*u0
                assert gcd(u,P)==1
                assert (f*u0*G+(f//b)*u*G)%P==0
                counts["poisson_frequency"]+=1
    for u,up in product((-9,-7,-3,-2,1,3,6,8), repeat=2):
        g=gcd(u,up); a=u//g; ap=up//g
        for x,y,xp,yp in product(range(-5,6),repeat=4):
            if x==y or xp==yp: continue
            if u*(x-y)!=up*(xp-yp): continue
            assert (x-y)%ap==0 and (xp-yp)%a==0
            lam=(x-y)//ap
            assert lam==(xp-yp)//a and lam!=0
            assert abs(lam)*max(abs(a),abs(ap))<=10
            counts["primitive_two_zero"]+=1
    p1=F(".300185")-F(".134000")/4-3*F(".289900")/4-F(".289950")/4
    p2=F(".008500")/4+F(".300185")-F(".134000")/2-3*F(".149945")/4-F(".289900")/4-F(".289950")/4
    assert (p1,p2)==(F("-.0232275"), F("-.02211125"))
    assert max(p1,p2)<F("-.0054")
    return counts,(p1,p2)


if __name__=="__main__":
    print(check())
