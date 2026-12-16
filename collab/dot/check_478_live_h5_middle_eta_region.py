"""Broad independent live #478 correction slab and strict old-gate witness."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "codex"))
from check_445 import gap,mark
from check_478 import allrows,dot

M=10**6
out=[[],[]]
for d,p,e in product((259000,259700),(493200,500000),(55400,59550)):
    q=p+e
    assert 529000<=q<=562500 and 250000<d<279000
    assert 4*d+e+2*p-1999800<145000-300 and 155000<Q(p,3)
    T=min(Q(p,3),d-e-200,999800-3*d-e)
    assert T>155000 and T-500>=160650
    for j in (160650,198500):
        f=d-j-e
        h=2*q+f-M
        plus=max(0,Q(10*d-27*h,134),Q(20*d-67*h,134))
        out[0].append((f-150,d-2*f-h-200,749800-q-Q(5,4)*f-Q(d,2),
                       999800-q-f-Q(3*d,2)-plus))
    for j in (198500,250000):
        f=d-j
        h=2*q+f-M
        s=q-j
        assert 0<=e<=s
        out[1].append((f,133600-f,2*M-3*(d+s),s-h-2*e,s-2*h,2*d+2*e-3*h))
minima=[tuple(map(min,zip(*z))) for z in out]
assert minima==[(800,17750,Q(19975,2),11200),(9000,72400,137750,61650,450,97600)]
print("complete #417 and J margins:",minima)

a,b,c,d,k,p,e=(146744,147430,150425,259442,295959,499676,59393)
j=200900
w=c+d
q=p+e
assert a<b<c<d<k and a+b+c+d+k==M
assert 142840<a and b+w<=563000 and k>=max(274750,w-126000) and w>=374600
assert d<=277400 and 274750<=k<=346640
assert max(d+k,b+c+d)<=q+200 and c+d<=q-138880 and max(d+k,a+b+c)>502000
assert M+4*p+e<=21*a+300 and 529000<=q<=562500
assert 145000<=a and c<=155000 and 286200<=k<=301500 and 253800<=d<=271100
assert 403000<=a+d<=c+d<=416900 and p>=493200 and e>=55400
T=min(Q(p,3),d-e-200,999800-3*d-e)
assert T-500<j<Q(p,2) and T-300<j<p-j<p-(T-300)
pt=(a,b,k,p,e,j,c,1)
assert all(min(dot(v,pt) for v in rr)<0 for nm,rr in allrows.items() if nm!="region")
xs=tuple(Q(n,M) for n in (a,b,c,d,k))
p,e,j=(Q(n,M) for n in (p,e,j))
assert gap(xs,p,e)==[(Q(599753,3000000),Q(".201971"))] and Q(599753,3000000)<j<Q(".201971")
ngroup=0
for k in (1,2,3):
    for ii in combinations(range(5),k):
        n=sum(xs[i] for i in ii)
        for l in (p,p+e):
            assert not any(Q(".00015")<=n-l<=mark(xs[i],p+e) for i in ii)
        for m in range(8):
            l=sum(z for i,z in enumerate((j,p-j,e)) if m>>i&1)
            f=n-l
            h=2*(p+e)+f-1
            s=p+e-l
            assert f<=0 or 2*h>=s or 3*h>=2*n
            ngroup+=1
assert ngroup==200
print("strict witness in old gap",gap(xs,p,e),"#528 groupings:",ngroup)
