
from collections import defaultdict
from itertools import product
from math import gcd,lcm,isqrt

def primes(start,stop):
    return tuple(n for n in range(start,stop)
                 if n>=2 and all(n%d for d in range(2,isqrt(n)+1)))

n_tuples=n_pair=n_D0=n_D1=n_mod=n_support=n_multiset=0
for u in primes(47,130):
    ls=tuple(l for l in primes(7,37) if l*l>u and l<u)
    records=[]
    for l,g in product(ls,range(1,9)):
        d=u-l*g
        if d in primes(17,u) and 4*g<d:
            records.append((l,g,d,1+(u+l+g)%3))
    if not records:continue
    rs=primes(u+1,u+80)[::3]
    for r in rs:
        c=u*r
        A=2*(u+r)+2
        while gcd(A,c)>1:A+=2
        add=[A*g*pow(d,-1,c)%c for l,g,d,w in records]
        assert all(gcd(x,c)==1 for x in add)
        assert len(add)==len(set(add))
        n_support+=len(add)
        coeffs=defaultdict(int)
        weighted_quads=0
        for i,j in product(range(len(records)),repeat=2):
            coeffs[(add[i]+add[j])%c]+=records[i][3]*records[j][3]
        for ids in product(range(len(records)), repeat=4):
            ls,gs,ds,ws=zip(*(records[i] for i in ids))
            signs=(1,1,-1,-1)
            D0=(ls[0]+ls[1])*ls[2]*ls[3]-(ls[2]+ls[3])*ls[0]*ls[1]
            D1=sum(signs[j]*gs[j]*ds[(j+1)%4]*ds[(j+2)%4]*ds[(j+3)%4]
                   for j in range(4))
            CRT=sum(signs[j]*add[ids[j]] for j in range(4))%c==0
            assert CRT==(D0%u==0 and D1%r==0)
            if D0==0:
                assert sorted(ls[:2])==sorted(ls[2:])
                n_D0+=1
            if D1==0:
                assert sorted(ids[:2])==sorted(ids[2:])
                n_D1+=1
            if CRT:
                n_mod+=1
                weighted_quads+=ws[0]*ws[1]*ws[2]*ws[3]
                if sorted(ids[:2])==sorted(ids[2:]):n_pair+=1
            n_tuples+=1
        assert weighted_quads==sum(v*v for v in coeffs.values())
        n_multiset+=1

# Packed denominator uniqueness and unfolding p|k.
for p,v,w,i,j in product((11,13,17),(103,107),(109,113),(1,2,3,4,5,11,13,17),(1,2,3,4,5,11,13,17)):
    Q=v*w
    if i%p==0:
        from fractions import Fraction
        assert Fraction(i,p*Q)==Fraction(i//p,Q)
    else:
        assert p==next(z for z in (11,13,17) if (p*Q)%z==0)
assert n_D1==n_pair and n_tuples>n_mod>=n_pair>0
nonpaired=(
   (211,227,((17,6,109),(37,2,137),(19,6,97),(79,2,53)),False),
   (211,1091,((17,6,109),(19,2,173),(17,10,41),(19,8,59)),True))
for u,r,rr,zeroD0 in nonpaired:
    c=u*r; A=2
    ls,gs,ds=zip(*rr)
    assert all(d==u-l*g and 4*g<d and l*l>u and l<u for l,g,d in rr)
    assert all(z in primes(2,z+1) for z in (u,r,*ls,*ds))
    D0=(ls[0]+ls[1])*ls[2]*ls[3]-(ls[2]+ls[3])*ls[0]*ls[1]
    D1=sum((1 if i<2 else -1)*gs[i]*ds[(i+1)%4]*ds[(i+2)%4]*ds[(i+3)%4]
           for i in range(4))
    x=[A*g*pow(d,-1,c)%c for g,d in zip(gs,ds)]
    assert (x[0]+x[1]-x[2]-x[3])%c==0
    assert (D0==0)==zeroD0 and D0%u==D1%r==0 and D1!=0
    # At each fixed local r-coordinate, xi_u=0 projector coefficient vanishes:
    for a in x:
        assert len({((j*r*a)//r)%u for j in range(u)})==u
print("nonpaired CRT witnesses",len(nonpaired))
print("left weighted quadruples",n_tuples,"D0 zero",n_D0,
      "D1 paired",n_D1,"actual CRT matches",n_mod,
      "unit residues",n_support,"weighted fourth cells",n_multiset)

from fractions import Fraction as F
from itertools import product
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
 '.25995 .26005','.29989 .300185','.199815 .20006',
 '.06245 .0625','0 .00262','.5624 .5625'))):
 S=r+b;p=b-a;v=S-p;c=n+r;h=n+S+q-1;sh=3*v+h-b
 fold=2*a+max(0,h+p+b+a-v)
 E={'D0_only':2*(n-l)-r,'both_nonzero':n-r,
    'packed_shape':p+sh-2*c,'fold_shape':sh-p-2*c,
    'fold_less_R':fold-p,'unweighted_cap':h+(p-S-b)/2,
    'high_cap':h+(p-S-b)/2-F('.0042'),
    'sample_height':(n-l)+n+p-c,
    'same_long_extra':6*a+b+r+h-2*v}
 assert n<r and l<n and 2*l>n and n-l<l and n-l<n
 for k,x in E.items():M[k]=max(M.get(k,-10),x)
assert M["high_cap"]==F("-.0003075")
assert M["unweighted_cap"]==F(".0038925")
assert M["packed_shape"]<0 and M["fold_less_R"]<0
for k,x in M.items():print(k,format(float(x),'.9f'),x)
