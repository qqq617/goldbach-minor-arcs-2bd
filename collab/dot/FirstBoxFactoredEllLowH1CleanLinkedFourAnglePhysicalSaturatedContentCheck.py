from math import gcd,lcm,isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter
cnt=Counter()
for d,Z,A,q in product((12,18,20,27,30,32,35),(1,5),(1,7),(41,43)):
 if gcd(d,Z*A)>1:continue
 for nu in range(-d+1,d):
  if not nu: continue
  w0=A*nu*pow(Z,-1,d)%d
  xq=-w0*pow(d,-1,q)%q
  for k,B in product((-3,-1,0,2,5),(-36,-24,-12,5,18,30,36)):
   x=xq+q*k; w=w0+d*x
   xi=gcd(w,d*B); a=gcd(xi,d); t=xi//a; D=d//a
   assert a==gcd(w,d)==gcd(nu,d) and gcd(t,D)==1 and B%t==0
   nu1=nu//a; Bt=B//t; y=w//xi
   assert gcd(y,D*Bt)==1 and y%q==0 and gcd(Z*t,D)==1
   o=A*nu1*pow(Z*t,-1,D)%D;j=(y-o)//D
   assert 0<o<D and y==o+D*j and w==d*t*j+a*t*o
   cnt['saturated_rt']+=1
   for p,Delta in product((47,53),(-3,-1,1,2)):
    check1=(w-d*B*Delta)%p==0
    check2=(o+D*j-D*Bt*Delta)%p==0
    assert check1==check2;cnt['singleton_centers']+=1
   for eta in range(1,gcd(d,B)+1):
    if gcd(d,B)%eta:continue
    h=gcd(eta,a);ep=eta//h;c=gcd(eta,t);eb=eta//c
    assert D%ep==0 and Bt%eb==0 and h%c==0 and gcd(t,ep)==1
    v=t//c
    assert eta*xi==h*ep*a*c*v
    assert F(1,a*a*t*t*ep*eb)==F(1,a*a*c*h*v*v*ep*ep)
    assert F(1,a*t*ep*eb)==F(1,a*h*v*ep*ep)
    for p,pp,r,rp in product((47,53),(47,53),(1,4),(1,5)):
     Q=lcm(p,pp); delF=int(Q*(F(r,p)-F(rp,pp)))
     if not delF:continue
     assert delF%Q
     z0=A*delF*pow(Z*t*Q,-1,ep)%ep
     for z in (z0,z0+ep):
      m=Z*t*Q*z-A*delF
      assert m and m%ep==0
      cnt['lambda_carriers']+=1
    cnt['eta_fibers']+=1
assert F('.300185')/4+F('.0085')/2-F('.1700')/2==F('-.00570375')
assert (F('.300185')-F('.2899')-F('.027340'))/2==F('-.0085275')
print(dict(cnt))