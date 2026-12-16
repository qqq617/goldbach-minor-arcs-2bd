from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from cmath import exp, pi
def e(z): return exp(2j*pi*float(z%1))
def inv(x,m): return pow(x,-1,m) if m>1 else 0
u,A=17,19
for r,L,h in product((7,13,17,21,34),range(1,6),range(-50,51)):
    x0=-A*inv(L,u)%u
    direct=sum(e(F(h*(x0+u*j),u*r)) for j in range(r))
    got=r*e(F((h//r)*x0,u)) if h%r==0 else 0
    assert abs(direct-got)<1e-8
P=(5,7,11,13); M=prod(P[:3]); Q=M*P[3]; pp=P[3]
sub=[prod(p for p,b in zip(P,bits) if b) for bits in product((0,1),repeat=4)]
for eps,t,L,k in product(sub,sub,(1,3,8),range(-2,3)):
    g=gcd(eps*t,M); m=M//g
    z0=g*(-A*t*inv(L*pp*g,u)%u)
    got=e(F(-k*(z0//g)*inv(u,m),m)+F(k*z0,u*M))
    want=e(F(-A*(t*k)*inv(L*Q,u),u))
    assert abs(got-want)<1e-8
pairs=[(p,q,a,b) for p,q in product((7,11,13,17,19,23),repeat=2) if p!=q
       for a,b in product((-2,-1,1,2),repeat=2)]
for p,q,pp,qq in ((7,11,13,17),(19,23,7,11)):
    D=p*q; DD=pp*qq
    for a,b,aa,bb in product((-2,-1,1,2),repeat=4):
        n=a*q-b*p; nn=aa*qq-bb*pp; B=n*DD-nn*D
        assert gcd(B,D*DD)==1 and B*inv(n,D)%D==DD%D
        assert (n*DD-B)//D==nn
        assert ((n*inv(q,p)-a)%p==0) and ((nn*inv(qq,pp)-aa)%pp==0)
rows=[]
for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+q-1; f=z+s-q
    rows.append((2*h-s-f/2,2*h-s-f/2+(s-z)/2,2*h-s-f,h-s))
result=tuple(map(max,zip(*rows)))
assert result==tuple(map(F,("-.0085825","-.003515","-.02245","-.14745"))),result
print("inverse rows (incl u|r), translated dual phases, primitive numerators and corners:",*[float(x) for x in result])
