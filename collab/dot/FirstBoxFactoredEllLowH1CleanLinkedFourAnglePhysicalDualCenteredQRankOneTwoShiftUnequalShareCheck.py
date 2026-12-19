from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def divs(n): return tuple(k for k in range(1,n+1) if n%k==0)
def crt(a,b,U,p):
    return (a+U*((b-a)*pow(U,-1,p)%p))%(U*p)
def crtclass(v,e,a):
    return all((a+h)%m==0 for h,m in zip(v,e))

transforms=steps=witnesses=cosets=dups=ap=output=0
for p,U,V in ((5,21,143),(7,55,221),(11,65,133)):
    N0=U*V
    N=p*N0
    Q=p*U
    for c,z,zp,X,R in product((1,2),range(-2,3),range(-2,3),range(-4,5),range(-4,5)):
        if (z-zp)%p==0 or gcd(c,p)!=1: continue
        la=(-(R+c*zp*X)*pow(c*(z-zp),-1,p))%p
        lb=(X-la)%p
        assert (la+lb-X)%p==0 and (-c*(z*la+zp*lb)-R)%p==0
        transforms+=1
        for l,v in product(range(-2,3),repeat=2):
            u=crt((l*X+v*R)%U,la*(l-c*z*v)%p,U,p)
            assert u%U==(l*X+v*R)%U and u%p==la*(l-c*z*v)%p
            for gU,gV,gp in product((1,divs(U)[1]),(1,divs(V)[1]),(1,p)):
                g=gU*gV*gp
                q1=Q//(gU*gp)
                V1=V//gV
                assert F(g*u*pow(V,-1,Q),Q)%1 == F(u*pow(V1,-1,q1),q1)%1
                assert q1*g==Q*gV and q1%(U//gU)==0 and (u-(l*X+v*R))%(U//gU)==0
                steps+=1
            # Coinciding or distinct progressions at shared p on an integer line.
            ch=crt(0,la,U,p)%p
            cp=crt(0,lb,U,p)%p
            for j in range(-3,4):
                A=(l+j*ch)%p==0
                B=(v+j*cp)%p==0
                assert int(not A and not B)==1-int(A)-int(B)+int(A and B)
                ap+=1
    for e1,e2,m1,m2,v in product((1,divs(U)[1]),(1,divs(V)[1]),(1,p),(1,p),range(-6,7)):
        e=e1*e2*(p if p in (m1,m2) else 1)
        rr=[a for a in range(e) if crtclass((v,0,v,0),(e1,e2,m1,m2),a)]
        assert len(rr)==int(m1!=p or m2!=p or v%p==0)
        output+=1
        for j,n in product(range(e),range(-2,3)):
            # Signed AP phase is exact and independent of how n is split.
            for a in rr:
                assert F((j+e*n)*a,e)%1==F(j*a,e)%1
                cosets+=1
            if e%p==0:
                assert N*(j+e//p)//e-N*j//e==N0
                dups+=1
    for R,X,l,v in product(range(-4,5),range(1,12),range(-4,5),range(-4,5)):
        if gcd(X,N0)!=1: continue
        Z=(-R*pow(X,-1,N0))%N0
        for gu,gv in product((1,divs(U)[1]),(1,divs(V)[1])):
            U1,V1=U//gu,V//gv
            y=(l*X*pow(V1,-1,U1))%U1
            z0=(l*R*v*pow(V1,-1,U1))%U1
            k=(l*X-V1*y)//U1
            w=(l*R*v-V1*z0)//U1
            assert (z0+Z*y*v)%U1==0 and (w+Z*k*v)%V1==0
            witnesses+=2

D,S0,S1,Fmax,Xmin=map(F,(".290050",".299890",".300185",".170000",".450925"))
H=[F(".3630"),F(".0650")]
raw=max(D-(1+n)*S0-H[n] for n in range(2))
assert raw==F("-.372840")
assert F(".365200")+D+Fmax-3*S0==F("-.074420")
assert F(".365200")+D-F(".001090")-2*S0==F(".054380")
assert F(".365200")+D+Fmax-Xmin==F(".374325")
assert D-2*S0-F(".075155")==F("-.384885")
assert D-S0+F("-.759070")==F("-.768910")
assert F("-.759070")+2*S1==F("-.158700")
final=(F(".0085")-F(".1340"))/2+F(".1500925")+raw/4
assert final==F("-.0058675")<F("-.0054")
print(dict(transforms=transforms,steps=steps,witnesses=witnesses,
           translated_a_classes=output,coset_phases=cosets,duplicate_copies=dups,
           p_mask_progressions=ap,largest_raw=str(raw),linear=str(final)))
