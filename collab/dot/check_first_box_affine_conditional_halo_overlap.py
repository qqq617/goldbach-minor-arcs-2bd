"""Exact modular and exponent audits for the conditional affine halo lemma."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

p = 11
qs = ((13, 17, 19), (13, 17, 23))
u_primes = (5, 7)

def torus_theta(qps, label, b):
    q = prod(qps)
    if gcd(b, q) != 1:
        return None
    k = -sum(a*(q//r)*pow(b, -1, r) for r, a in zip(qps, label)) % q
    theta = F(k, q)
    assert theta.denominator == q
    r3 = sum(F(a, r) for a, r in zip(label, qps))
    assert (b*theta+r3).denominator == 1
    return theta, r3

sectors = defaultdict(list)
halos = locks = reciprocities = 0
for b in list(range(-21, 0))+list(range(1, 22)):
    if b % p == 0:
        continue
    for qps in qs:
        for lab in product((-2, -1, 1, 2), repeat=3):
            value = torus_theta(qps, lab, b)
            if value is None:
                continue
            theta, r3 = value
            for a in range(1, p):
                if abs(theta-F(a, p)) > F(1, 220):
                    continue
                n = b*(p*theta-a)+p*r3
                assert n.denominator == 1 and n % p == (-a*b) % p and n % p
                assert (n*prod(qps)-p*r3*prod(qps)) % b == 0
                assert n*prod(qps)-p*r3*prod(qps)
                sectors[b, a].append((qps, lab, theta, r3, n))
                halos += 1
                for u, t, h in product(u_primes, (-2, -1, 1, 2), (1, 2)):
                    q = prod(qps)
                    xi0 = 3*t*pow(h, -1, u) % u
                    k = int(theta*q)
                    lhs = F(k*xi0*pow(u, -1, q), q)
                    rhs = F(-xi0*k*pow(q, -1, u), u)+F(xi0, u)*theta
                    assert (lhs-rhs).denominator == 1
                    reciprocities += 1

same = cross = one_change = 0
for (b, a), terms in sectors.items():
    for q, lab, t, r3, n in terms:
        for qp, labp, tp, r3p, np in terms:
            assert n == np
            w = t-tp
            assert b*w == -(r3-r3p)
            if lab != labp and q == qp:
                assert w and (prod(q)*(r3-r3p)) % b == 0
                same += 1
            if q != qp:
                shared = set(q)&set(qp)
                unique = set(q)^set(qp)
                assert len(shared) == len(unique) == 2 and w
                assert all(w.denominator % r == 0 for r in unique)
                assert (w.denominator*(r3-r3p)) % b == 0
                cross += 1
                if sum(lab[q.index(r)]!=labp[qp.index(r)] for r in shared) <= 1:
                    one_change += 1
                for u, h, k in product(u_primes, (1,2), range(-7,8)):
                    # e_u(-A s omega / h) surviving Fourier residue; sign of k
                    # chosen to match e(k s/u).
                    A = 3
                    w_u = (-A*w.numerator*pow(h*w.denominator,-1,u)) % u
                    assert ((w_u+k) % u == 0) == (
                        (A*w.numerator-h*w.denominator*k) % u == 0)
                    assert A*w.numerator-h*w.denominator*k
                    locks += 1

assert halos and reciprocities and same and cross and one_change and locks

worst = [F(-2)]*4
for z, s, q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),
                       map(F,('.5624','.5625'))):
    h,f,v=z+s+q-1,z+s-q,1-z-q
    g,m=F('.2895'),F('.0212')
    vals=((m+h-g)/2,(m+3*h-s-g)/2,h-(g+f)/2,h-g-(s+v)/2)
    worst=[max(a,b) for a,b in zip(worst,vals)]
assert worst == list(map(F, ('-.0577825','-.05514','-.0058825','-.3605825')))
print(f'{halos} halo lifts; {reciprocities} reciprocity checks; {locks} short congruences')
print(f'{same} same-product unequal-label and {cross} different-product pairs ({one_change} with <=1 marked change)')
print('Worst final exponents: '+', '.join(str(float(k)) for k in worst))
