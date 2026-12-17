from fractions import Fraction as F
from itertools import product
from collections import Counter


def e(a,q):
    return F(a%q,q)


u=7
ps=(11,13,17,19)
qs=(23,29,31,37)
digits=(-3,-2,-1,1,2,3)
support=Counter()
checks=0
for p,q,a,b in product(ps,qs,digits,digits):
    n=q*a+p*b
    assert n!=0
    for R in range(12,82):
        if n%R or R%p==0 or R%q==0:
            continue
        k=n//R
        assert k!=0
        if abs(k)>=min(p,q):
            continue  # finite model restricts to the actual short primitive support
        D=p*q
        support[(R,D,k)]+=1
        for x,s in product(range(u),repeat=2):
            # Additive row diagonal and genuine common shift use
            # exactly x*R+s paired with k/D modulo u.
            # In the ambient common shift the argument is k/D, because
            # (a/p+b/q)/R = k/D exactly. Distinguish the x and s phases:
            lhs=e(x*(a*pow(p,-1,u)+b*pow(q,-1,u)),u)+e(s*k*pow(D,-1,u),u)
            rhs=e((x*R+s)*k*pow(D,-1,u),u)
            assert (lhs-rhs).denominator==1
            if R%u==0:
                assert (lhs-e(s*k*pow(D,-1,u),u)).denominator==1
            checks+=1
assert max(support.values())==1
# Model the physical coset average after taking the square:
# u diagonal copies cancel the external 1/u, so the s moment remains.
sample=[(1,2),(2,3),(-1,1),(1,-1),(0,0),(0,2),(3,0)]
assert F(sum(a*a+b*b for a,b in sample for _ in range(u)),u)==sum(a*a+b*b for a,b in sample)

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(s+(z+s+q-1)-2*z for z,s,q in C)==F('-.12708')
assert max(2*(z+s+q-1)-z for z,s,q in C)==F('.01542')
print(f'{checks} exact diagonal/signed-coset phase checks, {len(support)} unique nonzero sparse R labels and exponent corners')
