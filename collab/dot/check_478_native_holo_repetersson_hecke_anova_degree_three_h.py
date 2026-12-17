"""Independent exponent and exact projective overlap checks for degree-three h packets."""
from itertools import combinations, product
from fractions import Fraction

centers=(146161,147033,147325,499179,60769,147650)
bounds=[]
for ds in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(centers,ds)]
    nu=a+b+c
    q=p+e
    h=nu+q+s-1_000_000
    r0=2*s-h
    bounds.append(-64_000_000+14_000_000+384*s+819_200-64*r0)
assert max(bounds)==-1899712

# Finite synthetic analog of |h1-h2|<all right primes and |c|<any product.
primes=(17,19,23,29)
checks=0
for inds in combinations(range(4),3):
    for h1,h2 in product(range(-7,8),repeat=2):
        if not h1 or not h2: continue
        for c in range(-67,68):
            if all((c-(h2-h1 if i in (0,2) else 0))%primes[i]==0 for i in inds):
                assert c==0 and h1==h2
                checks+=1
assert checks==4*14
print(max(bounds), Fraction(max(bounds),128_000_000),checks)
