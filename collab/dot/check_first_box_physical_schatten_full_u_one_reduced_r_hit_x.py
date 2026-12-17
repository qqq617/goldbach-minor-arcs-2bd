from fractions import Fraction as F
from itertools import product

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max((z+s+q-1-z)/2 for z,s,q in C)==F('-.0686575')
# Fixed-scale model: q>=S, R<=4S, other prime labels >=S and u>4.
# Divisibility by q excludes the different omitted slot in every layout.
def prime(n):
    return n>1 and all(n%d for d in range(2,int(n**.5)+1))

count=0
for S in (19,37,53,75):
    for q,R,l,u in product(filter(prime,range(S,2*S)),range(S,4*S+1),filter(prime,range(S,2*S)),(5,7,11)):
        if R%q or l==q:
            continue
        assert R%l and R%u
        count+=1
print(f'{count} returned single-factor support checks and exact one-reduced R-hit corner')
