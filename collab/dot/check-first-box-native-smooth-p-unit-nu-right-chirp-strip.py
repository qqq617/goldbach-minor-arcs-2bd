#!/usr/bin/env python3
from fractions import Fraction

u,r,rp=7,11,13
c=u*r*rp
cases=ex1=exrp=0
for xi in range(-8,9):
 for z in range(1,u):
  for x in range(1-r,0):
   for xp in range(1-rp,0):
    if (z-x-xp-xi)%r:
     continue
    for p in range(9,60):
     j,zz=divmod(p,u)
     a=(p-x)//r if (p-x)%r==0 else None
     ap=(p-xp)//rp if (p-xp)%rp==0 else None
     for e in (1,u,r,rp,u*r,u*rp,r*rp,c):
      ok=((e%u==0 or zz==z) and (e%r==0 or a is not None)
          and (e%rp==0 or ap is not None))
      if not ok:
       continue
      if e==1:
       assert (ap*rp-p-j*u-xi)%r==0
       ex1+=int(ap*rp-p-j*u-xi==0)
      if e==r:
       assert (x-ap*rp+j*u+xi)%r==0
      if e==rp:
       assert (xp+j*u+xi)%r==0
       exrp+=int(xp+j*u+xi==0)
      cases+=1
assert ex1 and exrp
z,sigma,q=map(Fraction,(".29005",".300185",".5625"))
assert z+3*q-2==-Fraction(".022450")
assert (3*z+sigma)/2+5*q/2-2==-Fraction(".0085825")
assert (z+sigma)/2+3*q-2==-Fraction(".0173825")
assert sigma+3*q-2==-Fraction(".012315")
assert (3*z+sigma)/2+5*q/2-2+Fraction(".0084")==-Fraction(".0001825")
print(f"{cases} exact right-residue re-Poisson cases; {ex1}/{exrp} nonvacuous integer-zero branches; exact margins")
