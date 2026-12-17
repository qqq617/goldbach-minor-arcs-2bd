
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
from collections import defaultdict
n_records=n_rank1=n_rank2=n_both=n_coprime=0
c=17*19
for H,ps,bs in ((22,(3,5,7),range(6,18)),(16,(5,7,11),range(9,22)),(9,(3,5,7),range(3,10))):
 for v,w in ((53,59),(2*53,2*59),(3*41,2*61),(3*61,3*53),(1801,2011)):
  if gcd(c,v*w)>1:continue
  s=gcd(v,w);v0=v//s;w0=w//s
  fibers=defaultdict(list)
  old_to_fold=set()
  for b in bs:
   if gcd(b*c,v*w)>1:continue
   for a1,a2 in product(range(-H,H+1),repeat=2):
    if not a1 or not a2:continue
    D=a1*w-a2*v
    if not D or D%b:continue
    old=F(D,b*v*w)
    for p in ps:
     if gcd(p,c*v*w)>1 or old.numerator%p:continue
     folded=old/p
     assert folded.denominator==old.denominator
     assert (old.numerator*pow(p*old.denominator,-1,c)
             -folded.numerator*pow(folded.denominator,-1,c))%c==0
     if a1%p==a2%p==0:
      assert folded==F((a1//p)*w-(a2//p)*v,b*v*w)
      assert gcd(a1,v)==gcd(a1//p,v) and gcd(a2,w)==gcd(a2//p,w)
      n_both+=1
     else:
      fibers[folded].append((p,b,a1,a2))
     old_to_fold.add((p,old,folded)); n_records+=1
  for y,records in fibers.items():
   K=y*v*w/s;assert K
   kap,q0=K.numerator,K.denominator
   boxT=max(p*b for p in ps for b in bs)
   boxj=boxT//q0
   lattice=tuple((j,a) for j,a in product(range(-boxj,boxj+1),range(-H,H+1))
                 if (w0*a-kap*j)%v0==0 and (j or a))
   for p,b,a1,a2 in records:
    T=p*b
    assert T%q0==0 and w0*a1-v0*a2==kap*(T//q0)
    assert (T//q0,a1) in lattice
   r2=any(x*z-y1*w1 for (x,y1),(w1,z) in combinations(lattice,2))
   if r2:
    assert len(lattice)<=18*(1+H*boxj/v0), (len(lattice),H,boxj,v0)
    n_rank2+=1
   else:
    # All true records have j>0, so the primitive lattice generator is unique.
    j0,a0=min((j,a) for j,a in lattice if j>0)
    a20=(w0*a0-kap*j0)//v0
    T0=q0*j0
    for p,b,a1,a2 in records:
     assert (p*b)%T0==0
     d=p*b//T0
     assert (a1,a2)==(d*a0,d*a20)
     assert T0%p==0
    n_rank1+=1
  assert len(old_to_fold)==len({(p,k0) for p,_,k0 in old_to_fold})
  n_coprime+=len(old_to_fold)
assert min(n_rank1,n_rank2,n_both)>0
print("folded raw records",n_records,"rank one fibers",n_rank1,"rank two fibers",n_rank2,
      "both short digits",n_both,"fixed-p template injections",n_coprime)

from fractions import Fraction as F
from itertools import product
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
 '.25995 .26005','.29989 .300185','.199815 .20006',
 '.06245 .0625','0 .00262','.5624 .5625'))):
 p=b-a;c=n+r;S=r+b;v=S-p;h=n+S+q-1;j=c-l;sh=3*v+h-b
 raw=h+(p-S-b)/2
 fold=2*a+max(0,h+p+b+a-v)
 dim=min(n,r)
 U=max(-l,-l+sh-n-2*r,2*b+2*h-n-l-p, -l+sh-2*n-2*r+p, -l+p-n)
 Rg=p+2*b-l
 Both=-l
 Us=max(-l,-l+sh-p-n-2*r)
 Rs=max(-l,-l+sh-p-r-2*n)
 # unit p∤ν restriction correction via positive divisor-degree:
 # axis correction uses same reduced aperture per p, max(J/R, local completion period)≤J.
 SelU=fold-p+Us
 SelR=fold-p+Rs
 SelBoth=fold-p-l
 E={
  'fold':fold,
  'self_whole':fold-p,
  'mixed_whole':(fold-p)/2,
  'mixed_u':(SelU+U)/2,
  'mixed_r':(SelR+Rg)/2,
  'mixed_ur':(SelBoth+Both)/2,
  'mixed_same_p':-p,
  'delta_small':-p/2-F('.0083'),
  'omit_u':p/2-n,
  'omit_r':p/2-r,
  'low_graph_u':p/2+F('.058')-n/2,
  'low_graph_r':p/2+F('.077')-r/2,
 }
 for k,x in E.items():
  for key,val in [(k,x),(k+'_W',raw+x/2)]:M[key]=max(M.get(key,-10),val)
 assert h<v-a and h-p>0
assert M["fold"]==F(".0126700")
assert M["self_whole_W"]==F("-.0210225")
assert M["mixed_whole_W"]==F("-.0092200")
assert M["mixed_u_W"]==F("-.0375300")
assert M["mixed_r_W"]==F("-.02516125")
assert M["mixed_ur_W"]==F("-.1091275")
assert M["delta_small_W"]==F("-.0158825")
for k,x in M.items():print(k,format(float(x),'.9f'),x)
