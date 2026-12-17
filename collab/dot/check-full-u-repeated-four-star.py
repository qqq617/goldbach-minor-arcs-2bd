from fractions import Fraction as F
from itertools import product
from math import gcd

cnt=0
for u,R,p,q,m in product((5,7),(11,17,25,27),(13,19,23),(29,31),range(-6,7)):
    c=u*R
    if gcd(u,R)>1 or gcd(p*q,c)>1:
        continue
    X=(p*q*m)%c
    k=(p*q*m-X)//c
    assert (X+c*k)%p==0
    assert (X*pow(p,-1,c)-q*m)%c==0
    if X:
        assert X+c*k!=0
        # Physical phase transfer is the actual p-grid, not a literal real inverse.
        x=X*pow(R,-1,u)%u
        y=X*pow(u,-1,R)%R
        th=F(x*pow(p,-1,u)%u,u)+F(y*pow(p,-1,R)%R,R)
        assert (th-F(q*m,c)).denominator==1
    elif abs(m)<c:
        assert m==0
    cnt+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1) for z,s,q in C)==F('-.01453')
assert max(z-s for z,s,q in C)==F('-.00984')
for z,s,q in C:
    h=z+s+q-1
    max_role=max((g-F(3,4)*r)*s+F(1,2)*r*h for g,r in ((0,0),(1,2),(1,3),(1,4),(2,4)))
    assert max_role==2*h-s
print(f'{cnt} actual p-band/divisor and composite CRT checks; all other-role patterns and exponents pass')
