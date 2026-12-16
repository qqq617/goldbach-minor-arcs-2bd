"""Finite fixed-tag and seven-mode checks for the canonical live 478 H5' box."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent / "codex"))
from check_445 import windows

M=10**6
axes=((149990,150010),)*3+((259990,260010),(289990,290010),(499990,500000),(62490,62500))
rows=list(product(*axes))
ds=(197200,200300)
lo_417=[];hi_417=[];lo_398=[];hi_398=[]
for row in rows:
    *xs,p,e=(Q(q,M) for q in row)
    T=Q(".9998")-3*xs[3]-e
    assert xs[3]>Q(".25") and 4*xs[3]+e+2*p-Q("1.9998")<xs[1]-Q(".0003")
    assert xs[1]<T<min(xs[3]-e-Q(".0002"),p/3) and T-Q(".0005")>=Q(".156770")
    tab={(side,op):(a,b) for a,b,side,op in windows(xs,p,e)}
    a,b=tab["D",("417",(3,),3,e)]
    lo_417.append(a);hi_417.append(b)
    a,b=tab["D",("398",(0,1),e,0)]
    lo_398.append(a);hi_398.append(b)
assert max(lo_417)<Q(".156770") and min(hi_417)>Q(".197200")
assert max(lo_398)<Q(".200300") and min(hi_398)>=Q(".25")
print("fixed-tag coverage intersections:",(max(lo_417),min(hi_417)),(max(lo_398),min(hi_398)))

cases=(("D",2850,51000,"d","De","g","g"),("D",51000,100150,"a","D","ge","g"),
       ("V",2850,40000,"ab","V","","g"),("V",40000,130000,"k","De","","g"),
       ("V",130000,149800,"d","Ve","",""),("V",149800,151400,"d","ge","",""),
       ("e",2850,31250,"d","De","g","g"))
count=0
for kind,alo,ahi,U,L,R,B in cases:
    z=[]
    for (*left,p,e),d,a in product(rows,ds,(alo,ahi)):
        q=p+e
        weights={"D":d,"V":p-d,"e":e,"g":a}
        weights[kind]-=a
        l,r,b=(sum(weights[k] for k in t) for t in (L,R,B))
        n=sum(dict(zip("abcdk",left))[i] for i in U)
        s=q-l
        f=n-l
        h=2*q+f-M
        assert 529000<=q<=562500 and 0<=min(r,b) and max(r,b)<=s
        z.append((f,133600-f,2*M-3*(n+s),s-h-r-b,s+b-2*h-r,2*n+2*r-3*h))
        count+=1
    got=tuple(map(min,zip(*z)))
    assert min(got)>=30
    print(kind,U,L,R,B,got)
assert count==3584
print(count,"strict corner checks")


# Open cushion at the right endpoint: J with U=P_k, l=V, R=1, B=e.
top=[]
for (*left,p,e),d in product(rows,(249800,250100)):
    n=left[-1];q=p+e;l=p-d;s=q-l
    f=n-l;h=2*q+f-M
    top.append((f,133600-f,2*M-3*(n+s),s-h-e,s+e-2*h,2*n-3*h))
assert min(map(min,top))>0
print("strict right-end cushion:",tuple(map(min,zip(*top))))
