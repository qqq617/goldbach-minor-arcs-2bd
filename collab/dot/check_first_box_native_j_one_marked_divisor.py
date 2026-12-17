
from collections import defaultdict
from itertools import product
from math import isqrt
isprime=lambda p:p>=2 and all(p%d for d in range(2,isqrt(p)+1))

# Exact signed oriented grouping and reflection, on arbitrary local-label values.
n_direct=n_grouped=n_symmetric=n_principal=0
for R,B in ((5,8),(7,19),(11,27),(13,35)):
    ps=tuple(p for p in range(R,2*R) if isprime(p))
    bs=tuple(range(B,2*B))
    verts=tuple(product(ps,bs))
    fac={b:tuple(p for p in ps if b%p==0) for b in bs}
    assert max(map(len,fac.values()))<=1
    nested=defaultdict(list)
    for b,divs in fac.items():
        for p in divs:
            nested[p].append(b)
    for n in (1,3,7,11):
      for mask in range(4):
       for pdiag in (False,True):
        def test(p,b,i):
            # Toy centered exact coefficients with true classes (x mod u, y mod r).
            x=(b+i)%3; y=(2*b+i)%5
            a=((p*b+i*n)%11)-5
            return ((x if mask&1 else -1,y if mask&2 else -1),a if n%p else 0)
        F={(p,b):[test(p,b,i) for i in range(4)] for p,b in verts}
        orientations=[0,0,0,0]
        for (p,b),(pp,bp) in product(verts,repeat=2):
            if pdiag and p!=pp or not pdiag and p==pp: continue
            event=bp%p==0
            ref=b%pp==0
            if not(event or ref): continue
            for (key,x),(keyp,y) in product(F[p,b],F[pp,bp]):
                if key!=keyp: continue
                orientations[0]+=x*y*event
                orientations[1]+=x*y*ref
                orientations[2]+=x*y*(event and ref)
                orientations[3]+=x*y*(event or ref)
                n_direct+=1
        assert orientations[0]+orientations[1]-orientations[2]==orientations[3]
        assert orientations[0]==orientations[1]
        grouped=0
        left_mass=right_mass=0
        for p in ps:
            A=defaultdict(int)
            for b in bs:
                for k,z in F[p,b]: A[k]+=z
            for bp in nested[p]:
                C=defaultdict(int)
                for pp in ps:
                    if pdiag and p!=pp or not pdiag and p==pp: continue
                    for k,z in F[pp,bp]: C[k]+=z
                for k,v in A.items():grouped+=v*C[k]
                left_mass+=sum(z*z for z in A.values())
                right_mass+=sum(z*z for z in C.values())
                n_grouped+=1
        assert grouped==orientations[0]
        assert grouped*grouped<=left_mass*right_mass
        n_symmetric+=1
    n_principal+=sum(len(v) for v in fac.values())
print("signed records",n_direct,"orientation groups",n_grouped,
      "projection/overlap identities",n_symmetric,"marked lifts",n_principal)

from itertools import product
from fractions import Fraction as F
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
 '.25995 .26005','.29989 .300185','.199815 .20006',
 '.06245 .0625','0 .00262','.5624 .5625'))):
 p=b-a;c=n+r;S=r+b;v=S-p;h=n+S+q-1;j=c-l;sh=3*v+h-b
 raw=h+(p-S-b)/2
 U=max(-l,-l+sh-n-2*r)
 U2=max(U, 2*b+2*h-n-l-p, U+p-n)
 AX=max(-n,-r,sh-2*c,-2*n,-2*r)
 E={
  'whole':b/2-p,
  'u':(a+U+U2)/2,
  'r':2*b-l,
  'both':b/2-l,
  'p_same':a/2-p,
  'p_same_u':a/2+U,
  'p_same_r':(a+3*b)/2-l,
  'p_same_both':a/2-l,
  'axis':b/2+AX,
  'axis_p_same':a/2+AX,
  'delta_u':b/2-2*n,
  'delta_r':b/2-2*r,
  'delta_0':b/2+j-2*c,
  'delta_c_nonzero':b/2-2*c,
  'small_delta':b/2-p-F('.0083'),
  'omit_u':b/2-n,
  'omit_r':b/2-r,
  'omit_both':b/2-c,
  'low_graph_u':b/2+F('.058')-n/2,
  'low_graph_r':b/2+F('.077')-r/2,
 }
 for k,x in E.items():
  for key,val in [(k,x),(k+'_W',raw+x/2)]:M[key]=max(M.get(key,-10),val)
assert M["whole_W"]==F("-.0117325")
assert M["u_W"]==F("-.0101025")
assert M["r_W"]==F("-.0335150")
assert M["both_W"]==F("-.0803900")
assert max(x for k,x in M.items() if k.startswith("p_same") and k.endswith("_W"))==F("-.0113050")
assert max(x for k,x in M.items() if k.startswith("axis") and k.endswith("_W"))==F("-.0264525")
assert max(x for k,x in M.items() if k.startswith(("delta","small_delta","omit","low_graph")) and k.endswith("_W"))==F("-.0158825")
for k,x in M.items():print(k,format(float(x),'.9f'),x)
