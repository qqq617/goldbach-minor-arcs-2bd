from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def divs(n):
    return [k for k in range(1,n+1) if n%k==0]
def crt(a,b,m,p):
    return a if p==1 else (a+m*((b-a)*pow(m,-1,p)%p))%(m*p)
def nearest(u,m,center):
    r=(center-u)/m
    n=r.numerator//r.denominator
    return min((u+m*n,u+m*(n+1)),key=lambda a: abs(a-center))

steps=affine=hhom=second=wits=content=nontriv=0
for p,U,V in ((1,35,143),(5,21,143),(7,55,221)):
    s=int(p>1)
    P=U*V
    N=p*P
    Q=p*U
    d=4
    for kU,kV in product(divs(U)[:-1],divs(V)[:-1]):
        k=kU*kV
        for G,R,X,z,zp in product((1,2,4),(-3,-1,1,3),(1,2,4),(0,1),(2,3)):
            if gcd(k*X,d)!=G or gcd(R,X)!=1 or gcd(X,P)!=1 or (z-zp)%p==0 and p>1:
                continue
            Z=(-R*pow(X,-1,P))%P
            if k>1:
                Z=(Z+(P//k)*pow(P//k,-1,k))%P
                assert (k*(R+Z*X))%P==0
                assert gcd(R+Z*X,k)==1
                content+=1
            la=0 if p==1 else (-(R+zp*X)*pow(z-zp,-1,p))%p
            for gU,gV,gp in product(divs(U//kU),divs(V//kV),(1,) if p==1 else (1,p)):
                g=gU*gV*gp
                U1,V1=U//(kU*gU),V//(kV*gV)
                Qe=Q//(kU*gU*gp)
                if Qe==1: continue
                theta=F(k*g*X*pow(N,-1,d),d)%1
                if theta: nontriv+=1
                yan=-theta*Qe
                def actual(l,v):
                    S=crt((X*l+R*v)%U,la*(l-z*v)%p,U,p)
                    r=(S*pow(V1,-1,Qe))%Qe
                    assert F(k*g*S*pow(V,-1,Q),Q)%1==F(r,Qe)%1
                    y=nearest(r,Qe,yan)
                    assert (X*l+R*v-V1*y)%U1==0
                    assert abs(y-yan)<=F(Qe,2)
                    return y
                rows=[(l,v,actual(l,v)) for l,v in product(range(-3,4),repeat=2)]
                steps+=len(rows)
                for l,v,y in rows:
                    affine+=1
                    # Homogeneous h line at this v from two real affine addresses.
                    l0=l-1
                    y0=y-actual(1,v)
                    assert (l0*X-V1*y0)%U1==0
                    k0=(l0*X-V1*y0)//U1
                    hhom+=1
                    def pair(r,t,yq): return (t,l0*yq-y0*r)
                    vv,zz=pair(l,v,y)
                    assert (l0*R*vv-V1*zz)%U1==0
                    vv2,zz2=pair(2,1,actual(2,1))
                    vd,zd=vv-vv2,zz-zz2
                    assert (l0*R*vd-V1*zd)%U1==0
                    w=(l0*R*vd-V1*zd)//U1
                    assert (zd+Z*y0*vd)%U1==0
                    assert (w+Z*k0*vd)%V1==0
                    second+=1
                    wits+=2

D,S0,S1,Fmax,Xmin=map(F,(".290050",".299890",".300185",".170000",".450925"))
threshold=[F(".6630"),F(".3630"),F(".0650")]
raw=max(D-t*S0-threshold[t] for t in range(3))
assert raw==F("-.372840")
assert 2*S1-F(".001090")+D/2==F(".744305")
assert F(".744305")<3*S0 and F(".744305")-S0<2*S0
assert F(".665400")+D+Fmax-4*S0==F("-.074110")
assert F(".365200")+D+Fmax-3*S0==F("-.074420")
assert F(".665400")+D-F(".001090")-2*S0==F(".354580")
assert F(".665400")+D+Fmax-Xmin==F(".674525")
assert F(".365200")+D-F(".001090")-2*S0==F(".054380")
assert F(".365200")+D+Fmax-Xmin==F(".374325")
assert D-2*S0-F(".075155")==F("-.384885")
assert (F(".0085")-F(".1340"))/2+F(".1500925")+raw/4==F("-.0058675")
print(dict(steps=steps,affine=affine,homogeneous_differences=hhom,second_affine=second,
           witnesses=wits,nontrivial_left_phase=nontriv,content_labels=content,
           largest_raw=str(raw),linear="-.0058675"))
