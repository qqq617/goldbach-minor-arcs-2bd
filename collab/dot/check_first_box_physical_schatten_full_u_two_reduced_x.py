from fractions import Fraction as F
from itertools import product
from math import prod


def e(a,q):
    return F(a%q,q)


u,p,q,p2,q2=5,7,11,13,17
D,E=p*q,p2*q2
cnt=0
for op,oq,ep in product((0,1),repeat=3):
    if not (op or oq):
        continue
    fo=prod(l for l,ispure in ((p,op),(q,oq)) if ispure)
    bo=D//fo
    be=1 if ep else q2
    Pe=E//be
    B=bo*be
    for R,b,h,U,d1,d2 in product((1,u,p,q,p2,q2,9),(-2,0,2),(-1,0,2),(0,1,4),(-2,1),(-3,1)):
        V=B*b
        H=u*h-U
        a=(R*b*pow(Pe,-1,fo))%fo
        ae=(Pe*a-R*b)//fo
        n,ne=bo*a,be*ae
        assert E*n-D*ne==R*V
        oldh=sum((e(R*V*h*pow(E*(D//l),-1,l),l) for l,ispure in ((p,op),(q,oq)) if ispure),F(0))
        assert (oldh-e(R*b*h*pow(Pe,-1,fo),fo)).denominator==1
        # Fixed U and odd exact d phase after h inversion.
        old=e(U*n,u*D)
        if op:
            old+=e(R*V*(-U)*pow(u*E*q,-1,p),p)
        if oq:
            old+=e(R*V*(-U+u*d1)*pow(u*E*p,-1,q),q)
        want=e(U*a*pow(fo,-1,u),u)+e(n*d1*pow(p,-1,q),q)
        assert (old-want).denominator==1
        if ep:
            even=e(R*V*d2*pow(D*p2,-1,q2),q2)
            assert (even-e(-ne*d2*pow(p2,-1,q2),q2)).denominator==1
        for ell in (p,q,p2,q2):
            if R%ell==0:
                if fo%ell==0:
                    assert a%ell==0
                if Pe%ell==0:
                    assert ae%ell==0
        cnt+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
assert max(2*(z+s+q-1)-s for z,s,q in C)==F('.005285')
print(f'{cnt} exact mixed placement CRT/H-return, even-pure sign and R-hit checks; exponent .01542')
