#!/usr/bin/env python3
"""Finite audit of both CRT row injectivities and exact Schatten budgets."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def check_injective():
    n=0
    for u,p,v in ((17,5,7),(19,7,11),(29,11,13)):
        A=2
        for l in range(-2*u,2*u):
            gs=[g for g in range(1,p)
                  if gcd(u-l*g,p*v)==1]
            at=lambda m: [A*g*pow(u-l*g,-1,m)%m for g in gs]
            for m in (p,v):
                seq=at(m)
                assert len(set(seq))==len(seq)
                assert all(gcd(x,m)==1 for x in seq)
                n+=len(seq)
    return n


def check_exponents():
    lowrank=F(3908+10,2)-F(4000,2)
    sixth=F(3908+10,2)-F(5971,3)
    fourth_444=F(7584,2)-F(117880,4)
    assert (lowrank,sixth,fourth_444)==(-41,F(-94,3),-25678)
    return list(map(str,(lowrank,sixth,fourth_444)))

if __name__=="__main__":
    print("CRT axis no-collision events:",check_injective())
    print("exact budgets in millionths (negative saves):",check_exponents())

