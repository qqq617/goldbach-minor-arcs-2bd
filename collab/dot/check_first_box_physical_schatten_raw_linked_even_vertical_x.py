from fractions import Fraction as F
from itertools import product


def e(a,q):
    return F(a%q,q)


u,p1,q1,p2,q2,p3,q3,p4,q4=5,7,11,13,17,19,23,29,31
D1,D2,D3,D4=p1*q1,p2*q2,p3*q3,p4*q4
B,K,P0=q1,p1*q1*p2,p1*p2
count=0
for R,t,h,d1,d2,w,a in product((1,u,p2,q2),(0,1,2),(-1,0,1),(-1,0,1),(-2,1,2),(-2,0,2),range(-2,3)):
    H1=u*h-t
    mod=u*q2
    Z=(H1*q2*pow(q2,-1,u)+u*d2*u*pow(u,-1,q2))%mod
    assert Z%u==H1%u and Z%q2==u*d2%q2
    b0=-w*D1*D2*pow(B*D3*D4,-1,u)
    v=B*(b0%u)
    lhs=e(t*R*w*pow(D3*D4,-1,u),u)+e(R*v*d2*pow(p2*D1,-1,q2),q2)
    rhs=e(R*v*Z*pow(K,-1,mod),mod)
    assert (lhs-rhs).denominator==1
    nu=q2*a-R*B*Z*pow(K,-1,mod)
    Q0=P0*nu+R*H1
    assert (P0*nu+R*u*d2)%q2==0
    assert (e(a*b0,u)-e(-w*Q0*pow(D3*D4,-1,u),u)).denominator==1
    if P0*nu+R*u*d2==0:
        assert (R*d2)%p2==0
    lam=F(nu,u*B*q2)
    rho1=F(H1,u*D1)+D2*lam/R
    rho2=D1*lam/R
    assert D1*rho1==F(H1,u)+F(P0*nu,u*R)
    assert D2*rho2==F(P0*nu,u*R)
    for eps1,eps2 in product(range(2),repeat=2):
        delta1=D1*rho1+eps1*d1
        delta2=D2*rho2+eps2*d2
        assert H1-u*(eps2*d2-eps1*d1)==u*(delta1-delta2)
        assert nu+F(eps2*u*R*d2,P0)==F(u*R,P0)*delta2
    count+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(F('.00005')+2*(z+s+q-1)-z for z,s,q in C)==F('.01547')
assert min(s-z-F('.00275') for z,s,q in C)==F('.00709')
assert F('.00005')+F('.0027')==F('.00275')
assert max(z-s+F('.00005') for z,s,q in C)==F('-.00979')
assert max(z-s+F('.00010') for z,s,q in C)==F('-.00974')
print(f'{count} exact linked-even CRT/real recentering tests; mixed budgets pass')
