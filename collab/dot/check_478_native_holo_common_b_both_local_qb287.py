from itertools import product
from fractions import Fraction
base=(146161,147033,147325,499179,60769,147650)
W=[]
for ds in product((-5,5),repeat=6):
 a,b,c,pi,eta,S=[x+y for x,y in zip(base,ds)]
 N=a+b+c;q=pi+eta;H=N+q+S-10**6;FF=N-q+S;I=2*S-H
 G=287000;cut=100000
 # twice millionth exponent for small-a short and long; large-a B-main; +1.
 W.append((5*G+12*S-2*I-2*10**6-(10**6+144000-FF)+2*cut,
           3*G+8*S-2*I+2*FF-2*10**6,
           2*(G+2*S-10**6-cut)+(2*10**6-2*q+2*S+3200)-I,
           2*(G+4*S-10**6)))
out=tuple(max(x[j] for x in W) for j in range(4))
assert out==(-3235,-195624,-3929,-244760),out

# Fixed list; a is unit mod p, and P may be much shorter than p.
# For all product boxes, a*u*v has only divisor-fibre multiplicity in u*v.
from collections import Counter
from math import gcd
n=0
for p in (35,77,143):
 for a in range(2,14):
  if gcd(a,p)!=1:continue
  for D,V in ((2,2),(3,13),(10,22)):
   labels=Counter(a*d*v for d in range(1,D+1) for v in range(-V,V+1) if v)
   assert 0 not in labels and sum(labels.values())==2*D*V
   inds=Counter(a*u%p for u in range(-D*V,D*V+1))
   assert max(inds.values()) <= (2*D*V)//p+1
   n+=1
print("corner twice millionths; product-period cases:",out,n)