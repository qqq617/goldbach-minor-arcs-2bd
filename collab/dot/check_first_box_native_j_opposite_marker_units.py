
from itertools import product
from fractions import Fraction as F
from math import gcd
nsel=nfold=ncrt=nie=0
for v,w in ((31,37),(2*41,3*53),(43,51)):
 for p,t,b,a1,a2 in product((5,7),(5,7),range(2,12),range(-8,9),range(-8,9)):
    D=a1*w-a2*v
    if not all((a1,a2,D)) or D%b or gcd(v*w,p*t*b)>1: continue
    k=F(D,b*v*w).numerator
    assert (b*k)%t==0 if D%t==0 else (b*k)%t!=0
    assert (b*k)%t==0 if (b%t==0 or D%(b*t)==0) else (b*k)%t!=0
    if p!=t and k%p==0:
        assert ((b*k)%t==0)==((b*(k//p))%t==0)
        nfold+=1
    nsel+=1
for u,r,b,p,t in ((11,17,4,7,5),(13,19,9,7,5),(17,19,5,5,7),(13,19,6,5,7),(17,23,9,7,7)):
    L=b*t*r; M=u*L
    for D in range(L):
        gamma=(D*pow(p,-1,r)*pow(b,-1,r))%r
        A=b*t*p*gamma*pow(t,-1,r)
        assert ((D-A)%L==0) == (D%(b*t)==0)
        for z in range(1,u,4):
            om=(D+z)%L
            a=r*t*z*pow(p,-1,u)%u
            xi=(a+u*((u*om-a)*pow(u,-1,L)%L))%M
            assert (xi-u*om)%L==0
            assert (xi-L*z*pow(b*p,-1,u)-u*om)%M==0
            assert (xi%r==0)==(om%r==0)
            assert (om*p*gamma*pow(t,-1,r)-xi*pow(u,-1,r)*p*gamma*pow(t,-1,r))%r==0
            eta=(xi*p*pow(t,-1,r))%r
            xi0=(a+u*((eta*t*pow(p,-1,r)-a)*pow(u,-1,r)%r))%(u*r)
            assert all((z0%u==a and z0*p*pow(t,-1,r)%r==eta)
                       for z0 in range(xi0,M,u*r))
            assert len(range(xi0,M,u*r))==b*t
            ncrt+=1
for p,pp,b,bp,k,kp in product((5,7),(5,7),range(2,14),range(2,14),range(1,8),range(1,8)):
    flags=((1 if (bp*kp)%p==0 else 0)|(2 if (b*k)%pp==0 else 0)|
           (4 if k%p==0 else 0)|(8 if kp%pp==0 else 0))
    v=sum((-1)**i.bit_count() for i in range(16) if (i&flags)==i)
    assert v==int(flags==0)
    nie+=1
print("raw selectors",nsel,"folded opposite flags",nfold,
      "active modulus CRT cells",ncrt,"four-gate inclusion-exclusions",nie)

from fractions import Fraction as F
from itertools import product
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
 '.25995 .26005','.29989 .300185','.199815 .20006',
 '.06245 .0625','0 .00262','.5624 .5625'))):
 p=b-a;c=n+r;S=r+b;v=S-p;h=n+S+q-1;j=c-l;sh=3*v+h-b
 raw=h+(p-S-b)/2
 fold=2*a+max(0,h+p+b+a-v)
 U=max(-l,-l+sh-n-2*r)
 U2=max(U,2*b+2*h-n-l-p,U+p-n)
 Ushort=max(-l,-l+sh-p-n-2*r)
 Rshort=max(-l,-l+sh-p-r-2*n)
 AX=max(-n,-r,sh-2*c,-2*n,-2*r)
 X1=(-p,U,2*b-l,-l)
 X2=(0,U2,2*b+2*p-l,p-l)
 XX=(-p,U,2*b+p-l,-l)
 pD=(-p,U,2*b+p-l,-l)
 Own=tuple(x-p for x in (0,Ushort,Rshort,-l))
 Sel=tuple(x+fold for x in Own)
 E={'axis':p/2+AX,'double_axis':AX,
    'delta_small':-p/2-F('.0083'),'delta_nonunit':p/2-2*min(n,r),
    'delta0':p/2+j-2*c,'omit':p/2-min(n,r),
    'local_u':p/2+F('.058')-n/2,'local_r':p/2+F('.077')-r/2}
 for i,name in enumerate(('whole','u','r','both')):
   E['one_'+name]=(X1[i]+X2[i])/2
   E['double_'+name]=XX[i]
   E['p_same_'+name]=(X1[i]+pD[i])/2
   E['one_own_left_'+name]=(Own[i]+X2[i])/2
   E['one_own_right_'+name]=(X1[i]+Sel[i])/2
   E['double_own_'+name]=(Own[i]+XX[i])/2
   assert Own[i]<=X1[i] and Sel[i]<=X2[i]
 assert b+p+3*v+h<2*(c+b+p)
 for k,x in E.items():
  for key,val in [(k,x),(k+'_W',raw+x/2)]:M[key]=max(M.get(key,-10),val)
assert M["one_whole_W"]==F("-.0117325")
assert M["one_u_W"]==F("-.0107575")
assert M["one_r_W"]==M["double_r_W"]==F("-.002265")
assert M["one_both_W"]==F("-.08039")
assert max(x for k,x in M.items() if "own_" in k and k.endswith("_W"))==F("-.0117325")
assert M["axis_W"]==F("-.0271075")
assert M["delta_small_W"]==F("-.0158825")
for k,x in M.items():print(k,format(float(x),'.9f'),x)
