from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
th=F(7,64); a=F(".018"); tails=F(".001"); bump=F(".0007")
worst={}
for x,y,d,pi,e in product(*frame):
    N=x+y; B=pi+e-d; L=N-B; H=N+d+pi+e-1; G=L-a; J=2*d-H
    base=a+2*H+F(1,2)+th+(G+J)/2-2*N-d
    vals={
       "bare (unpaid)":base,
       "input principal":base-d+(J-L)/2,
       "output principal":base-d/2+(J-d)/2,
       "both principal":base-3*d/2+(J-L)/2,
       "input principal with explicit costs":base-d+(J-L)/2+3*bump+tails/2,
       "output principal with explicit costs":base-d/2+(J-d)/2+3*bump+tails/2,
       "both principal with explicit costs":base-3*d/2+(J-L)/2+3*bump+tails/2,
       "upper integer lock height minus R":L+G-d,
       "zero carriers":2*d-N,
       "single grid first width inverse":H-d,
       "single grid second AP width inverse":d-J,
       "auxiliary cutoff tail":-tails,
       "bump approximation":-bump,
    }
    for k,v in vals.items():worst[k]=max(worst.get(k,v),v)
for k,v in worst.items():
    if "unpaid" not in k: assert v<0
    print(k,f"{float(v):.12f}",v)

r,rp,p,pp=5,7,11,13
R=r*rp; S=p*pp; Q=R*S; q1=r*p; q2=rp*pp
phases=grid=shared_pp=delta_checks=0
for nu,w,ag,A in product(range(2,29),range(14,38),(2,3,4),range(12,40)):
    V=ag*nu+p*w
    if gcd(w,ag*Q)>1 or gcd(V,R*w)>1 or gcd(A,Q)>1 or nu%p==0:
        continue
    assert gcd(nu,w)==1 and gcd(V,ag*p)==1
    c=R*w; x=V*pow(ag,-1,c)%c
    for h1,h2 in ((-4,-3),(3,1),(2,-2),(0,2),(-2,0),(0,0)):
        n=h1*q2-h2*q1
        a0=F(A*n*pow(pp*x,-1,c),c)-F(A*n*p,nu*Q*w)
        a1=F(-A*ag*h1*pow(r*w,-1,V),V)-F(A*p*h1,nu*r*V)
        a1+=F(A*ag*p*h2*pow(rp*w,-1,pp*V),pp*V)+F(A*p*p*h2,nu*pp*rp*V)
        assert (a0-a1).denominator==1
        phases+=1
    e1=-A*ag*pow(r*w,-1,V)%V
    e2=A*ag*p*pow(rp*w,-1,pp*V)%(pp*V)
    for k,l in ((-4,1),(0,0),(2,-3),(4,2)):
        x1=e1+k*V; x2=e2+l*pp*V
        assert (x1*r*nu-A*p)%V==0 and (x2*rp*nu+A*p*p)%V==0
        z1=(x1*r*nu-A*p)//V; z2=(x2*rp*nu+A*p*p)//V
        assert (x1*r-ag*z1)%p==0 and (x2*rp-ag*z2)%p==0
        j1=(x1*r-ag*z1)//p; j2=(x2*rp-ag*z2)//p
        assert nu*j1-w*z1==A and nu*j2-w*z2==-A*p
        assert V*j1==x1*r*w+A*ag and V*j2==x2*rp*w-A*ag*p
        assert j2%pp==0
        assert (z2+p*z1)%nu==0 and (j2+p*j1)%w==0
        delta=(z2+p*z1)//nu
        assert delta==(j2+p*j1)//w
        assert (p*j1+ag*z1)%r==0
        assert (V*delta-p*(p*j1+ag*z1))%rp==0
        assert (w*delta-p*j1)%pp==0
        assert F(x1, V)-F(A*p,nu*r*V)==F(z1,nu*r)
        assert F(x2,pp*V)+F(A*p*p,nu*pp*rp*V)==F(z2,nu*pp*rp)
        grid+=1;shared_pp+=V%pp==0
    # Arbitrary off-hit matrix witnesses, not only rows selected by eta.
    z0=-A*pow(w,-1,nu)%nu
    for t,delta in ((-3,0),(1,2),(3,-11),(7,14)):
        z=z0+t*nu; j=(A+w*z)//nu
        u1=p*j+ag*z; u2=V*delta-p*u1; j2=w*delta-p*j
        assert (u1%r==0)==((p*(-j)+ag*(-z))%r==0)
        # For M=[w,nu;-j,-z], test output (-delta/p) on [p:ag].
        assert (u2%rp==0)==((V*delta-p*u1)%rp==0)
        assert (j2%pp==0)==((w*delta-p*j)%pp==0)
        assert nu*(w*delta-p*j)-w*(nu*delta-p*z)==-A*p
        delta_checks+=1
assert shared_pp
print("reciprocity",phases,"det grids",grid,"incl p'|Vp",shared_pp,"flag cells",delta_checks)

# Represent the finite orbit projection via actual orbit averaging, and
# check the constant mean on each determinant class after the w-unit mask.
finite=0
for l in (3,5,7,11):
    for det in (1,l-1):
        mats=[(u,v,w,z) for u,v,w,z in product(range(l),repeat=4)
              if (u*z-v*w)%l==det]
        for p_orb in (False,True):
            for src in ((1,0),(1,1)):
                if src==(1,0):srcs=[src]
                else:srcs=[(1,s) for s in range(1,l)] if p_orb else [src]
                for dst in ((1,0),(1,1)):
                    dsts=[(1,s) for s in range(1,l)] if p_orb and dst!=(1,0) else [dst]
                    acc=0
                    for u,v,w,z in mats:
                        if u==0:continue
                        for a,b in srcs:
                            for f,g in dsts:
                                hit=((u*a+v*b)*g-(w*a+z*b)*f)%l==0
                                acc+=(l+1)*hit-1
                    value=F(acc,(l+1)*len(mats)*len(srcs)*len(dsts))
                    expected=F(1,(l+1)**2) if src==(1,0) else -F(1,l*(l+1)**2)
                    assert value==expected
                    finite+=1
    # Projection of any affine nonfixed line onto torus invariants.
    norm=F(1,l-1)-F(1,l+1)
    assert norm==F(2,(l-1)*(l+1))
print("finite Haar cells",finite)

# Pointwise old integer sieve, including nonprimitive rows in the expansion.
def peel(a,b,c,d,t,col=0):
    det=a*d-b*c
    prim=gcd(a,b)==1
    u=(a,b)[col]
    if det%t:return int(prim and u%t==0)
    if u%t:return 0
    if (c,d)[col]%t:return 0
    vals=(a//t,b,c//t,d) if col==0 else (a,b//t,c,d//t)
    return int(gcd(vals[0],vals[1])==1)-peel(*vals,t,1-col)

divs=0
for a,b,c,d in product(range(-7,8),repeat=4):
    if a*d-b*c<=0:continue
    for t,j in product((2,3,5),range(2)):
        assert peel(a,b,c,d,t,j)==int(gcd(a,b)==1 and (a,b)[j]%t==0)
        divs+=1
print("column-peel cells",divs)
