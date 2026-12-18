from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
theta=F(7,64); a=F(".018")
worst={}
for x,y,d,pi,e in product(*frame):
    N=x+y; B=pi+e-d; L=N-B; H=N+d+pi+e-1; G=L-a
    J=2*d-H; R=2*d; S=2*d; Y=H+2*d
    assert J>d and J<2*d and L<d and G>0
    assert Y<3*d and (L+d)<3*d
    assert 1+L+Y-2*(R+N)==0
    assert 1+(L+d)+Y-2*(R+d/2+N)==0
    base=a+B+G-2*N
    r={
        "m=0":base+2*H-2*d,
        "double all-Maass high":base+theta+L/2+3*H/2,
        "double all-Maass low":base+theta+L/2+H/2+2*d*theta,
        "single holo-cont high":base+d/2+(L+d)/2+H,
        "single holo-cont low":base+d/2+(L+d)/2+H/2+2*d*theta,
        "single Maass high unpaid":base+d/2+(L+d)/2+H+theta,
    }
    for k,v in r.items(): worst[k]=max(worst.get(k,v),v)
for k,v in worst.items():
    if not k.endswith("unpaid"): assert v<0
    print(k, f"{float(v):.12f}", str(v))

r,rp,p,pp=5,7,11,13
R=r*rp; S=p*pp; Q=R*S; q1=p*r; q2=pp*rp
phase=shared=shared_A=translated=scaled=0
for u,w,ag,A in product((3,4,5,7,8,9,11,13,25,35,65,77),
                         range(19,58),(2,3,4),range(8,34)):
    v=w+ag*u
    if gcd(w,ag*u*Q)!=1 or gcd(v,R)!=1 or gcd(A,Q)!=1:
        continue
    y0=A*pow(v,-1,u)%u
    y1=next(y0+u*j for j in range(q1)
            if (v*(y0+u*j)-A)%(u*r)==0 and (w*(y0+u*j)-A)%(u*p)==0)
    y2=next(y0+u*j for j in range(q2)
            if (v*(y0+u*j)-A)%(u*rp)==0 and (w*(y0+u*j)-A)%(u*pp)==0)
    c=R*w
    for h1,h2 in ((-4,2),(4,-2),(3,2),(-2,-3)):
        n=h1*q2-h2*q1
        assert gcd(n,Q)==1
        original=F(-h1*y1,u*q1)+F(h2*y2,u*q2)
        new=F(A*ag*n*pow(S*v,-1,c),c)-F(A*n,u*Q*w)
        assert (original-new).denominator==1
        phase+=1; shared+=gcd(u,Q)>1; shared_A+=gcd(A,u)>1
    b=w*pow(ag,-1,c)%c
    assert gcd(u+b,c)==1
    for m in (-8,0,4,pp):
        assert (F(m*u,c)-F(m*(u+b),c)+F(m*pow(ag,-1,R),R)).denominator==1
        assert (F(A*ag*pow(S*v,-1,c),c)-F(A*pow(S*(u+b),-1,c),c)).denominator==1
        translated+=1
        for t in (p,pp,S):
            for z in (-3,1,2,5):
                if gcd(z,c)!=1: continue
                zp=t*z%c
                assert (F(t*m*z+A*pow(S*z,-1,c),c)
                        -F(m*zp+A*pow((S//t)*zp,-1,c),c)).denominator==1
                scaled+=1
assert shared and shared_A
print("exact phase/translation/scaling cells:",phase,translated,scaled,
      "; shared u/right:",shared,"; shared A/u:",shared_A)

# The analytic coefficient normalization is an inequality, not a finite proof
# of the spectral estimate. Check its exact arithmetic hypotheses and scale.
lev=0
for R0,d,d0,C0,Y in product((35,77),(1,2,3,6,17),(1,5,7,11,35),
                           (1,2,3,5,6,7,17,35,77),(1,21,90,133)):
    if gcd(d,R0*d0)!=1: continue
    L0=R0*d*d0
    if L0%C0: continue
    for old in range(1,d+1):
        if d%old or (L0//C0)%old: continue
        for A0 in (6,8,17,38,119,217):
            DA=gcd(old,A0); Dn=old//DA
            assert F(old*C0,L0)*(1+F(Y,Dn*C0))<=1+F(Y,R0)
            lev+=1
print("old-level normalization cells:",lev)
