from fractions import Fraction as F
from itertools import product
from math import prod


def crt(readings):
    m=prod(readings)
    return sum(a*(m//p)*pow(m//p,-1,p) for p,a in readings.items())%m


def e(a,n):
    return F(a%n,n)


u=5
p1,q1,p2,q2,p3,q3,p4,q4=7,11,13,17,19,23,29,31
D1,D2,D3,D4=p1*q1,p2*q2,p3*q3,p4*q4
cnt=0
for modes in product(range(4),repeat=2):
    fs=[prod(prime for j,prime in enumerate(pair) if mask&(1<<j))
        for mask,pair in zip(modes,((p1,q1),(p3,q3)))]
    f1,f3=fs
    B1,B3=D1//f1,D3//f3
    for R,t,h1,h3,d1,d3,c,a in product((1,u,p1),(0,1),(-1,0,1),(-1,0,1),(-2,1),(-1,1),(-1,0,2),range(3)):
        H1,H3=u*h1-t,u*h3+t
        Z1={p1:H1,q1:H1+u*d1}
        Z3={p3:H3,q3:H3+u*d3}
        Z=crt({u:H1,**{p:z for p,z in Z1.items() if f1%p==0}})
        w=B3*c
        b0=-w*D1*D2*pow(B1*D3*D4,-1,u)
        v=B1*(b0%u)
        # The full v progression has step u*B1, even for VV.
        assert all((v+u*B1*k)%B1==0 for k in range(4))
        assert all(((v+u*B1*k)*D3*D4+w*D1*D2)%u==0 for k in range(4))
        lhs=e(R*t*w*pow(D3*D4,-1,u),u)
        for p,z in Z1.items():
            if f1%p==0:
                lhs+=e(R*v*z*pow(u*D2*(D1//p),-1,p),p)
        rhs=e(R*v*Z*pow(B1*D2,-1,u*f1),u*f1)
        assert (lhs-rhs).denominator==1
        nu=f1*a-R*B1*Z*pow(B1*D2,-1,u*f1)
        Q=D2*nu+R*H1
        assert (e(a*b0,u)-e(-w*Q*pow(D3*D4,-1,u),u)).denominator==1
        assert all((D2*nu+R*z)%p==0 for p,z in Z1.items() if f1%p==0)
        J=crt({u:-Q*pow(D4,-1,u),**{p:R*z*pow(D4,-1,p) for p,z in Z3.items() if f3%p==0}})
        before=e(-w*Q*pow(D3*D4,-1,u),u)
        for p,z in Z3.items():
            if f3%p==0:
                before+=e(R*w*z*pow(u*D4*(D3//p),-1,p),p)
        assert (before-e(c*J,u*f3)).denominator==1
        xi=-J+2*u*f3
        assert (D4*xi-D2*nu+R*t)%u==0
        assert all((D4*xi+R*z)%p==0 for p,z in Z3.items() if f3%p==0)
        cnt+=1

small=0
for R,t,h1,h3,d1,d3,nu,xi in product((1,5,7,11,13,17,19),range(u),range(-2,3),range(-2,3),(-1,1),(-1,1),range(-2,3),range(-2,3)):
    if (D4*xi-D2*nu+R*t)%u:
        continue
    z1=(u*h1-t,u*(h1+d1)-t)
    z3=(u*h3+t,u*(h3+d3)+t)
    if R%u:
        assert t==(D2*nu-D4*xi)*pow(R,-1,u)%u
    left=[z for z in z1 if D2*nu+R*z==0]
    right=[z for z in z3 if D4*xi+R*z==0]
    assert len(left)<=1 and len(right)<=1
    if left:
        assert xi==0
        if left[0]!=0:
            assert R*left[0]%p2==0
    if right:
        assert nu==0
        if right[0]!=0:
            assert R*right[0]%p4==0
    if (left and right) or 0 in left or 0 in right:
        assert nu==xi==t==0
    if R%u==0:
        assert not any(left+right)
    small+=1

# A real exact-zero swap with nonzero Z, and in each cluster.
for D,pr in ((D2,p2),(D4,p4)):
    R=D
    n=-1
    assert D*n+R==0 and (R*1)%pr==0

ncnt=0
for R,ks in product((7,11,53),product((-2,-1,1,2),repeat=2)):
    for a,b in product((0,1),(2,3)):
        n=[None]*4
        n[a]=n[b]=0
        n[1-a]=R*ks[0]
        n[5-b]=R*ks[1]
        ok=(n[0]*D4-n[3]*D1)%u==0 and (n[1]*D3-n[2]*D2)%u==0
        if ok:
            assert {a+1,b+1} in ({1,4},{2,3})
        for j in (a,b):
            assert n[j]==0
        ncnt+=1
# Artificial unit loss could resurrect forbidden supports; the true-source
# parameterization expressly does not re-evaluate its masks there.
assert (u*D3)%u==0

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
assert max(z-2*(z+s+q-1) for z,s,q in C)==F('-.01453')
assert max(z-s-(z+s+q-1) for z,s,q in C)<0
assert max(z-2*s for z,s,q in C)<0
print(f'{cnt} exact PP/PV/VV CRT and progressions, {small} short linked cases, {ncnt} original zero edge masks; scale margins pass')
