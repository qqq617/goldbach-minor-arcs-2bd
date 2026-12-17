from fractions import Fraction as Q
from itertools import product
from math import gcd
from functools import lru_cache

@lru_cache(maxsize=None)
def phi(n):
    return sum(gcd(t,n)==1 for t in range(n))

def K(u,t,s):
    return Q(int((u-t)%s==0))-Q(1,s-1)

pointwise=zero_modes=coefficients=0
for s in [3,5,7,11,13,17]:
    for u,d in product(range(1,s),repeat=2):
        f=[K(u,t,s)*K(d,t,s) for t in range(1,s)]
        avg=sum(f)/(s-1)
        assert avg==(Q(int(u==d))-Q(1,s-1))/(s-1)
        J=[]
        for t in range(1,s):
            val=f[t-1]-avg
            alt=int(u==d)*K(u,t,s)-(K(u,t,s)+K(d,t,s))/(s-1)
            assert val==alt
            J.append(val)
            pointwise+=1
        assert sum(J)==0
        for h in range(1,s):
            # Polynomial coefficient test of the primitive s-th root identity.
            v=[Q(0)]*s
            A=2
            for m in range(1,s):
                v[(-h*m)%s]+=J[(A*pow(m,-1,s))%s-1]
            rhs=[Q(0)]*s
            rhs[(-h*(A*pow(u,-1,s)))%s]+=Q(int(u==d))-Q(1,s-1)
            rhs[(-h*(A*pow(d,-1,s)))%s]-=Q(1,s-1)
            rhs[0]+=(Q(int(u==d))-Q(2,s-1))/(s-1)
            dif=[x-y for x,y in zip(v,rhs)]
            assert len(set(dif))==1
            coefficients+=1
        zero_modes+=1

# Finite cyclic Parseval by exact subgroup geometric sums, also for composite
# orders. A nonzero delta generates B/gcd(B,delta) distinct roots.
parseval=0
for B in range(2,12):
    kernel=[B]
    for delta in range(1,B):
        g=gcd(B,delta)
        counts=[sum((k*delta)%B==n for k in range(B)) for n in range(B)]
        assert counts==[g if n%g==0 else 0 for n in range(B)]
        order=B//g
        assert order>1
        # (1-X)(1+...+X^(order-1)) is exactly 1-X^order.
        poly=[1]*order
        multiplied=[1]+[poly[i]-poly[i-1] for i in range(1,order)]+[-1]
        assert multiplied==[1]+[0]*(order-1)+[-1]
        kernel.append(0)
    for seed in range(1,12):
        vals=[(i*i+3*seed*i+seed*seed)%13-6 for i in range(B)]
        assert (sum(vals[i]*vals[j]*kernel[(i-j)%B]
                    for i,j in product(range(B),repeat=2))
                == B*sum(x*x for x in vals))
        parseval+=1

# Original left equality coefficient of the complete set of nonprincipals.
orthog=0
for B in [3,5,7,11,13]:
    for u,d in product(range(1,B),repeat=2):
        C=Q(int(u==d),B-1)-Q(1,(B-1)**2)
        assert C==(Q(int(u==d)*(B-1)-1))/(B-1)**2
        orthog+=1

z0,z1,s0,s1,q0,q1,e1,a1,d1=map(
    Q,[".28995",".29005",".29989",".300185",".5624",".5625",
       ".0625",".00262",".20006"])
assert d1+e1-z0==Q("-.02739")
assert z0+s0-q1==Q(".02734")
assert d1+e1-s0==Q("-.03733")
assert z1+q1-1==Q("-.14745")
assert d1+e1-(1-z1)==Q("-.44739")
assert e1+2*s1+z1-1==Q("-.04708")
assert a1+2*s1+z1-1==Q("-.10696")
assert (z1+2*s1+2*Q(".5")+2*a1-2)/4==Q("-.026085")
print(f"{pointwise} exact output values, {zero_modes} zero modes, "
      f"{coefficients} nonzero additive coefficient cases, {parseval} formal Parseval identities, "
      f"{orthog} character coefficients and eight rational scale conditions passed")
