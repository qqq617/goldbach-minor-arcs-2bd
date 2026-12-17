from fractions import Fraction as F
from itertools import product
from math import gcd


def e(a,q):
    return F(a%q,q)


u,p,q,pe,qe=5,7,11,13,17
De=pe*qe
cnt=0
hits=set()
for R,b,g,U,d,de in product((1,5,7,11,13,17,22,26,34,37),range(-3,4),range(-5,6),(0,1,4),(-1,1),(-2,1)):
    a=R*b*pow(De,-1,p)%p
    m=(De*a-R*b)//p
    n=q*a+p*g
    ne=m+F(De*g,q)
    assert De*n-p*q*ne==R*q*b
    left=e(U*n,u*p*q)-e(R*b*U*pow(u*De,-1,p),p)+e(g*(d-U*pow(u,-1,q)),q)
    right=e(U*n*pow(p*q,-1,u),u)+e(n*d*pow(p,-1,q),q)
    assert (left-right).denominator==1
    even=e(R*b*de*pow(p*pe,-1,qe),qe)
    assert (even-e(-m*de*pow(pe,-1,qe),qe)).denominator==1
    assert F(n,p*q)-F(ne,De)==F(a,p)-F(m,De)
    if R%q==0 and gcd(p*De,R)==1:
        assert (a*pow(p,-1,R)-m*pow(De,-1,R))%R==0
        hits.add('q')
    if R%p==0 and abs(a)<p:
        assert a==0 and m%(R//p)==0
        if m:
            hits.add('odd')
    for ell in (pe,qe):
        if R%ell==0:
            assert m%ell==0
            assert ((De//ell)*a-p*(m//ell))%(R//ell)==0
            hits.add('even')
    cnt+=1
assert hits=={'q','odd','even'}

# Physical d partition and the real shift preserve the actual zero class.
pcnt=0
for c,P,Q,g,h1,h2 in product((35,55,77),(2,3),(13,17),(-2,0,2),range(-12,13),range(-5,6)):
    if gcd(P*Q,c)!=1 or (P*h1-Q*h2)%c:
        continue
    X=P*h1%c
    d=(P*h1-Q*h2)//c
    alpha=F(h1,c*Q)
    theta=F(g,19)
    assert P*Q*theta*alpha==F(P*h1,c)*theta
    if X==0 and abs(h1)<c and abs(h2)<c:
        assert h1==h2==d==0
    pcnt+=1

corners=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(2*(z+s+q-1)-s for z,s,q in corners)==F('.005285')
assert max(3*(z+s+q-1)-z-s for z,s,q in corners)<0
assert max(F(1,2)*((z+s+q-1)-z) for z,s,q in corners)<0
print(f'{cnt} exact shifted even phases and R-hit cases, {pcnt} physical representatives including X=0; exponent corners pass')
