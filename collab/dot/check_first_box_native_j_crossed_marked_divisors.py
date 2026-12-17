from itertools import product
from math import gcd, isqrt
from collections import defaultdict

# Graph and fixed-b injection, with a genuinely new edge:
num_edges = num_injective = num_group = num_crt = 0
for B,R in ((14,10),(31,20),(60,32),(94,49)):
    isprime=lambda p: p>=2 and all(p%i for i in range(2,isqrt(p)+1))
    P=tuple(p for p in range(R,2*R) if isprime(p))
    vertices=tuple(product(P,range(B,2*B)))
    byb=defaultdict(list)
    byp=defaultdict(list)
    for p,b in vertices:
        byb[b].append(p)
        byp[p].append(b)
    edges=tuple((i,(pp,bp)) for i in vertices for p,b in (i,)
                for pp in P if pp!=p and b%pp==0 for bp in byp[pp] if bp%p==0)
    deg=defaultdict(int)
    for i,j in edges:
        deg[i]+=1
        p,b=i;pp,bp=j
        assert b!=bp and p!=pp
    assert max(deg.values(), default=0) <= 1+(B-1)//R
    for (p,b),(pp,bp) in product(vertices, repeat=2):
        if p==pp: continue
        if gcd(p*b,pp*bp)>max(b,bp) or p*b==pp*bp:
            assert b%pp==0 and bp%p==0
    # Every grouping is chosen with the actual labels, before vertex estimates.
    for mask in range(4):
        for i,j in edges:
            p,b=i;pp,bp=j
            left=[(k*pow(p,-1,101*103))%(101*103) for k in (b,b+1,3*b)]
            right=[(k*pow(pp,-1,101*103))%(101*103) for k in (bp,bp+1,3*bp)]
            v1=sum((a+2*z)%17*(t+1) for t,a in enumerate(left) for z in range(2))
            v2=sum((a+2*z)%17*(t+1) for t,a in enumerate(right) for z in range(2))
            terms=0
            for t,a in enumerate(left):
                for s,z in enumerate(right):
                    flags=(1 if (a-z)%101==0 else 0)|(2 if (a-z)%103==0 else 0)
                    value=(t+1)*(s+1)
                    ie=sum((-1)**h.bit_count() for h in range(4)
                           if (h&flags)==h)
                    assert ie==int(flags==0)
                    if (flags&mask)==mask:
                        terms+=value
            assert terms>=0 and 2*v1*v2<=v1*v1+v2*v2
            num_group+=1
    num_edges+=len(edges)
    c=101*103
    possible=tuple((p,nu) for p in P for nu in range(-8,9) if nu%p and gcd(nu,c)==1)
    for b in range(B,2*B):
        if gcd(b,c)>1: continue
        assert len({nu*pow(p*b,-1,c)%c for p,nu in possible})==len(possible)
        num_injective+=len(possible)

p,b,pp,bp,v,w,c=5,7,7,5,53,59,101*103
d0=(w+v)//b
d1=(w-3*v)//bp
assert p*b==pp*bp and d0!=d1
assert gcd((d0*pp-d1*p),c)==1 # actual effective labels differ at both primes

# Joint r residue: Fourier exponents and b physical lifts, no b-squarefree premise.
for u,r,b,p in ((11,17,4,7),(13,17,9,5),(11,19,8,7),(17,19,21,7)):
    M=u*r*b
    for z in range(1,u,3):
        for omega in range(0,b*r,2):
            xi=(r*z*pow(p,-1,u)
                +u*((u*omega-r*z*pow(p,-1,u))*pow(u,-1,b*r)%(b*r)))%M
            assert (xi-r*z*pow(p,-1,u))%u==0 and (xi-u*omega)%(b*r)==0
            assert (xi - (r*b*z*pow(p*b,-1,u)+u*omega))%M==0
            for eta in range(r):
                lifts=[x for x in range(xi%u,M,u) if (p*x)%r==eta]
                assert len(lifts)==b
                num_crt+=1
print("crossed graph edges",num_edges,"fixed-b injective labels",num_injective,
      "actual-label IE groups",num_group,"CRT lift cells",num_crt)

from fractions import Fraction as F
from itertools import product
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
 '.25995 .26005','.29989 .300185','.199815 .20006',
 '.06245 .0625','0 .00262','.5624 .5625'))):
 p=b-a;c=n+r;S=r+b;v=S-p;h=n+S+q-1;j=c-l;sh=3*v+h-b
 raw=h+(p-S-b)/2
 E={
  'whole':a-p,
  'u1':a-l,
  'u2':a-l+sh-n-2*r,
  'r':a+b-l,
  'both':a-l,
  'nonzero_reintro':a+b-c-l,
  'axis_u':a-n,
  'axis_r':a-r,
  'axis_shape':a+sh-2*c,
  'axis_mean_u':a-2*n,
  'axis_mean_r':a-2*r,
  'delta_u':a-2*n,
  'delta_r':a-2*r,
  'delta_0':a+j-2*c,
  'delta_c_nonzero':a-2*c,
  'small_delta':a-p-F('.0083'),
  'omit_u':a-n,
  'omit_r':a-r,
  'omit_both':a-c,
  'low_graph_u':a+F('.058')-n/2,
  'low_graph_r':a+F('.077')-r/2,
 }
 for k,x in E.items():
  for key,val in [(k,x),(k+'_W',raw+x/2)]:
   M[key]=max(M.get(key,-10),val)
 assert 2*p>b and j>max(n,r) and p+j<c and b+sh<2*(c+b)
assert M["whole_W"]==F("-.0260475")
assert M["u2_W"]==F("-.010650")
assert M["r_W"]==F("-.0647650")
assert M["both_W"]==F("-.0960150")
assert max(x for k,x in M.items() if k.startswith("axis") and k.endswith("_W"))==F("-.0407675")
assert max(x for k,x in M.items() if k.startswith(("delta","small_delta","omit","low_graph")) and k.endswith("_W"))==F("-.0301975")
for k,x in M.items():print(k, format(float(x),'.9f'),x)
