"""Exact cross-g lower-unipotent overlap and four-active deficit."""
from itertools import product,combinations

centers=(146161,147033,147325,499179,60769,147650)
pms=[]
for ds in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(centers,ds)]
    nu=a+b+c
    h=nu+p+e+s-1_000_000
    pms.append(h+2*s-nu)
assert max(pms)==2923
assert 128*max(pms)+14_000_000+128*6400==15_193_344

# Local overlap after arch triangular reduction, also for every size-3 choice.
primes=(17,19,23,29)
checks=0
for j in (3,4):
    for inds in combinations(range(4),j):
        for D in (1,2,3,5):
            for e,g1,g2,c in product((-1,1),range(2,12),range(2,12),range(-13,14)):
                if all((D*c-e*(g2-g1) if i in (0,1) else c)%primes[i]==0 for i in inds):
                    assert c==0 and g1==g2
                    checks+=1
assert checks==5*4*2*10
print(max(pms),15_193_344,checks)
