from fractions import Fraction as F
from math import gcd
from itertools import product
from collections import Counter
def mu(n):
 if n==1:return 1
 v=1;p=2
 while p*p<=n:
  if n%p==0:
   n//=p;v=-v
   if n%p==0:return 0
  p+=1
 return -v if n>1 else v
def phi(n):return sum(gcd(n,i)==1 for i in range(n))
def cr(n,x):return sum(a*mu(n//a) for a in range(1,n+1) if gcd(n,x)%a==0)
ct=Counter()
assert F('.299890')+F('.289900')-F('.005400')-2*F('.290050')==F('.004290')
for d,k,q,p,xi,D0 in product(range(5,22),(-37,-13,-4,-1,0,1,6,19), (23,29),(31,37),(-11,-3,1,4,7), (2,3,11)):
 if gcd(xi,q*p)>1:continue
 t=gcd(d,k);f=d//t;a=k//t;n=f*xi*D0+p*a;om=q*(d*xi*D0+p*k)
 assert n and om==q*t*n and gcd(n,f)==1 and gcd(om,d)==t
 assert cr(d,om)==mu(f)*phi(d)//phi(f)
 Delta=q*D0%p
 assert (q*n-f*xi*Delta)%p==0 and q*n!=f*xi*Delta
 ct['signed_lifts']+=1
for u,v in product(range(-101,102),range(103,113)):
 alpha=F(u,v);E=10000;fnd=set()
 for d in range(5,22):
  k=(-alpha*d).__floor__()
  for j in (k,k+1):
   if abs(alpha+F(j,d))<=F(1,E):fnd.add(F(j,d))
 assert len(fnd)<=1;ct['farey']+=1
for d,Q,xi,w0 in product((8,9,20),(47,83),(11,-13,37),(1,3,7)):
 assert (F(xi*w0,d*Q)-F(xi*w0*pow(d,-1,Q),Q)-F(xi*w0*pow(Q,-1,d),d)).denominator==1
 ct['arch_reciprocity']+=1
print(dict(ct))