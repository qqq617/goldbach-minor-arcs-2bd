from fractions import Fraction as F
from itertools import product
from math import prod

u,p1,q1,p2,q2,p3,q3,p4,q4=5,7,11,13,17,19,23,29,31
D1,D2,D3,D4=p1*q1,p2*q2,p3*q3,p4*q4


def crt(a,m,b,n):
    return (a*n*pow(n,-1,m)+b*m*pow(m,-1,n))%(m*n)


def phase(a,q):
    return F(a%q,q)


cnt=0
for p,q in ((p1,q1),(q1,p1),(p3,q3),(q3,p3)):
    D=p*q
    for n,d,t,h,z in product(range(-5,6),(-2,-1,1,2),range(u),(-1,0,1),(-3,0,4)):
        assert (phase(n*d*pow(p,-1,q),q)-phase(-n*d*pow(q,-1,p),p)-phase(n*d,D)).denominator==1
        H=u*h+t
        Hp=H+u*d
        dnew=-d
        assert (Hp,Hp+u*dnew)==(H+u*d,H)
        assert (phase(z*d,D)-phase(Hp*z,u*D)+phase(H*z,u*D)).denominator==1
        P=p2*p4
        Q=u*D1*D3*q2*q4
        prims=set((u,p1,q1,p2,q2,p3,q3,p4,q4))
        for omit in ({l} for l in prims-{p,q,p3,q3}):
            assert P*Q//prod(prims-omit)==prod(omit)
        cnt+=1

loops=0
for R,t,h1,h3,a,c in product((1,u,p1,p3,q1*q3),range(u),(-1,0,1),(-1,0,1),range(p1),range(-4,5)):
    H1,H3=u*h1-t,u*h3+t
    w=q3*c
    b0=-w*D1*D2*pow(q1*D3*D4,-1,u)
    # First combined phase modulo u*p1 has Z=H1 in both components.
    nu=p1*a-R*q1*H1*pow(q1*D2,-1,u*p1)
    Q0=D2*nu+R*H1
    assert Q0%p1==0
    left=phase(a*b0,u)+phase(w*R*H3*pow(u*q3*D4,-1,p3),p3)
    J=crt(-Q0*pow(D4,-1,u),u,R*H3*pow(D4,-1,p3),p3)
    assert (left-phase(c*J,u*p3)).denominator==1
    for k in (-3,0,2):
        xi=u*p3*k-J
        assert (D4*xi-Q0)%u==0
        assert (D4*xi+R*H3)%p3==0
    loops+=1

corners=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(3*z+2*q-2+F('.00010') for z,s,q in corners)==F('-.00475')
assert max(F('.00010')+4*(z+s+q-1)-2*s for z,s,q in corners)==F('.01067')
assert min(s-z-F('.00275') for z,s,_ in corners)==F('.00709')
print(f'{cnt} exact orientation cases, {loops} linked frequency cases, exponents pass')
