"""Two-row #478 wedge: exact margins and an actual restored old-gap witness."""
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


# At the switch j=d-e-170 or at j=p/2; all tested margins affine.
rows=[]
for d,p,e,side in product((253800,271100),(493200,500000),(55400,62500),(0,1)):
    q=p+e; j=Q(p,2) if side else d-e-170
    f=d-j;s=q-j;h=2*q+f-M
    c0,c1,c2,_,c4=J(d,j,e,e,q)
    rows.append((f,c0,c1,c2,c4,s-e))
assert mins(rows)==(3800,70930,124490,41400,69590,246600)
assert 500000/Q(3)-500 < 253800-62500-170
assert 271100-55400-170 < 493200/Q(2)
# s-2*h = j+2M-2d-3q >= 2M-d-3q-e-170 >=20.
assert 2*M-1999810-170==20

def cutoff(d,b,p,e):
    z=max(0,500000-2*d)
    lo=4*d+e+2*p+z-1999800
    hi=min(d-e-200,999800-3*d-e-z,Q(p,3))
    t0=min(b,Q(p,3))
    return (max(t0,hi) if b<=Q(p,3) and lo<=b-300 else t0),lo,hi

a,b,c,d,k,p,e,j=(148688,149336,149383,258270,294323,498261,61612,199357)
q=p+e;w=c+d
assert a<b<c<d<k and a+b+c+d+k==M
assert 142840<a and b+w<=563000 and k>=max(274750,w-126000) and w>=374600
assert d<=277400 and 274750<=k<=346640
assert max(d+k,b+c+d)<=q+200 and c+d<=q-138880 and d+k>502000
assert M+4*p+e<=21*a+300 and 529000<=q<=562500
assert 145000<=a and c<=155000 and 286200<=k<=301500 and 253800<=d<=271100
assert 403000<=a+d<=c+d<=416900 and p>=493200 and e>=55400
T,lo,hi=cutoff(d,b,p,e)
j0=T-500; js=d-e-170; f0=d-e-j0
assert j0==162878 and j0<js<j<Q(p,2)
assert j+600>hi and d+3*q+e<=1999810 and f0==33780
assert mark(Q(d,M),Q(q,M))*M==46108
assert min(a417(f0,q,d))>0
assert not 259000<=d<=259700 and b+c+d-q<40
pt=(a,b,k,p,e,j,c,1)
assert all(min(dot(v,pt) for v in rr)<0 for nm,rr in allrows.items() if nm!="region")
xs=tuple(Q(n,M) for n in (a,b,c,d,k));p,e,j=(Q(n,M) for n in (p,e,j))
for size in (1,2,3):
    for ii in combinations(range(5),size):
        n=sum(xs[i] for i in ii)
        for l in (p,p+e):
            assert not any(Q(".00015")<=n-l<=mark(xs[i],p+e) for i in ii)
        for m in range(8):
            l=sum(z for i,z in enumerate((j,p-j,e)) if m>>i&1)
            f=n-l;h=2*(p+e)+f-1;s=p+e-l
            assert f<=0 or 2*h>=s or 3*h>=2*n
assert (Q(".199023"),Q(".199692")) in gap(xs,p,e) and Q(".199023")<j<Q(".199692")
print("16 exact upper-row corners; fixed .000020 margin on the coupled gate; exact restored old-gap witness",gap(xs,p,e))
