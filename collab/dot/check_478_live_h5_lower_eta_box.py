"""Exact lower-eta live five-prime correction box and an old-gap witness."""
from itertools import product,combinations
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "codex"))
from check_445 import gap,mark
from check_478 import allrows,dot

M=10**6
axes=((149998,150002),)*3+((259998,260002),(289998,290002),(498997,499003),(60897,60903))
R=[[],[]]
for *xs,p,e in product(*axes):
    q=p+e; dL=xs[3]; b=xs[1]; T=999800-3*dL-e
    assert b<T<min(dL-e-200,Q(p,3)) and 4*dL+e+2*p-1999800<b-300 and T-500>158390
    for j,ends in enumerate(((158390,199050),(199050,Q(499003,2)))):
        for D in ends:
            n,l,B=(dL,D+e,0) if j==0 else (sum(xs[:2]),p-D,e)
            s=q-l; f=n-l; h=2*q+f-M
            assert 529000<=q<=562500 and 0<=B<=s
            R[j].append((f,133600-f,2*M-3*(n+s),s-h-B,s+B-2*h,2*n-3*h))
minima=[tuple(map(min,zip(*z))) for z in R]
assert minima==[(45,92885,198155,180092,19571,38441),
                (43,Q(166183,2),Q(337549,2),79187,Q(61357,2),Q(178129,2))]
assert min(min(t) for z in R for t in z)>=43
print("J margins:",minima)
pt=(149999,150000,289999,499000,60900,199050,150001,1)
a,b,k,p,e,j,c,_=pt
d=M-a-b-c-k; q=p+e; w=c+d
assert 142840<=a<b<c<d<k and w>=374600 and b+w<=563000 and k>=max(274750,w-126000)
assert d<=277400 and 274750<=k<=346640 and w<=c+d<=q-138880
assert max(d+k,b+c+d)<=q+200 and max(d+k,a+b+c)>502000 and M+4*p+e<=21*a+300
assert 145000<=a and c<=155000 and 286200<=k<=301500 and 253800<=d<=271100
assert 403000<=a+d<=c+d<=416900 and p>=493200 and e>=55400
T=999800-3*d-e
F0=T-300
assert T-500<j<p/2 and F0<j<p-j and p-j<p-F0
assert all(min(dot(f,pt) for f in z)<0 for name,z in allrows.items() if name!="region")
xs=[Q(n,M) for n in (a,b,c,d,k)]
p,e,j=(Q(z,M) for z in (p,e,j))
for count in range(1,4):
    for ix in combinations(range(5),count):
        for l in (p,p+e):
            f=sum(xs[i] for i in ix)-l
            assert not any(Q(".00015")<=f<=mark(xs[i],p+e) for i in ix)
gaps=gap(xs,p,e)
assert any(lo<j<hi for lo,hi in gaps)
print("old #445 gaps at witness:",gaps)
