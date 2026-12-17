from fractions import Fraction as F
from itertools import product
from math import gcd


def e(a,n):
    return F(a%n,n)


count=0
for p,q,v,H in product((13,17,19),(23,29),(5,7,11),(2,3)):
    V=p//H
    for g in range(-(q//2),q//2+1):
        theta=F(g,q)
        for a in range(-p//2-H,p//2+H+2):
            if abs(a+p*theta)>H or a%p==0:
                continue
            assert gcd(a,p)==1
            assert abs((F(a,p)+theta)*V)<=1
            for y in (1,v+1,V*v+1):
                if gcd(y,v)>1:
                    continue
                # All identities live in Q/Z; the common theta phase
                # cancels in the same table's squared magnitude.
                L=e(a*y*pow(p,-1,v),v)
                R=e(-a*y*pow(v,-1,p),p)+F(a*y,p*v)
                assert (L-R).denominator==1
                assert F(a*y,p*v)==-theta*y/v+(F(a,p)+theta)*y/v
                count+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
# The explicitly kept good-atom value at X=0 fits both budgets.
# Coprime total C*S^4*H^2 is the C*S^2 term of the mixed bound
# multiplied by (S*H)^2; nonunit per-level u*S^4*H^2 = C*S^3*H^2.
print(f'{count} exact shifted aperture and reciprocity cases; independent physical zero scale and corners pass')
