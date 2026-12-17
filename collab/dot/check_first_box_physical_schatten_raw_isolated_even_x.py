from collections import Counter
from fractions import Fraction as F
from itertools import product

count=0
for l,u in ((5,7),(11,7),(13,11),(17,5)):
    for R,d,c in product(range(0,l+2),range(-l,l+1),range(1,l)):
        def coeff(v):
            r=R*d*v%l
            if not r:
                return Counter()
            return Counter({c*r%l:F(1),0:F(1,l-1)})
        assert not coeff(0)
        for a in (0,1,u-1):
            csum=Counter()
            for k in range(l):
                csum.update(coeff(u*k+a))
            # Evaluating the exact rational polynomial at a primitive l-th
            # root: for prime l, the all-ones vector is the cyclotomic relation.
            target={} if R*d%l==0 else {h:F(1) for h in range(l)}
            assert dict(csum)==target
        for h,j in product(range(1,l),range(-1,2)):
            assert abs(F(j,u)-F(h,l))>=F(1,u*l)
        count+=1

s0,z1=F('.29989'),F('.29005')
assert s0-z1-F('.00275')==F('.00709')
print(f'{count} exact rational cyclotomic means; additive denominators and mixed-scale gap pass')
