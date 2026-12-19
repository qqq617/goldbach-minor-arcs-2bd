from fractions import Fraction as Q
from itertools import product
frame=[(".25995",".26005"),(".49995",".5"),(".06245",".0625"),
       (".199815",".200060"),(".13938",".149700")]
a,lam=Q(".012"),Q(".1393")
rows=[]
for y,p,e,d,w in product(*(tuple(map(Q,v)) for v in frame)):
    q=p+e; n=y+w; f=n+d-q; h=2*q+f-1
    rows.append(dict(f=f,nR=n+d,base=max(2*a-f,f-lam,3*a-lam),b2=q+f+a-Q(2,3),
      c1=8*a-y,c2=4*a-h,c3=Q(7,25)*y+a-h,c4=23*a-9*(y-h),c5=Q(3,2)*a+y/4-(2*q-1),
      D=2*f+h-y-a,zero=2*h+a-q,same=Q(5,4)*f+2*h-q+Q(1,4)-y/2-a/4,
      E=q+f+Q(3,2)*y-1,E2=4*q+5*f+2*y-3-a))
assert len(rows)==32
assert min(r["f"] for r in rows)==Q(".036645")
assert max(r["b2"] for r in rows)==Q(".62181")-Q(2,3)
for k,v in dict(f=".047410",nR=".609810",base="-.012645",c1="-.163950",c2="-.113545",
      c3="-.076759",c4="-.513660",c5="-.0417875",D="-.005020",zero="-.205880",
      same="-.0417425",E="-.000115",E2="-.005250").items():
    assert max(r[k] for r in rows)==Q(v)
assert Q(".300050")/2==Q(".150025") and Q(".300050")-Q(".149700")==Q(".150350")
print(len(rows),"exact correlated corners")
