from itertools import product
from math import gcd
from collections import defaultdict

n=0
for d,p,g,L in [(41,59,3,10),(71,89,5,19),(103,127,6,23)]:
    for nu in range(L,2*L):
      for delta in range(1,max(2,L//g+1)):
        nu1=nu+delta
        inv=pow(nu1,-1,d)
        ret=defaultdict(list)
        for ell in range(-d//g, d//g+1):
            r=(nu*ell)%d
            for ell1 in range(-d//g,d//g+1):
                if ell1%d != r*inv%d: continue
                e=(nu*ell-nu1*ell1)//d
                a=gcd(nu,delta)
                assert e%a==0
                assert nu1*(d+g*ell1)-nu*(d+g*ell)==d*(delta-g*e)
                ret[e].append(ell)
                if delta%g: assert delta-g*e!=0
                if abs(delta-g*e)<p: assert ((delta-g*e)%p==0)==(delta==g*e)
                n+=1
        for V in ret.values():
            assert len({u%(nu1//gcd(nu,delta)) for u in V})==1
print('Exact synchronized overlaps:',n)
mx=-9
for z,s,q in product([.28995,.29005],[.29989,.300185],[.5624,.5625]):
    f=z+s-q; h=z+s+q-1; l=z+.303-s-h
    mx=max(mx,3*f-l)
assert abs(mx+.056725)<1e-12
print('Diagonal relative exponent:',mx)
