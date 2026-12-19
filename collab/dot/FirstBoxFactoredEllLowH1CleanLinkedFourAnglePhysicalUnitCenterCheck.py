from fractions import Fraction as F
from itertools import product

def root_exp(p):
    for g in range(2,p):
        if len({pow(g,j,p) for j in range(p-1)})==p-1:return g

local=triple=ener=0
for p in (5,7,11,13,17,19):
 g=root_exp(p);lg={pow(g,j,p):j for j in range(p-1)}
 for d,B,w,Delta in product(range(1,p),range(p),range(p),range(1,p)):
  if (B*w)%p:
   hit=int((w-d*B*Delta)%p==0)
   U=hit-F(1,p-1);M=F(1,p*(p-1))
   h=(lg[w]-lg[d*B*Delta%p])%(p-1)
   rhs=F((p-1 if h==0 else 0)-1,p-1)
   assert U+M==hit-F(1,p) and U==rhs
  else:
   U=M=rhs=0
  local+=1
 for B in range(1,p):
  coeff={B*j%p:F(j*j-5,p) for j in range(1,min(5,p))}
  a=sum(coeff.values()); y=[0]+[coeff.get(x,0)-a/(p-1) for x in range(1,p)]
  assert sum(y)==0
  assert sum(z*z for z in y)/p==(sum(t*t for t in coeff.values())-a*a/(p-1))/p
  ener+=1
for (p,q,r), hits in product(((5,7,11),(7,11,13)),product((0,1),repeat=3)):
 ps=(p,q,r); U=[F(h)-F(1,t-1) for h,t in zip(hits,ps)]; M=[F(1,t*(t-1)) for t in ps]
 lhs=(U[0]+M[0])*(U[1]+M[1])*(U[2]+M[2])
 rhs=sum((M[0] if b[0] else U[0])*(M[1] if b[1] else U[1])*(M[2] if b[2] else U[2]) for b in product((0,1),repeat=3))
 assert lhs==rhs;triple+=1
print(local,ener,triple,'finite exact unit-center checks')