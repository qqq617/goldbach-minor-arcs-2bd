from fractions import Fraction as F
from itertools import product
from math import prod


def crt(readings):
    m=prod(readings)
    return sum(a*(m//p)*pow(m//p,-1,p) for p,a in readings.items())%m


def e(a,q):
    return F(a%q,q)


u,p1,q1,p2,q2,p3,q3,p4,q4=5,7,11,13,17,19,23,29,31
D1,D2,D3,D4=p1*q1,p2*q2,p3*q3,p4*q4
P0=q1*p2
m=u*p1*q2
cnt=0
for R,t,h,d,w,a in product((1,u,p2,p2*P0,q2),(0,1,2),(-2,-1,0,1,2),(-2,1,2),(-2,0,2),range(-5,6)):
    H=u*h-t
    Z=crt({u:H,p1:H,q2:u*d})
    v0=-w*D1*D2*pow(D3*D4,-1,u)
    v=v0%u
    old=e(t*R*w*pow(D3*D4,-1,u),u)+e(R*v*H*pow(u*q1*D2,-1,p1),p1)+e(R*v*d*pow(p2*D1,-1,q2),q2)
    assert (old-e(R*v*Z*pow(P0,-1,m),m)).denominator==1
    n=p1*q2*a-R*Z*pow(P0,-1,m)
    A=P0*n+R*H
    B=P0*n+R*u*d
    assert A%p1==B%q2==0
    assert (e(a*v0,u)-e(-w*A*pow(D3*D4,-1,u),u)).denominator==1
    if A==B==0:
        assert H==u*d and t==0 and h==d and (R*d)%p2==0
    for eps in range(2):
        l=F(n,u*p1*q2)
        rho1=F(H,u*D1)+D2*l/R
        rho2=D1*l/R
        assert D2*rho2==F(P0*n,u*R)
        assert H-u*eps*d==u*(D1*rho1-D2*rho2-eps*d)
        assert n+F(eps*u*R*d,P0)==F(u*R,P0)*(D2*rho2+eps*d)
    cnt+=1

# Explicit both-zero example, not an accidentally empty finite check.
R=p2*q1
d=2
t=0
H=u*d
n=-R*u*d//P0
assert P0*n+R*H==P0*n+R*u*d==0
# The one saved h coordinate pays L_-/S before the extra prime S.
for Lm,L1,L2 in ((2,2,3),(2,3,2),(2,3,3),(3,3,3)):
    assert Lm<=L2
    assert F(L1,L2)*Lm<=max(L1,L2)
assert max(F('.00005')+2*(z+s+q-1)-z for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))==F('.01547')
print(f'{cnt} exact even-odd CRT and real-center checks, nonempty double zero, exponent pass')
