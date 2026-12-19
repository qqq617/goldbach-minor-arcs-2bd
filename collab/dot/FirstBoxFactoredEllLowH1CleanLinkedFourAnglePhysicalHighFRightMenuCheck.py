from fractions import Fraction as F
from math import gcd
from collections import Counter
from itertools import product
def cr(x,m):return x%m
Q=29*31*37*41;P=31*37*41;q=29;ZL=2
cnt=Counter()
for d,eta,qxi,nu,ne,ep,Ds in product((12,15,16,18,21,25),(1,2,3,4,5,6),(-35,-12,-1,1,19,46),(-4,-1,1,5),(-7,-3,-1,1,2,5),(1,-1),((0,-3,-1,2),(0,3,1,-2))):
 if d%eta or gcd(d,ZL*Q)>1 or gcd(qxi,Q)>1 or abs(nu)>=d:continue
 w0=(ep*nu*pow(ZL,-1,d))%d
 assert w0
 g=gcd(ne,eta);f=eta//g;n=ne//g
 assert gcd(n,f)==1 and f<=eta and d%f==0
 if f==0:raise AssertionError
 for p,D in zip((31,37,41),Ds[1:]):
  assert ((q*ne-eta*qxi*D)%p==0) == ((q*n-f*qxi*D)%p==0)
  assert ((eta*qxi)%p!=0 and (q*ne)%p!=0)==((f*qxi)%p!=0 and (q*n)%p!=0)
 assert (F(qxi*w0,d*Q)-F(qxi*w0*pow(d,-1,Q),Q)-F(qxi*w0*pow(Q,-1,d),d)).denominator==1
 cnt['truncated_phase']+=1
j=F('.290050')-F('.134000')+F('.027835')
X=F('.468605');S=F('.299815') # deliberately weaker than current σ lower corner
assert X-2*S+j/2-3*(3*S)/8<0
eps=F('.001')
assert F('.134000')-(2*F('.290050')-F('.450925'))-eps>0
assert 3*F('.299890')-F('.468605')>(3*F('.300185'))/4
assert F('.3715')/2+F('.300185')/32-F('.289900')/2-(F('.289950')+F('.027340'))/8-F('.134000')/8==F('-.00623046875')
print(dict(cnt),'signed phases; window and margin checks')