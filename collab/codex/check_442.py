"""Local and geometric checks of the single-residue repair in 442."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt


def finite():
    roots=local=geom=small=loss=0
    for m,v in product((6,15,35,42,77,1155),range(1,31)):
        if gcd(m,v)!=1:
            continue
        for ell in range(1,78):
            for d in range(1,isqrt(m*ell)+1):
                if m*ell%(d*d):
                    continue
                assert ell%(d*d//gcd(d,m))==0
                g=gcd(d,v)
                assert F(g*g,d*v*v)<=1 and gcd(d,m)*g*g<=d*d
                roots+=1
                D=m*ell//d**2
                for b2 in set((1,D,gcd(D,6))):
                    for b1 in (1,3):
                        assert F(b2,b1*D)*F(g*g,d*v*v)<=1
                        local+=1
    for z,k,V in product(range(-13,14),range(-11,12),range(14)):
        Z=F(2)**z
        K=F(2)**k
        v=F(2)**V
        om=v*v/Z
        c=min(1,K/Z)
        assert Z*c*c<=K
        if z>=0:
            H=om/(1+om)**4
        else:
            H=Z**10*v**2/(1+v)**6
            small+=1
        assert (H*v*c)**2<=K and (H*v)**2<=Z and H*v/(Z*om)<=1
        geom+=1
        if (H*v)**2>K and Z>K:
            loss+=1
    for r,t,L in ((F(6,17),F(2,7),F(-10,119)),(F(141,400),F(3,10),F(-37,400)),
                  (F(3,8),F(2,7),F(-1,56))):
        assert 3*r-1-t/2==L
    assert 3*F(141,400)-1==F(23,400)
    print('square levels',roots,'local',local,'kernel blocks',geom,'small Z',small)
    print('blocks needing the second estimate for this bound',loss)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(442,'ResidueHeight')
