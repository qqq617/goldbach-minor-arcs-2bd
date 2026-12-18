#!/usr/bin/env python3
"""Exact support, phase and scalar checks for the all-a sparse coefficient."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def ds(n): return [i for i in range(1,n+1) if n%i==0]
def inv(a,n): return pow(a,-1,n) if n>1 else 0
def check():
    corner=max(z+q-1+F(".1474") for z,q in product(
                   map(F,(".28995",".29005")),map(F,(".5624",".5625"))))
    assert corner==F("-.000050")
    orbits=nonunit=shift=phases=norm=0
    for d,p in ((5,16),(7,12),(11,45),(13,72),(7,54),(5,63)):
        j=d*p
        for a in ds(p):
            f0=p//a; j0=j//a
            for m in ds(f0):
                f=f0//m; q=d*f
                if gcd(f,m)>1:continue
                assert (F(d*q*m*m,j*j)==F(m,a*p))
                assert j0==q*m
                norm+=1
                for delta in ds(p):
                    for s,nu in product(range(delta),range(-14,16)):
                        zs=s*j//delta
                        v=zs+nu
                        if gcd(v,p)!=a:continue
                        w=v//a
                        assert (gcd(w,j0)==1)==(v%d!=0)
                        assert (v%(p//delta)!=0)==(a%(p//delta)!=0)
                        assert a*w-zs==nu
                        orbits+=1
                        if a>1: nonunit+=1
                        for h in (-7,-3,0,1,4,7):
                            assert F(h,j0)*F(zs,a)==F(h*zs,j)
                            shift+=1
                            for g in (-3,-1,1,2,3):
                                if gcd(g,p)>1:continue
                                G=inv(g,p)
                                assert F(v*G,p)==F(w*G,f0)
                                al=h-d*G
                                t=al*w%j0
                                red=m*al*inv(m,q)*(w%q) + q*al*inv(q,m)*(w%m)
                                assert (t-red)%j0==0
                                assert (al-h)%d==0
                                assert (al*g-(g*h-d))%f==0
                                phases+=1
    assert nonunit>0
    print("corner, actual branches, nonunit branches, shifts, phase tests, norms:",
          float(corner),orbits,nonunit,shift,phases,norm)
if __name__=="__main__": check()
