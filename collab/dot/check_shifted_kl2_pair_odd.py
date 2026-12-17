#!/usr/bin/env python3
"""Prime-power stationary phase and the shifted root-branch operator (exact).
No third-party packages. Coefficients of p^k-th roots of unity are compared
in Z[X]/Phi_{p^k}(X), not using complex numerics.
"""
from collections import Counter
from math import gcd

def equal(a,b,p,q):
    step=q//p
    return all(len({a[i+j*step]-b[i+j*step] for j in range(p)})==1
               for i in range(step))

def leg(z,p):
    a=pow(z%p,(p-1)//2,p)
    return -1 if a==p-1 else a

def root_list(p,q):
    roots={z:[] for z in range(q)}
    for a in range(q):
        if a%p:
            roots[a*a%q].append(a)
    return roots

def stationary(p,k):
    q=p**k
    roots=root_list(p,q)
    units=[a for a in range(q) if a%p]
    a_count=0
    for z in range(q):
        direct=Counter((a+z*pow(a,-1,q))%q for a in units)
        model=Counter()
        for a in roots[z]:
            if k%2==0:
                model[2*a%q]+=p**(k//2)
            else:
                for y in range(p):
                    model[(2*a+(q//p)*(pow(a,-1,p)*y*y%p))%q]+=p**(k//2)
        assert equal(direct,model,p,q)
        a_count+=1
    return a_count

def pair_operator(p,k):
    q=p**k
    ir4=pow(4,-1,q)
    units=[a for a in range(q) if a%p]
    roots=root_list(p,q)
    base_count=pair_count=nonunit_count=0
    for delta in range(q):
        fiber=[[] for _ in range(q)]
        nu_masks=Counter()
        for t in units:
            if (t-delta)%p==0 or (t+delta)%p==0:
                continue
            m=((t-delta)**2*pow(t,-1,q)*ir4)%q
            assert m%p and (m+delta)%p
            derivative=((1-delta**2*pow(t,-2,q))*ir4)%q
            assert derivative%p
            fiber[m].append(t)
            nu_masks[m]+=1
        assert max(nu_masks.values(),default=0)<=2
        base_count+=q
        for m in range(q):
            for x in units:
                direct=Counter()
                for a in roots[m*x%q]:
                    for b in roots[(m+delta)*x%q]:
                        direct[(2*(a-b))%q]+=leg(a*b,p) if k%2 else 1
                model=Counter()
                for t in fiber[m]:
                    for v in roots[x*t%q]:
                        model[2*v%q]+=leg(delta*delta-t*t,p) if k%2 else 1
                    if delta%p==0:
                        for w in roots[x*pow(t,-1,q)%q]:
                            model[-2*delta*w%q]+=leg(t*t-delta*delta,p) if k%2 else 1
                assert equal(direct,model,p,q)
                pair_count+=1
                nonunit_count+=int(delta%p==0)
    return base_count,pair_count,nonunit_count

def cubecrt_counts():
    field=(9,25,49)
    n=field[0]*field[1]*field[2]
    for h in range(n):
        factors=[gcd(q,h) for q in field]
        assert factors[0]*factors[1]*factors[2]==gcd(n,h)
    return n

if __name__=="__main__":
    params=((3,2),(3,3),(5,2),(7,2))
    print("stationary phase cases:",[stationary(*i) for i in params])
    print("regular shift/fiber, pair kernel, p|delta cases:",[pair_operator(*i) for i in params])
    print("odd CRT gcd factor cases:",cubecrt_counts())
