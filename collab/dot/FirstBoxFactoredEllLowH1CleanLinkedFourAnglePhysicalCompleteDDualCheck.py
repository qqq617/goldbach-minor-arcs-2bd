from fractions import Fraction as F
from math import gcd
from itertools import product
def efrac(a,m): return F(a%m,m)
def islope(p,u,v,j):
 if not u%p or not v%p:return F(0)
 return F(int((v-u*j)%p==0))-F(1,p-1)
local=zaxis=ctr=po=0
for p in (5,7,11,13):
 for u,v,j in product(range(p),range(p),range(1,p)):
  w=[F(0)]*p
  for a,b in product(range(p),repeat=2):
   w[(u*b-v*a)%p]+=islope(p,a,b,j)
  # prime root polynomial, equality modulo 1+X+...+X^{p-1}
  w[0]-=p*islope(p,u,v,j)
  assert len(set(w))==1
  assert islope(p,u,v,j)==(F(int((v-u*j)%p==0))+F(int(v%p==0),p-1)-F(1,p-1) if u%p else 0)
  local+=1
  if not v%p:
   assert islope(p,u,v,j)==0;zaxis+=1
for d,Q,xi,w0 in product((8,9,10,12),(11*13*17,11*13*17*19),range(-8,9),range(1,8)):
 if w0>=d or gcd(d,Q)>1:continue
 M=d*Q
 # CRT p translation product equals one e_Q(-xi w0 d^{-1})
 ps=[p for p in (11,13,17,19) if Q%p==0]
 val=sum(F(-d*xi*(w0*pow(d,-1,p)%p)*pow(M//p,-1,p),p) for p in ps)
 assert (val - F(-xi*w0*pow(d,-1,Q),Q)).denominator==1
 ctr+=1
 for ell in (11,11*13):
  if gcd(ell,d)>1:continue
  for a,h,o in product(range(1,d),(-4,-1,0,2,5),(0,7,42)):
   if gcd(a,d)>1:continue
   n=d*h-a*ell
   assert n and gcd(n,d)==1 and (F(h*o,ell)-F(n*o*pow(d,-1,ell),ell)).denominator==1
   po+=1
print(local,zaxis,ctr,po,'complete-d transform and progression checks')