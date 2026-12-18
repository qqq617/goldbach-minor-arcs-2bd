from fractions import Fraction as Q
from itertools import product
R=[(".14995",".15005"),(".25995",".26005"),(".199815",".20006"),(".49995",".50000"),(".06245",".06250")]
t=Q(7,64); a=Q(".018"); out={}
for x,y,d,p,e in product(*(tuple(map(Q,z)) for z in R)):
    n=x+y; w=p+e-d; f=n-w; h=n+d+p+e-1; g=f-a
    K=w+3*d-n; Y=h+2*d; B=a/2+h+d+(w+f)/2-3*n/2
    for z,cut in ((0,Q(".153")),(1,Q(".040"))):
        D=z*d
        vals={
          "low K constant":B+(2*d-K)*(Q(1,2)-t)+g*t,
          "low K length":B+(2*d-K)*(Q(1,2)-t)+(h-D)/2,
          "low Y constant":B-h/2+2*d*t,
          "low Y length":B+h*(t-Q(1,2))+(K-2*d-D)/2,
          "low product":B+(K+Y-4*d-D)/2-(1-t)*cut,
        }
        for key,v in vals.items():
           k=(z,key);out[k]=max(out.get(k,v),v)
for (z,k),v in out.items():
    assert v<0
    print(z,k,f"{float(v):.12f}",v)
