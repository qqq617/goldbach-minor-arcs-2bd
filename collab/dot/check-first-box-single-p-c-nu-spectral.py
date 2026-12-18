from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",".49995 .50000",".06245 .06250"))
worst={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; J=1-N-B; H=2*d-J; F0=N-B; X=F0+d; Y=2*d+H
    th=F(7,64); aux=F(".0005")
    assert 0<F0<H<d and X<2*d and 2*X<3*d and 0<Y+F(".001")<3*d
    base=H+d+F0/2-N; zero0=H-N-d
    aps=(X+H)/2-N+th+aux
    vals={
        "tiny L plateau":th*Y-H/2,
        "unpooled bare":base,
        "holo/continuous":base+aux,
        "actual proper old":base+H/2-d+th+aux,
        "right-new xi nonunit":base-d+th+aux,
        "input companions":base-d+th+aux,
        "ell zero three terms":aps,
        "xi zero seed":zero0,
        "output hole ell unit":base-d/2+th+aux,
        "output hole ell zero r":aps-d/2+th*(d+H),
        "actual raised right-new":H-B+F(1,4)-d/2+aux,
        "ordinary full new NOT PAID":H-B+F(1,4)-d/4+aux
    }
    for k,v in vals.items():worst[k]=max(worst.get(k,v),v)
assert tuple(worst.values())==tuple(map(F,(
    "-.023522890625","-.013550","-.013050","-.017405","-.103735",
    "-.103735","-.090035","-.437500","-.003705","-.14929875",
    "-.039310",".010705")))
for k,v in worst.items():print(k,f"{float(v):.12f}",v)

def crt(a,m,b,n):
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)

def eq(a,b):
    assert (a-b).denominator==1,(a,b)

projected=ell_zero=0
for r in (3,5,7,11):
    for A,ag,p,w,nu in product(range(1,r),range(1,r),range(1,r),range(1,r),range(r)):
        # Determinant reduces z to (A+c*nu)/w.
        U=(w*p+nu*ag)%r
        B=[]
        for c in range(r):
            z=(A+c*nu)*pow(w,-1,r)%r
            original=F(int((c*p+z*ag)%r==0))-F(int(bool(c and z)),r-1)
            main=int(bool(U) and (c*U+A*ag)%r==0)
            comp=F(1-int(c==0)-int(bool(nu) and (c*nu+A)%r==0),r-1)
            assert original==main-comp
            B.append(original)
            projected+=1
        assert sum(B)==-int(not U)+F(int(bool(nu)),r-1)
        ell_zero+=1

c_shift=nu_crt=holes=aps=0
for r,rp,pp,p,w,A,ag in (
      (3,5,7,11,13,18,1),(5,7,11,13,17,24,2),
      (7,11,13,17,15,20,3),(11,13,17,19,21,37,2)):
    if gcd(A,r*rp*pp)!=1:continue
    q=rp*pp; C=w*r*rp; C0=w*rp
    for ell,n,is_hole in product(range(-4,5),(-3,-1,1,2),(False,True)):
        den=rp if is_hole else q
        wb=pow(w,-1,den); k0=(w*wb-1)//den
        m=ell-r*n*p*k0
        L=ell*den+n*p*r
        # Full c-Poisson transform shift, including signed modes.
        assert F(m,w*r)+F(n*p*wb,den)==F(L,w*r*den)
        assert (m*pow(r,-1,w)-L*pow(r*den,-1,w))%w==0
        c_shift+=1
        res=crt(w*p*pow(ag,-1,r)%r,r,w*p*pow(ag,-1,rp)%rp,rp)
        G=w*(p*pow(ag,-1,r*rp)%(r*rp))
        assert G%(r*rp)==res
        for nu in range(1,2*w+1):
            U=w*p+nu*ag
            if gcd(nu,w)!=1 or gcd(U,r*rp)!=1:continue
            aw=F(-A*L*pow(r*q,-1,w)*pow(nu,-1,w),w)
            ar=F(-ell*A*ag*pow(w*U%r,-1,r),r)
            if is_hole:
                aw=F(-A*L*pow(r*den*pp,-1,w)*pow(nu,-1,w),w)
                ar=F(-ell*A*ag*pow(pp*w*U%r,-1,r),r)
            ap=F(-n*p*A*ag*pow((pp*w*U)%rp,-1,rp),rp)
            global_arg=F(-A*L*pow(pp,-1,C)*pow((nu+G)%C,-1,C),C)
            eq(aw+ar+ap,global_arg)
            # c=0 mod r companion (missing r in the ν modulus).
            G0=w*(p*pow(ag,-1,rp)%rp)
            eq(aw+ap,F(-A*L*pow(r*pp,-1,C0)*pow((nu+G0)%C0,-1,C0),C0))
            # z=0 mod r companion (r belongs to the unshifted inverse).
            if nu%r:
                G1=crt(0,w*r,w*p*pow(ag,-1,rp)%rp,rp)
                ar0=F(-ell*A*pow((w*nu)%r,-1,r),r)
                if is_hole: ar0*=pow(pp,-1,r)
                eq(aw+ap+ar0,F(-A*L*pow(pp,-1,C)*pow((nu+G1)%C,-1,C),C))
                holes+=1
            nu_crt+=1
    for xi,L,x in product(range(-3,4),(1,2,5,11),range(1,min(12,C0))):
        if gcd(x,C0)!=1:continue
        y=x*pow(r,-1,C0)%C0
        b=-A*L*pow(pp,-1,C0)
        eq(F(xi*pow(r,-1,C0)*x+b*pow(x,-1,C0),C0),
           F(xi*y+b*pow(r,-1,C0)*pow(y,-1,C0),C0))
        ur=-w*p*pow(ag,-1,r)%r
        eq(F(xi*pow(C0,-1,r)*ur,r),F(-xi*p*pow((ag*rp)%r,-1,r),r))
        aps+=1

pools={}
for p in (11,13):
    for ell,n in product(range(-9,10),(-5,-4,-3,-2,-1,1,2,3,4,5)):
        q=17*19; r=7; L=ell*q+p*n*r
        assert L not in pools
        pools[L]=(p,ell,n)
    seen=set()
    for ell,n in product(range(-15,16),(-5,-4,-3,-2,-1,1,2,3,4,5)):
        L=ell*17+p*n*7
        assert L and L not in seen
        seen.add(L)
print("input projector rows",projected,"exact ell-zero rows",ell_zero,
      "c shift rows",c_shift,"sewn ν CRT rows",nu_crt,"local companion rows",holes,
      "ν AP checks",aps,"disjoint amplifier labels",len(pools))
