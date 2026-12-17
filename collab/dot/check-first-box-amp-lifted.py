#!/usr/bin/env python3
"""Finite lifted-mode orthogonality and exact margins."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


rec=mixed=0
for P in [5,7,8,11,13,16,23]:
    amps=[a for a in range(P+1,2*P+1) if prime(a)]
    for g in range(1,P*P):
        lifted=[a for a in amps if g%a==0]
        assert len(lifted)<=1
        rec+=1
        z={a:((a*g)%13-6,(a+g)%7-3) for a in amps}
        C=tuple(sum(z[a][i] for a in amps) for i in range(2))
        L=tuple(sum(z[a][i] for a in lifted) for i in range(2))
        O=tuple(C[i]-L[i] for i in range(2))
        sq=lambda v:sum(u*u for u in v)
        assert sq(C)-sq(O)==2*sum(C[i]*L[i] for i in range(2))-sq(L)
        assert sq(L)==sum(sq(z[a]) for a in lifted)
        mixed+=1
print(rec,"single actual lift checks;",mixed,"physical mixed identities")


harm=0
for a in [3,5,7,11,13,17,19]:
    for G in range(1,61):
        shell=[g for g in range(G,2*G) if g%a==0]
        mass=sum((F(1,g) for g in shell),F(0))
        assert mass<=F(2,a)
        if 2*G<=a:
            assert not shell
        elif G<a:
            assert shell==[a]
        harm+=1
print(harm,"harmonic shell checks")
n=[]
a=F('.018')
for x,y,d,q in product(*(list(map(F,v.split())) for v in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    n.append([f-3*a,2*f+h-y-2*a,2*h-q,
              5*f/4+2*h-q+F(1,4)-y/2-a,
              q+f+3*y/2-1-a+max(0,F(1,4)+f/4-y)])
mx=list(map(max,zip(*n)))
print(len(n),"correlated corners",mx)
assert mx==list(map(F,['-.006240','-.027970','-.217180','-.055605','-.015875']))
assert (F('.011125')+mx[-1])/2==F('-.002375')
