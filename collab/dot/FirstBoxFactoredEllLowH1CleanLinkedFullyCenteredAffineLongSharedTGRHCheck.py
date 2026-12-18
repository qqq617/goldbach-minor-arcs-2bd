#!/usr/bin/env python3
"""Shared signed-t unit and double χ eigenvalue checks; conditional corners."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
def logs(p):
    for g in range(2,p):
        seq=[pow(g,j,p) for j in range(p-1)]
        if len(set(seq))==p-1:return {z:j for j,z in enumerate(seq)}
    raise ValueError(p)
def main():
    n0=n1=n2=0
    for q,p in ((17,19),(23,29),(31,37)):
        for u,v,t in product(range(-10,11),range(2,10),range(-6,7)):
            if not t or gcd(u,v)!=1 or gcd(v,p*q)!=1:continue
            assert (t*u)*pow(t*v,-1,p)%p==u*pow(v,-1,p)%p
            assert (t*u)*pow(t*v,-1,q)%q==u*pow(v,-1,q)%q
            n0+=1
    for d in (3,5,7,11,13):
        lg=logs(d)
        for gam,nu,t,j in product(range(d),[-2,-1,1,2],[-3,-2,-1,1,2,3],range(1,d-1)):
            gamma=gam*nu*t%d
            data=Counter(((gamma*z)%d, -j*lg[z]%(d-1)) for z in range(1,d))
            if gamma:
                assert (lg[gamma]-lg[gam]-lg[nu%d]-lg[t%d])%(d-1)==0
                shift=j*(lg[gam]+lg[nu%d]+lg[t%d])
                expected=Counter((r,(shift-j*lg[r])%(d-1)) for r in range(1,d))
                assert data==expected
                n1+=1
            else:
                assert all(x==0 for x,y in data)
                coeffs=Counter(y for x,y in data)
                assert len(set(coeffs.values()))==1
                n2+=1
    tags=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
          (".2899",".2903"),("0",".0085"),("0",".0054"),("0",".00275"))
    e1=e2=-1
    for s,n,q,B,h,b,g in product(*(tuple(map(F,x)) for x in tags)):
        D=b+3*s-B-h
        assert D<=F('.616055')
        assert D-F('.4532')<=F('.162855')
        assert n-g>F('.162855')
        f=n+s-q
        e1=max(e1,(h-B-n-f)/4-3*s/4)
        e2=max(e2,(h-B-n-f)/4-7*s/8)
    assert e1==F('-.37459') and e2==F('-.41207625')
    assert e1+F('1.4758')/4==F('-.00564')
    assert e2+F('1.6258')/4==F('-.00562625')
    print('primitive phase, double eigenvalue, constant',n0,n1,n2)
    print('powers',e1+F('1.4758')/4,e2+F('1.6258')/4)
if __name__=='__main__': main()
