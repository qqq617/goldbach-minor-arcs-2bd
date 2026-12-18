from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd
R=[(".14995",".15005"),(".25995",".26005"),(".199815",".20006"),(".49995",".50000"),(".06245",".06250")]
t=Q(7,64); a=Q(".018"); out={}
for x,y,d,p,e in product(*(tuple(map(Q,z)) for z in R)):
    n=x+y; w=p+e-d; f=n-w; h=n+d+p+e-1; g=f-a
    K=w+3*d-n; Y=h+2*d; B=a/2+h+d+(w+f)/2-3*n/2
    for z,cut in ((0,Q(".153")),(1,Q(".040"))):
        d0=z*d; L=4*d+d0
        vals={
          "mean IE constant":B-d,
          "mean IE product":B-d+max(0,K+Y-L-d)/2,
          "mean constant":B,
          "mean product":B+(Y-K)/2+t*cut,
          "mean effective U":K-L,
          "seed":B+t-h/2,
          "prime low dual":d-(1-2*t)*(d+L-Y),
          "prime inverse length":B-d/2,
          "prime product length":B+(d-f-h)/2+t*cut,
          "untwisted inverse length":B+(h-2*d)/2,
          "untwisted product length":B-(f+d)/2+t*cut,
          "digit alias support":h-d,
        }
        for key,v in vals.items():
           k=(z,key);out[k]=max(out.get(k,v),v)
for (z,k),v in out.items():
    assert v<0
    print(z,k,f"{float(v):.12f}",v)

good=exceptional=phases=0
for b,r,d,s in permutations((5,7,11,13)):
    q1,q2=b*r,d*s
    for d0 in (1,r,d,s):
       L=q1*q2*d0
       for s0,d1 in ((s,d),(d,s)):
           if d0==s0:
               assert (L//s0)%s0==0
               exceptional+=1
               continue
           W=L//s0
           assert gcd(W,s0)==1 and W==q1*d1*d0
           for t0 in (1,2,-1,-2):
              for aA in (1,3,4):
                x=(-t0*aA*pow(q1,-1,s0))%s0
                dx=pow(x*W,-1,s0)
                assert (dx+pow(t0*aA*d1*d0,-1,s0))%s0==0
                Bx=(x*dx*W-1)//s0
                assert x*dx*W-s0*Bx==1
                yy=Q(3,2)
                P0=(-Q(dx,s0),1/(s0*L*yy))
                assert s0*W*P0[0]+dx*W==0
                assert Q(-1,s0)/(s0*W*P0[1])==-yy
                phases+=1
           good+=1
print("32 corners; exact divisor roles, excluded prime-square roles, phase cells:",good,exceptional,phases)
