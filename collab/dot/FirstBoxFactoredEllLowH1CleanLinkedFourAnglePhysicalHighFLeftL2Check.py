from fractions import Fraction as F
from math import gcd
from itertools import product
from collections import Counter
ct=Counter()
for f,M,AA,t,tp,nu,nup in product((4,7,17,21),(53,61,71),(5,11,13),(3,4,5,6,7,8,9,10),(3,4,5,6,7,8,9,10),(-7,-5,-2,1,3,5,7),(-7,-5,-2,1,3,5,7)):
 d=f*t;dd=f*tp
 if gcd(M*AA,d*dd)>1 or 2*abs(nu)>=d or 2*abs(nup)>=dd:continue
 a=F(AA*nu*pow(M,-1,d)%d,d)
 b=F(AA*nup*pow(M,-1,dd)%dd,dd)
 for s in (1,29,31):
  if gcd(s,d*dd)>1:continue
  h=(s*(a-b))%1
  assert (h==0)==(F(nu,t)==F(nup,tp))
  if h:assert min(h,1-h)>=F(1,f*t*tp)
  ct['frequency_pairs']+=1
for T,J in ((17,9),(43,12),(97,22),(140,15)):
 runs=Counter(F(nu,t) for nu in range(-J,J+1) if nu for t in range(T,2*T+1))
 lhs=sum(s*s for s in runs.values())
 rhs=sum(2*(J//max(t//gcd(t,tp),tp//gcd(t,tp))) for t in range(T,2*T+1) for tp in range(T,2*T+1))
 assert lhs==rhs;ct['energy_exact']+=1
assert F('.580100')-F('.130000')-F('.450925')==F('-.000825')
print(dict(ct))