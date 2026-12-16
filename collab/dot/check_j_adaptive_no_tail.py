"""Exact original-axis and adaptive no-tail checks for nine literal boxes."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "codex"))
from check_445 import windows, join

data = {
 "31.12":((159956,162637,283249,394159,499639,62334),(162287,168164),"ABCD",(73779,133239,146587)),
 "31.13":((145610,149377,305942,399070,496559,62413),(149028,160252),"EACD",(84464,102229,123909)),
 "31.15":((157480,167104,280719,394697,499983,62436),(166754,168071),"FBCD",(52716,132377,144918)),
 "31.17":((151864,164044,301612,382480,496292,61539),(173101,175701),"AEBCD",(73593,88974,115990,133917)),
 "31.19":((147242,152154,301403,399201,499206,54453),(151805,154808),"EAGCD",(92310,114775,129666,138444)),
 "31.20":((150773,159118,309114,380995,497484,61751),(175859,178589),"AEBCD",(72344,84847,113890,132321)),
 "47.10":((157492,165358,288773,388377,497759,61335),(165009,171067),"ABCD",(74223,127085,142278)),
 "47.11":((159337,167646,286913,386105,499189,61103),(167296,172556),"FBGCD",(50202,129649,142023,150670)),
 "47.19":((149861,150906,298968,400264,498808,61251),(150557,160145),"AEHGCD",(83781,101316,120059,130325,140083)),
}
M=10**6
tol=11
modes=dict(zip("ABCDEFGH",(
 ("XY","v","1","a"),("Z","De","1","a"),("X","a","D","e"),("Y","a","D","e"),
 ("Z","v","1","a"),("XY","v","1","e"),("XY","Da","1","e"),("Z","Da","1","e"))))

def gates(n,q,l,r,b):
    s=q-l
    f=n-l
    h=2*q+f-M
    assert 529000<=q<=562500 and n>=133600 and 0<=r<=s and 0<=b<=s
    return (f,133600-f,2*M-3*(n+s),s-h-b-r,s+b-2*h-r,2*n+2*r-3*h)

def outer(rows,ds,coords):
    same=None
    for row in rows:
        *xs,p,e=(Q(z,M) for z in row)
        def slot(k):
            assert k in (0,e)
            return int(k==e)
        def key(op):
            return (*op[:3],slot(op[3])) if op[0]=="417" else (*op[:2],slot(op[2]),slot(op[3]))
        acc={(side,key(op)):(lo,hi) for lo,hi,side,op in windows(xs,p,e)}
        same=acc if same is None else {
            k:(max(same[k][0],acc[k][0]),min(same[k][1],acc[k][1]))
            for k in same.keys()&acc.keys()}
    intervals=[(lo,hi,k) for k,(lo,hi) in same.items() if lo<hi]
    y0,p0=coords[1],coords[4]
    lo=(min(Q(p0-tol,3),y0-tol-200)-500)/M
    hi=Q(p0+tol,2*M)
    d0,d1=(Q(z,M) for z in ds)
    for L,H in ((lo,d0),(d1,hi)):
        assert join(intervals,L,H)[0]==H

for tag,(coords,ds,chars,cuts) in data.items():
    rows=list(product(*[(n-tol,n+tol) for n in coords]))
    outer(rows,ds,coords)
    d0,d1=ds
    y0,p0=coords[1],coords[4]
    ym=y0-tol
    ya=ym-21
    Fhi=min(Q(p0+tol,3),y0+tol-200)-300
    Flo=min(Q(p0-tol,3),ym-200)-300
    Vhalf=Q(p0+tol-d0,2)
    edges=(47600,*cuts,min(Vhalf,ya))
    assert len(edges)==len(chars)+1 and all(a<b for a,b in zip(edges,edges[1:]))
    assert 95200<min(Q(p0-tol-d1,2),ya)
    assert (Vhalf<=ya)==(tag in ("31.15","31.17","47.11"))
    qq,vv,ff=[],[],[]
    for (x,y,z,w,p,e),d in product(rows,{q for q in (*ds,ym-20) if d0<=q<=d1}):
        lx=2*x+e+2*p-1499800
        hx=x-e-200
        ly=2*(y+e)+e+2*p-1499800
        assert lx<70000<hx<499800-x-e and ly<hx
        assert x<=y and y-200<499800-y-2*e and max(x+e,y+e)<250000
        assert 999800-3*z-e<y-200 and 999800-3*w-e<y-200
        a0=max(20,d-ym+40)
        assert 2*a0<50000<=Q(d,2) and 3*min(Q(p-d,2),ya)>p-d
        assert p-d-47600>Fhi
        ff.append((min(d-20,ym-40)-Fhi,ya-Fhi,Flo-a0-47600))
        for j,ends in enumerate(((a0,50000),(50000,Q(d,2)))):
            for a in ends:
                l,r=(d-a,e+a) if j==0 else (e+a,d-a)
                qq+=gates(y,p+e,l,r,r)
        for i,ch in enumerate(chars):
            U,L,R,B=modes[ch]
            n=sum(dict(zip("XYZW",(x,y,z,w)))[k] for k in U)
            for a in edges[i:i+2]:
                g=dict(zip("Dvae1",(d,p-d-a,a,e,0)))
                l,r,b=(sum(g[k] for k in j) for j in (L,R,B))
                vv+=gates(n,p+e,l,r,b)
    assert min(qq)>=40 and min(vv)>=21 and min(map(min,ff))>0
    print(tag,min(qq),min(vv),tuple(map(min,zip(*ff))))
