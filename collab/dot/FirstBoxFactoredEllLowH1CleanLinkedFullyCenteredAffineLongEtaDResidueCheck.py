#!/usr/bin/env python3
"""Literal eta=d residue, signed slopes, endpoint and exponent checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    nr=ni=nn=np=ne=0
    for p,d in ((17,5),(19,7),(23,11)):
        for D in (2,7,13):
            lo,hi=-d*D+1,d*D+3
            for r in range(d):
                a0=[a for a in range(lo,hi) if a%d==r]
                assert len(a0)<=2*D+2
                nr+=1
                for a,c in product(a0,range(-5,6)):
                    if not c or not gcd(c,p)==1:continue
                    if a%(d*c)==0:
                        assert r==0
                        j=a//(d*c)
                        assert (a*pow(d*c,-1,p))%p==j%p
                        ni+=1
                    else:
                        b=(-a*pow(d*c,-1,p))%p
                        for y in (b-p,b,b+p):
                            assert (a+d*c*y)%p==0 and a+d*c*y!=0
                            nn+=1
        for w0 in range(1,d):
            for M in (p, p*29, p*31):
                if M%d==0:continue
                assert sorted((-c*w0*pow(M,-1,d))%d for c in range(d))==list(range(d))
                np+=1
    for Y,g in product((F(1,9),F(2),F(7),F(41)),(1,7,17,71)):
        assert 2*int(Y/g)<=2*Y/g
        ne+=1
    vals=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"))
    a0=a1=-1
    for s,n,q,B in product(*(tuple(map(F,row)) for row in vals)):
        a0=max(a0,5*s/4-B-n/2+F(".1080")/2)
        a1=max(a1,n+s+q-1-(B+n)/2)
    assert a0==F("-.00564375") and a1==F("-.13724")
    print("residue, integral, carrier, complete c, endpoint",nr,ni,nn,np,ne)
    print("powers",a0,a1)
if __name__=='__main__':main()
