from fractions import Fraction
from math import gcd, sqrt
from itertools import product

counts=[0,0,0]
for u,Q in product((5,7,11,13),(17,19,17*23,19*23)):
  for beta in range(2,30):
    if gcd(u*beta,Q)>1 or gcd(u,beta)>1: continue
    for B,j in product(range(-33,34),range(-11,12)):
      b0=(B*pow(u*beta,-1,Q))%Q
      w=(u*beta*b0-B)//Q
      assert (w+j)%beta==0 if (B-j*Q)%beta==0 else (w+j)%beta!=0
      if (w+j)%beta: continue
      n=(B-j*Q)//beta
      assert ((w+j)//beta+n*pow(Q,-1,u))%u==0
      assert (((w+j)%(u*beta))==0)==(n%u==0)
      counts[0]+=1
      for a in (-39,-3,0,1,7,19):
        assert Fraction(b0*a,Q)+Fraction(j*a,u*beta)==(
           Fraction(B*a,u*beta*Q)+Fraction(a*(w+j),u*beta))
        counts[1]+=1
for u in (5,7,11,13):
    w=[0]+[i+1 for i in range(u-1)]
    m=Fraction(sum(w),u-1)
    ww=[0]+[Fraction(x)-m for x in w[1:]]
    assert sum(ww)==0 and ww[0]==0
    for b in range(u):
        assert sum(ww[(a-b)%u] for a in range(u))==0
        counts[2]+=1
pts=product((.28995,.29005),(.29989,.300185),(.5624,.5625))
maxerr=-1
for z,ss,q in pts:
    h=z+ss+q-1; pp=q-ss; v=ss-h
    assert v-.14>0 and .20<min(z,ss)
    ex=(h+ss+pp-3*z)/2
    assert ex<=-.07735
    assert (pp-z-ss)/2<-.16 and pp+h-2*z<-.16
    maxerr=max(maxerr,ex)
print(counts, "error exponent", maxerr)


