"""Five-label high-eta wedge: exact inequality margins and old-core witness."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "codex"))
from check_445 import gap,mark
from check_478 import allrows,dot

M=10**6
def a417(f,q,d):
    h=2*q+f-M
    return (f-150,d-2*f-h-200,749800-q-Q(5,4)*f-Q(d,2),
            999800-q-f-Q(3*d,2)-max(0,Q(10*d-27*h,134),Q(20*d-67*h,134)))
def J(n,l,r,b,q):
    f=n-l;s=q-l;h=2*q+f-M
    assert 0<=min(r,b) and max(r,b)<=s
    return (133600-f,2*M-3*(n+s),s-h-b-r,s+b-2*h-r,2*n+2*r-3*h)
def mins(gen):
    return tuple(map(min,zip(*gen)))

assert mins(J(c,j,e,e,p+e) for c,p,e,j in product((145000,155000),(493200,500000),(55400,62500),(144500,154980)))==(123100,281000,157500,147000,28500)
assert mins(a417(f,q,d) for f,q,d in product((170,30700),(548600,562500),(253800,268500)))==(20,36500,14675,3850)
assert mins(a417(d-e-j,p+e,d) for d,p,e,j in product((253800,268500),(493200,500000),(55400,62500),(175500,183000)))==(8150,44700,13150,4050)
S=[]
for d,p,e in product((253800,268500),(493200,500000),(55400,62500)):
    j=183000;q=p+e;h=2*q+d-j-e-M;s=p-j;S.append((s-2*h,2*d-3*h))
assert mins(S)==(21000,93000)
assert mins(J(u,p-j,0,e,p+e) for u,p,e,j in product((290000,310000),(493200,500000),(55400,62500),(183220,250000)))==(66800,132500,65000,5000,65000)

C=(148044,148139,148251,264922,290644,498687,62490)
for a,b,c,d,k,p,e in product(*[(z-5,z+5) for z in C]):
    assert d<=268500 and b+c+d-p-e>=40 and 2*c+d-p-e>=190

a,b,c,d,k,p,e=C;j=148121;q=p+e;w=c+d
assert a<b<c<d<k and a+b+c+d+k==M
assert 142840<a and b+w<=563000 and k>=max(274750,w-126000) and w>=374600
assert d<=277400 and 274750<=k<=346640
assert max(d+k,b+c+d)<=q+200 and c+d<=q-138880 and max(d+k,a+b+c)>502000
assert M+4*p+e<=21*a+300 and 529000<=q<=562500
assert 145000<=a and c<=155000 and 286200<=k<=301500 and 253800<=d<=271100
assert 403000<=a+d<=c+d<=416900 and p>=493200 and e>=55400
assert min(Q(p,3),d-e-200,999800-3*d-e)<b
assert b-500<j<Q(p,2)
assert d+3*q+e>1999810   # outside the separate two-label wedge
pt=(a,b,k,p,e,j,c,1)
assert all(min(dot(v,pt) for v in rr)<0 for nm,rr in allrows.items() if nm!="region")
xs=tuple(Q(n,M) for n in (a,b,c,d,k));p,e,j=(Q(n,M) for n in (p,e,j))
for k in (1,2,3):
    for ii in combinations(range(5),k):
        n=sum(xs[i] for i in ii)
        for l in (p,p+e):
            assert not any(Q(".00015")<=n-l<=mark(xs[i],p+e) for i in ii)
        for m in range(8):
            l=sum(z for i,z in enumerate((j,p-j,e)) if m>>i&1)
            f=n-l;h=2*(p+e)+f-1;s=p+e-l
            assert f<=0 or 2*h>=s or 3*h>=2*n
assert any(lo<j<hi for lo,hi in gap(xs,p,e))
print("five rows, 128 inclusion vertices, real old-gap witness",gap(xs,p,e))
