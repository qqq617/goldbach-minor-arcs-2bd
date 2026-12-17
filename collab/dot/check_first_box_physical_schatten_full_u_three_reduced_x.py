from fractions import Fraction as F
from itertools import product
from math import gcd


def e(a,q):
    return F(a%q,q)


u,p1,q1,p2,q2,p3,p4=5,7,11,13,17,19,23
D1,D2=p1*q1,p2*q2
cnt=0
for R,b,c,U,t,j2,d1,shift in product((1,5,7,11,13,19,23,25,29),(-2,0,2),(-1,0,1),(-1,2),(0,1),(0,3),(-2,1),range(u)):
    j1=U-t-j2
    T=t+j2
    n1=R*b*pow(p2,-1,D1)%D1
    a2=(p2*n1-R*b)//D1
    a3=R*c*pow(p4,-1,p3)%p3
    a4=(p4*a3-R*c)//p3
    assert p2*n1-D1*a2==R*b
    assert p4*a3-p3*a4==R*c
    assert (e(R*b*d1*pow(p1*p2,-1,q1),q1)-e(n1*d1*pow(p1,-1,q1),q1)).denominator==1
    assert (e(U*n1,u*D1)-e(R*b*U*pow(u*p2,-1,D1),D1)-e(U*n1*pow(D1,-1,u),u)).denominator==1
    for pr in (p1,q1):
        if R%pr==0:
            assert n1%pr==0
    for pr,a in ((p2,a2),(p3,a3),(p4,a4)):
        if R%pr==0:
            assert a%pr==0
    C=u*R
    if gcd(D1*p2*p3*p4,C)>1:
        continue  # no inverse at a hit; it was tested by exact divisibility
    lam=(n1*pow(D1,-1,C),a2*pow(p2,-1,C),a3*pow(p3,-1,C),a4*pow(p4,-1,C))
    A=(b*pow(D1*p2,-1,u)+c*pow(p3*p4,-1,u))%u
    delta=lam[0]-lam[1]+lam[2]-lam[3]
    assert (e(shift*delta,C)-e(shift*A,u)).denominator==1
    E=(U*lam[0]-t*lam[2]+T*R*c*pow(p3*p4,-1,u))%u
    assert (E-t*(lam[0]-lam[3])-j1*lam[0]-j2*lam[1]-j2*R*A)%u==0
    if R%u==0:
        coset=[(R*x+u*y+shift)%C for x,y in product(range(u),range(R))]
        assert sorted(set(coset))==list(range(shift,C,u))
        assert all(coset.count(x)==u for x in set(coset))
    cnt+=1

CORNERS=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(2*(z+s+q-1)-s for z,s,q in CORNERS)==F('.005285')
assert max(3*(z+s+q-1)-F(3,4)*z-s for z,s,q in CORNERS)<0
assert max(3*z+2*q-2 for z,s,q in CORNERS)==F('-.00485')
print(f'{cnt} exact PPV phase stamps, signed common shifts and nonunit coset counts; corner budgets pass')
