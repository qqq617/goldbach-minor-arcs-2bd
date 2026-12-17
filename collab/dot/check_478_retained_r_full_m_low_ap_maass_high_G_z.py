#!/usr/bin/env python3
"""Finite Hecke joins and exact budgets for the original #478 Maaß b-moment."""
from itertools import product
from fractions import Fraction as Q
from math import gcd
from collections import Counter

def divs(n):
    return [j for j in range(1,n+1) if n%j==0]

cases=0
for b in product((2,3,4,5),repeat=5):
    c=Counter({1:1})
    P=1
    for n in b:
        P*=n
        out=Counter()
        for m,w in c.items():
            for d in divs(gcd(n,m)):
                out[n*m//(d*d)]+=w
        c=out
        for j in c:
            assert P%j==0
            from math import isqrt
            t=isqrt(P//j)
            assert t*t==P//j
            cases+=1

B=(146161,147033,147325,499179,60769,147650)
den=10**6;t=Q(7,64);M={}
def upd(k,x):M[k]=max(x,M.get(k,Q(-100)))
for eps in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+i,den) for x,i in zip(B,eps)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1;r=2*s-h
    for g in (Q(26000,den),f):
        for d in (Q(0),Q(1500,den)):
            for z in (Q(0),Q(1000,den)):
                E=h+2*s-n-g/2+t*(f-g)+t/21+max(Q(0),21*g-4*s)/42+3*d/2-(Q(1,2)-t)*z
                upd('regular',E+max(Q(0),d+r-s+z))
                upd('pole',E+z/2)
                upd('moving',E-s/2+max(Q(0),(g+r-s+z)/2))
                upd('L0/U',g+r+z-2*s)
assert M['regular']*2688*den==-1957858
assert M['pole']*2688*den==-6089062
assert M['moving']*2688*den==-170223130
assert M['L0/U']==Q(-118876,den)
print('exact:',cases,'formal Hecke products; 64 x 8 corner configurations')
for k,x in M.items(): print(k,x,float(x))
