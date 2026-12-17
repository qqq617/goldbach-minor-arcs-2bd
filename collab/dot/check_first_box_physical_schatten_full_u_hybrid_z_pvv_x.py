from fractions import Fraction as F
from itertools import product
from math import gcd


def e(a,q):
    return F(a%q,q)


u,p,q,pe,qe=5,7,11,13,17
cnt=0
hits=set()
for R,b,g,U,d in product((1,5,7,11,13,14,22,26,37),range(-3,4),range(-(q//2),q//2+1),(0,1,4),(-3,1,2)):
    a=R*b*pow(pe,-1,p)%p
    ae=(pe*a-R*b)//p
    n=q*a+p*g
    ne=F(qe,q)*(q*ae+pe*g)
    assert pe*a-p*ae==R*b
    assert pe*qe*n-p*q*ne==R*q*qe*b
    # The H gate in h is q|(uh-U+ud); the fixed phase from opening
    # it restores exactly the original d character on sampled z.
    left=e(U*n,u*p*q)-e(R*b*U*pow(u*pe,-1,p),p)+e(g*(d-U*pow(u,-1,q)),q)
    right=e(U*n*pow(p*q,-1,u),u)+e(g*d,q)
    assert (left-right).denominator==1
    assert F(n,p*q)-F(ne,pe*qe)==F(a,p)-F(ae,pe)
    if R%q==0 and gcd(p*pe,R)==1:
        # The true right match works with no inverse of the shared q.
        assert (a*pow(p,-1,R)-ae*pow(pe,-1,R))%R==0
        hits.add('q')
    if R%p==0 and abs(a)<p:
        assert a==0 and ae%(R//p)==0
        if ae:
            hits.add('p_nonzero_other')
    if R%pe==0 and abs(ae)<pe:
        assert ae==0 and a%(R//pe)==0
        if a:
            hits.add('pe_nonzero_other')
    cnt+=1

# Nonempty retained-even hit with nonzero opposite a (the previous
# stronger false pin would wrongly lose this example).
R=2*pe
a=2
ae=0
b=1
assert pe*a-p*ae==R*b and a%(R//pe)==0
hits.add('pe_nonzero_other')
assert {'q','p_nonzero_other','pe_nonzero_other'}<=hits

def isprime(n):
    return n>1 and all(n%k for k in range(2,int(n**.5)+1))


cases=0
for S,B,K,qq in product((17,37,79),(7,21,49,101),(1,2,4),(11,23)):
    for gamma in (-qq//2+1,-1,0,1,qq//2):
        theta=F(gamma,qq)
        for lam in range(B):
            count=0
            for pp in range(S,2*S):
                if not isprime(pp):
                    continue
                ctr=-theta*pp
                lo=(ctr-K).__ceil__()
                hi=(ctr+K).__floor__()
                count+=sum(a%pp!=0 for a in range(lo+(lam*pp-lo)%B,hi+1,B))
            assert count<=20*K*S/B  # finite check only of the proved universal bound
            cases+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(3*(z+s+q-1)-2*s for z,s,q in C)<F('-.14')
assert max(4*(z+s+q-1)-z-2*s for z,s,q in C)<F('-.27')
print(f'{cnt} exact Gamma physical returns/nonunit hits, {cases} shifted prime degree test cases and endpoint corners pass')
