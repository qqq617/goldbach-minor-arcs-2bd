from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from collections import Counter
def crt(pairs):
    Q=prod(p for p,a in pairs)
    return sum((Q//p)*pow(Q//p,-1,p)*a for p,a in pairs)%Q
cnt=Counter()
q=11;P=(13,17,19);Q=q*prod(P)
for d,m,nu,n,xi,ds in product((5,7,8,9),P,(-4,-1,1,5),(-3,-1,1,4),(-37,-8,-1,1,9,27),( (-3,-1,2), (3,-2,1) )):
 if not 0<abs(nu)<d or gcd(n,d)>1 or gcd(xi,Q)>1:continue
 w0=nu%d;B=n*m;ell=Q//m
 active=[(p,a) for p,a in zip(P,ds) if p!=m]
 rD=crt([(q,0)]+active);w_dual=d*xi*rD%ell
 assert w_dual%q==0 and w_dual!=0 and all((w_dual-d*xi*a)%p==0 and w_dual%p for p,a in active)
 assert (F(n*w_dual*pow(d,-1,ell),ell)-F(B*xi*rD,Q)).denominator==1
 r=(B*rD-w0*pow(d,-1,Q))%Q
 assert gcd(B,d)==1 and B and r%q==(-w0*pow(d,-1,q))%q and r%m==(-w0*pow(d,-1,m))%m
 assert all((d*r+w0-B*d*a)%p==0 for p,a in active)
 assert F(1,ell)/F(1,Q)==m
 cnt['returned']+=1
 for x in (-31,-1,0,1,14,36):
  w=w0+d*x; assert w!=0
  lhs=prod((F(int((x-r)%p==0))-F(1,p)) for p in (q,)+P)
  rhs=(F(int(w%q==0))-F(1,q))*(F(int(w%m==0))-F(1,m))*prod(F(int((w-d*B*a)%p==0))-F(1,p) for p,a in active)
  assert lhs==rhs;cnt['all_four_centers']+=1
print(dict(cnt))