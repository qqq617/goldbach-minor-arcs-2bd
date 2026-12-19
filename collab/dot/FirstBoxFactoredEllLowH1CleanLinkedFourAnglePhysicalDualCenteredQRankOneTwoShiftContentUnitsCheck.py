from fractions import Fraction as F
from itertools import product
from math import gcd,pi,exp,cos,sin

def modphase(x): return x % 1
def det(a,b): return a[0]*b[1]-a[1]*b[0]

# Exact a-tag phase, including shared duplicate period and affine a-center.
phase=classes=coincident=0
for e1,e2,wy,wk,C in product((1,3,5,15),(1,3,7,21),range(-4,5),range(-4,5),range(-2,3)):
    v=wy+wk
    S=[]
    for j1,j2 in product(range(e1),range(e2)):
        J=F(j1,e1)+F(j2,e2)
        left=modphase(F(j1*v,e1)-J*(wy-C))
        right=modphase(F(j1*(wk+C),e1)-F(j2*(wy-C),e2))
        assert left==right
        S.append(left)
        phase+=1
    assert all(x==0 for x in S)==((wy-C)%e2==0 and (wk+C)%e1==0)
    classes+=1
    if gcd(e1,e2)==3:
        compatible=v%3==0
        native=[a for a in range(e1*e2//3) if a%e2==0 and (a+v)%e1==0]
        assert len(native)==int(compatible)
        if compatible:
            for base in range(3):
                assert sum((a+b)%3==base for a,b in product(range(3),repeat=2))==3
        coincident+=1

# Smooth transform sign: direct midpoint quadrature against the analytic
# Fourier transform of a translated real Gaussian. The arch equals the
# same centered transform multiplied only by the explicit phase.
gauss=0
for B,J,w in product((.7,1.0,1.7),(-.4,0.,.6),(-.55,0.,.45)):
    M=8192
    D=28.0/M
    x0=-14.0+D/2
    rr=ii=0.0
    for k in range(M):
        x=x0+D*k
        amp=exp(-pi*(B*x+J)**2)
        rr+=amp*cos(-2*pi*w*x)*D
        ii+=amp*sin(-2*pi*w*x)*D
    aa=exp(-pi*(w/B)**2)/B
    z=2*pi*J*w/B
    assert abs(rr-aa*cos(z))<1.e-9 and abs(ii-aa*sin(z))<1.e-9
    gauss+=1

# True beta content, t-grid, surviving projected output sign and p-zero
# transverse division. Distinct left residue m=0 follows d<p here.
grids=current=clocks=0
for p,q,Q,z in ((3,7,13,2),(5,11,17,-1),(7,13,19,1)):
    Qp=p*q
    beta=(p*z+Qp,p)
    gam=(z,1)
    assert det(beta,gam)==Qp and gcd(gam[1],p)==1
    tvals=[]
    for j in range(p):
        u=(-Q*pow(Q,-1,Qp)*(Qp//p)*j,0)
        t=F(det(u,gam),Qp)
        assert det(beta,u)%Qp==0 and (t*beta[1]).denominator==1
        tvals.append(int(t*beta[1])%p)
    assert sorted(tvals)==list(range(p))
    for a in range(p):
        assert F(int(a!=0))-F(sum((a-t)%p!=0 for t in tvals),p)==F(1,p)-int(a==0)
        grids+=1
    for x,y in product(range(-7,8),range(-7,8)):
        ww=(p*y*Qp+z*p*x,p*x)
        m=det(ww,beta)//Qp
        assert det(ww,beta)%Qp==0 and m%p==0
        current+=1
    for d in range(2,p):
        if gcd(d,Qp)!=1: continue
        for nu,b0 in product(range(1,d),range(-8,9)):
            if not b0 or gcd(nu,d)!=1: continue
            eligible=[h for h in range(-1,2) if abs(F(h))<=F(d,p)
                      and (nu*b0-Qp*h)%d==0]
            assert bool(eligible)==(b0%d==0)
            assert all(h==0 for h in eligible)
            clocks+=1
S0=F(".299890")
a=F(".660") + F(".173") - F("1.270")
b=F(".660") + F(".346") - F("1.270")-S0
c=F(".660") + F(".170")-F(".289950")+F(".346")-F("1.270")
assert (a,b,c)==(F("-.437000"),F("-.563890"),F("-.383950"))
assert (F(".0085")-F(".1340"))/2+F(".1500925")+max(a,b,c)/4==F("-.0086450")
print(dict(exact_a_phases=phase,authenticated_class_tests=classes,real_gaussian=gauss,
           shared_period_tests=coincident,content_grids=grids,transverse_divisions=current,
           literal_d_clocks=clocks,raw=str(c),linear="-.008645"))
