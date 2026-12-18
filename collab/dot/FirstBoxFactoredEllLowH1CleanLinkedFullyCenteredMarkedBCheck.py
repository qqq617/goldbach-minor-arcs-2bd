from fractions import Fraction as F
from itertools import product
from math import gcd

C={"address":0,"phase":0,"carrier":0,"marked_center":0,"b_divisor":0}
for d,pa,q,nu,ba in product((7,8,9,10,25,27,32,49,77),(89,97),(101,103),
                            (-6,-5,-2,-1,1,2,5,6),(-5,-3,-1,1,2,4,7)):
    B=pa*ba
    if not 0<abs(nu)<d or gcd(11*pa*q*B,d)!=1:continue
    w0=(11*nu)%d
    assert w0
    n0=(-w0*pow(d,-1,pa))%pa
    wa=(w0+d*n0)//pa
    assert 0<wa<d and wa==w0*pow(pa,-1,d)%d
    for j in (-5,-1,0,1,8):
        w=w0+d*(n0+pa*j)
        assert w==pa*(wa+d*j) and ((w%q==0)==((wa+d*j)%q==0))
        for a,p,k in product((-7,-1,0,1,5),(107,109),(-5,-1,1,7)):
            if gcd(p,d*B)!=1:continue
            assert ((w-d*B*a)%p==0)==((wa+d*j-d*ba*a)%p==0)
            lhs=F(k*w*pow(d*B,-1,p),p)
            rhs=-F(k*j*pow(p,-1,abs(ba)),ba)-F(k*wa*pow(p,-1,abs(d*ba)),d*ba)+F(k*(wa+d*j),d*ba*p)
            assert (lhs-rhs)%1==0
            assert wa+d*j-d*ba*a and w-d*B*a
            C["phase"]+=1
            C["carrier"]+=2
        assert (w-d*B*31)%pa==0
        assert F(int((w-d*B*31)%pa==0))-F(1,pa)==1-F(1,pa)
        C["marked_center"]+=1
        C["address"]+=1

for pa,ba in product((89,97),range(-50,51)):
    if not ba:continue
    B=pa*ba
    assert B%pa==0 and B//pa==ba and int(B>0)==int(ba>0)
    C["b_divisor"]+=1

fp=lambda *a: tuple(map(F,a))
corners=[]
for S,N,PS,B,b,g,H,J in product(fp(".29989",".300185"),fp(".28995",".29005"),
        fp(".5624",".5625"),fp(".2899",".2903"),fp("0",".0054"),fp("0",".00275"),
        fp("0",".0085"),fp(".0220")):
    for K in (S/2,N+PS+S-1):
        U=b+2*S-B
        X=K+U-H
        E=H+3*S-U
        La=S-K
        R=S-b-2*g-B+(La-H)/2
        diag=E-X-2*La-K
        off=2*S-X-2*La-J
        arc1=E-3*S-La
        arc2=E-X-S-La
        corners.append((R+diag/2,R+off/2,R+arc1/2,R+arc2/2))
mx=tuple(max(column) for column in zip(*corners))
assert mx==fp("-.07072250","-.00585750","-.14495000","-.07072250")
print(C)
print(len(corners), *(f"{float(x):.8f}" for x in mx))
