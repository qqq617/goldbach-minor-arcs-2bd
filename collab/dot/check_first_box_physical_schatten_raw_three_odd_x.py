from fractions import Fraction as F
from itertools import product
from math import prod


def crt(readings):
    m = prod(readings)
    return sum(a*(m//p)*pow(m//p,-1,p) for p,a in readings.items())%m


def earg(a,q):
    return F(a%q,q)


u,p1,q1,p2,q2,p3,q3,p4,q4 = 5,7,11,13,17,19,23,29,31
D1,D2,D3,D4=p1*q1,p2*q2,p3*q3,p4*q4
cnt=0
for s1,s2,s3,l3 in product(range(3),range(3),range(3),(p3,q3)):
    B=prod(l for l,s in zip((p1,q1),(s1,s2)) if s==2)
    f=prod(l for l,s in zip((p1,q1),(s1,s2)) if s==1)
    if B==D1:
        continue
    K=D1//f
    B3,f3=(l3 if s3==2 else 1),(l3 if s3==1 else 1)
    for R,t,h1,h3,d1,d3,w0,a in product((1,u,p1,l3),(0,1),(0,1),(0,-1),(1,2),(1,),(-1,0,1),(0,1,2)):
        H1,H3=u*h1-t,u*h3+t
        Zl={p1:H1,q1:H1+u*d1}
        Z=crt({u:H1,**{l:z for l,z in Zl.items() if f%l==0}})
        w=B3*w0
        b0=-w*D1*D2*pow(B*D3*D4,-1,u)
        v=B*(b0%u)
        assert (v*D3*D4+w*D1*D2)%u==0
        rhs=earg(R*v*Z*pow(K*D2,-1,u*f),u*f)
        lhs=earg(t*R*w*pow(D3*D4,-1,u),u)
        for l,z in Zl.items():
            if f%l==0:
                lhs+=earg(R*v*z*pow(u*(D1//l)*D2,-1,l),l)
        assert (lhs-rhs).denominator==1
        nu=f*a-R*B*Z*pow(K*D2,-1,u*f)
        Q=(K//B)*D2*nu+R*H1
        assert (earg(a*b0,u)-earg(-w*Q*pow(D3*D4,-1,u),u)).denominator==1
        assert all((K*D2*nu+R*B*z)%l==0 for l,z in Zl.items() if f%l==0)
        Z3=H3+(u*d3 if l3==q3 else 0)
        slope3=R*Z3*pow(u*(D3//l3)*D4,-1,l3) if f3>1 else 0
        den=u*f3
        zeros=sum(((-B3*c*Q*pow(D3*D4,-1,u))*f3+B3*c*slope3*u)%den==0 for c in range(den))
        expected=(u if Q%u==0 else 1)*(f3 if R*Z3%f3==0 else 1)
        assert zeros==expected
        cnt+=1

for l in (7,11,19):
    for a,b,c in product(range(2),repeat=3):
        heavy=sum((-1)**(sum(bits)+1) for bits in product(range(2),repeat=3)
                  if any(bits) and all(not x or y for x,y in zip(bits,(a,b,c))))
        assert heavy==(a or b or c)
        assert F(1,l-1)-F(l,l-1)*heavy==(-1 if heavy else F(1,l-1))

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(F('.00005')+2*(z+s+q-1)-z for z,s,q in C)==F('.01547')
assert min(s-z-F('.00275') for z,s,_ in C)==F('.00709')
assert max(F('.0001')+z-s for z,s,_ in C)==F('-.00974')
print(f'{cnt} exact CRT/progression identities; heavy union and scale corners pass')
