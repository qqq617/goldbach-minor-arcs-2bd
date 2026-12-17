from fractions import Fraction as F
from itertools import product
from math import gcd


def e(a,q):
    return F(a%q,q)


u=7
cnt=0
for p1,p2,p3,p4 in ((11,13,17,19),(13,17,19,23)):
    for R,b,c,U,t,j2 in product((1,u,p1,p2,p3,p4,2*u),(-2,0,2),(-3,0,3),(0,1,4),(0,2),(0,3)):
        j1=U-t-j2
        T=t+j2
        a1=R*b*pow(p2,-1,p1)%p1
        a2=(p2*a1-R*b)//p1
        a3=R*c*pow(p4,-1,p3)%p3
        a4=(p4*a3-R*c)//p3
        assert (e(U*a1,u*p1)-e(U*a1*pow(u,-1,p1),p1)-e(U*a1*pow(p1,-1,u),u)).denominator==1
        assert (e(-t*a3,u*p3)+e(t*a3*pow(u,-1,p3),p3)+e(t*a3*pow(p3,-1,u),u)).denominator==1
        Ak=(b*pow(p1*p2,-1,u)+c*pow(p3*p4,-1,u))%u
        lh=(a1*pow(p1,-1,u),a2*pow(p2,-1,u),a3*pow(p3,-1,u),a4*pow(p4,-1,u))
        assert (lh[0]-lh[1]+lh[2]-lh[3]-R*Ak)%u==0
        left=(U*lh[0]-t*lh[2]+R*T*c*pow(p3*p4,-1,u))%u
        right=(t*(lh[0]-lh[3])+j1*lh[0]+j2*lh[1]+j2*R*Ak)%u
        assert left==right
        for p,a in zip((p1,p2,p3,p4),(a1,a2,a3,a4)):
            if R%p==0:
                assert a%p==0
                if abs(a)<p:
                    assert a==0
        cnt+=1

nb=0
for R in range(40,82):
    for H in (2,3,5,8):
        buckets={}
        for p,a in product(range(R//2,2*R),range(-H,H+1)):
            if not a or gcd(p,R)>1:
                continue
            lam=a*pow(p,-1,R)%R
            buckets[lam]=buckets.get(lam,0)+1
        for lam,count in buckets.items():
            g=gcd(lam,R)
            assert 0<g<=H
            assert count<=2*(H//g)*(1+2*g)
            nb+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(3*z+2*q-2 for z,s,q in C)==F('-.00485')
assert max(4*(z+s+q-1)-2*s for z,s,q in C)==F('.01057')
print(f'{cnt} physical returns/CRT and nonunit divisibilities, {nb} actual R residue bucket checks, corners pass')
