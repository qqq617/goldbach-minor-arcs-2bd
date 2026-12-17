from fractions import Fraction as F
from itertools import product
from math import prod


def crt(read):
    m=prod(read)
    return sum(v*(m//p)*pow(m//p,-1,p) for p,v in read.items())%m


def e(a,q):
    return F(a%q,q)


u=5
D1,D2,D3,D4=7*11,13*17,19*23,29*31
L1,L3=D1*D2,D3*D4
cnt=0
for mode in product(range(3),repeat=4):
    (s1,s2,s3,s4)=mode
    B1=prod(l for l,s in zip((7,17),(s1,s2)) if s==2)
    B3=prod(l for l,s in zip((19,31),(s3,s4)) if s==2)
    f1=prod(l for l,s in zip((7,17),(s1,s2)) if s==1)
    f3=prod(l for l,s in zip((19,31),(s3,s4)) if s==1)
    P1=L1//(B1*f1)
    P3=L3//(B3*f3)
    if B1*f1==7*17:
        assert P1==11*13
    if B3*f3==19*31:
        assert P3==23*29
    for R,t,h1,h3,d2,d4,c,a in product((1,u,7),(0,1),(-1,0,1),(-1,0,1),(-2,1),(-1,2),(-2,0,1),range(-1,2)):
        H1,H3=u*h1-t,u*h3+t
        zr1={7:H1,17:u*d2}
        zr3={19:H3,31:u*d4}
        Z=crt({u:H1,**{l:z for l,z in zr1.items() if f1%l==0}})
        w=B3*c
        b0=-w*L1*pow(B1*L3,-1,u)
        v=B1*(b0%u)
        assert (v*L3+w*L1)%u==0
        lhs=e(R*t*w*pow(L3,-1,u),u)
        for l,z in zr1.items():
            if f1%l==0:
                lhs+=e(R*v*z*pow(u*(L1//l),-1,l),l)
        rhs=e(R*v*Z*pow(B1*P1,-1,u*f1),u*f1)
        assert (lhs-rhs).denominator==1
        nu=f1*a-R*B1*Z*pow(B1*P1,-1,u*f1)
        Q=P1*nu+R*H1
        assert (e(a*b0,u)-e(-w*Q*pow(L3,-1,u),u)).denominator==1
        assert all((P1*nu+R*z)%l==0 for l,z in zr1.items() if f1%l==0)
        J=crt({u:-Q*pow(P3,-1,u),**{l:R*z*pow(P3,-1,l) for l,z in zr3.items() if f3%l==0}})
        raw=e(-w*Q*pow(L3,-1,u),u)
        for l,z in zr3.items():
            if f3%l==0:
                raw+=e(R*w*z*pow(u*(L3//l),-1,l),l)
        assert (raw-e(c*J,u*f3)).denominator==1
        xi=2*u*f3-J
        assert (P3*xi-P1*nu+R*t)%u==0
        assert all((P3*xi+R*z)%l==0 for l,z in zr3.items() if f3%l==0)
        l=F(nu,u*B1*f1)
        ro=F(H1,u*D1)+D2*l/R
        re=D1*l/R
        assert D2*re==F(P1*nu,u*R) and D1*ro==F(H1,u)+D2*re
        for ep,eq in product(range(2),repeat=2):
            dold=3
            odd_cap=D1*ro+ep*dold
            even_cap=D2*re+eq*d2
            assert H1-u*(eq*d2-ep*dold)==u*(odd_cap-even_cap)
            assert nu+F(eq*u*R*d2,P1)==F(u*R,P1)*even_cap
        cnt+=1

pins=0
for R,t,h,k,nu,xi,d,e0 in product((1,u,7,11,13,143,667),range(u),range(-2,3),range(-2,3),range(-2,3),range(-2,3),(-2,1),(-1,2)):
    P1,P3=11*13,23*29
    if (P3*xi-P1*nu+R*t)%u:
        continue
    H1,H3=u*h-t,u*k+t
    if R%u:
        assert t==(P1*nu-P3*xi)*pow(R,-1,u)%u
    assert P1*nu+R*u*d!=0 and P3*xi+R*u*e0!=0
    if P1*nu+R*H1==0:
        assert xi==0
    if P3*xi+R*H3==0:
        assert nu==0
    if P1*nu+R*H1==P3*xi+R*H3==0:
        assert t==nu==xi==H1==H3==0
    pins+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1)+F('.0054') for z,s,q in C)==F('-.00913')
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
assert max(z-s-(z+s+q-1)+F('.0027') for z,s,q in C)<0
assert max(z-2*s for z,s,q in C)<0
print(f'{cnt} exact generalized CRT/real-centre checks, {pins} short linked and even-zero checks; scale corners pass')
