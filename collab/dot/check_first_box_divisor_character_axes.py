from itertools import product,islice
from math import gcd
import numpy as np
from sympy import primitive_root

def e(a,p):
    return np.exp((2j*np.pi/p)*(a%p))
def chars(p):
    g=primitive_root(p)
    rows=[]
    logs={pow(int(g),j,p):j for j in range(p-1)}
    for h in range(p-1):
        rows.append(lambda a,h=h: e(h*logs[a%p],p-1) if a%p else 0)
    return rows
def tau(chi,p):
    return sum(chi(x)*e(x,p) for x in range(p))

ncount=0
for u,r,pa,pi in [(5,13,(7,11),(17,19)),(5,17,(),(7,11,13,19)),(5,19,(7,),(11,13,17)),(5,31,(7,11,13),(17,)),(5,31,(7,11,13,17),())]:
    ma,mi=np.prod(pa,dtype=int),np.prod(pi,dtype=int)
    ma,mi=int(ma),int(mi)
    chi=chars(u)[1]
    for ix in islice(product(*[range(1,p-1) for p in pa]), 15):
        eta_i=[chars(p)[h] for p,h in zip(pa,ix)]
        eta=lambda a:np.prod([f(a) for f in eta_i])
        for d in [1,*pi,mi]:
            for h in range(1,10):
                b=h*(mi//d)
                for avec in product(range(1,3),repeat=len(pa)):
                    lhs=chi(ma)*chi(d)*np.conj(chi(h*ma*mi))*eta(u*r*d)*np.conj(eta(h))
                    lhs*=np.prod([tau(f,p)*f(ma//p)*np.conj(f(ma*mi//p*a)) for p,f,a in zip(pa,eta_i,avec)])
                    rhs=np.conj(chi(b))*eta(u*r)*np.conj(eta(b))*np.prod([tau(f,p)*np.conj(f(a)) for p,f,a in zip(pa,eta_i,avec)])
                    assert np.isclose(lhs,rhs)
                    ncount+=1
for p in (7,11,19,37):
    for z in range(p):
        for a in (-2,-1,1,2):
            lhs=sum(tau(f,p)*np.conj(f(z*a)) for f in chars(p)[1:])/(p-1)
            rhs=(e(a*z,p)+1/(p-1)) if z else 0
            assert np.isclose(lhs,rhs)
assert gcd(13,0)==13
# Area count incl q=0 and q=r*d checked against each difference residue.
rset=(13,17,19,23)
ps=(29,31)
V=5
for r,q in product(rset,range(-31*V,31*V+1)):
    ok=all(any((q-r*h)%p==0 for h in range(-V,V+1)) for p in ps)
    if ok and q%r==0:
        assert abs(q//r)<=V
print(f"checked {ncount} CRT/Gauss factorizations, nonprincipal local baselines, and q-multiple-r class")
