#!/usr/bin/env python3
"""Exact finite checks for the raw four-delta shared zero chart."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q

u = 13
p, q, a, z = 17, 19, 23, 29
D, D2, M = p*q, a*z, p*q*z
def mod(x):
    return x % 1

def ratio(num, den, modn):
    return Q((num * pow(den, -1, modn)) % modn, modn)

count = 0
for t, s, h, d, e0, v, r in product(range(3), range(3), range(-2,3),
                                     range(1,3), range(1,3), range(-2,3),
                                     [31, 33, p, q, a, z, u]):
    H = u*h - D*((t*pow(D,-1,u)) % u)
    assert H % u == -t % u
    lhs = (ratio(r*v*h, D2, D) + ratio(r*v*d, p*D2, q)
                              + ratio(r*v*e0, D*a, z))
    rhs = (ratio(r*v*H, u*D2*q, p) +
           ratio(r*v*(H+u*d), u*D2*p, q) +
           ratio(r*v*e0, D*a, z))
    assert mod(lhs) == mod(rhs)
    phi = rhs + ratio(r*s*v,D*D2,u)
    gate = ((r*v*H) % p == 0 and (r*v*(H+u*d)) % q == 0
            and (r*v*e0) % z == 0 and (r*s*v) % u == 0)
    assert (mod(phi) == 0) == gate
    if r not in (p, q, a, z, u):
        a1 = (r*v*pow(D2,-1,D)) % D
        n1 = a1-D
        n2 = (n1*D2-r*v)//D
        assert n1*D2-n2*D == r*v
        assert mod(-ratio(n2*e0,a,z)) == mod(ratio(r*v*e0,D*a,z))
    count += 1

# Two triples and one shared r mode. No independent choice of r FFT per triple.
p3,q3,p4,q4=31,37,41,43
D3,D4=p3*q3,p4*q4
e0=2
for s,t,h1,h3,d,b,v,w in product(range(2),repeat=8):
    H1=u*h1-D*((t*pow(D,-1,u))%u)
    H3=u*h3-D3*((-t*pow(D3,-1,u))%u)
    assert (H1+H3)%u==0
    vals=[(p,v*H1,u*D2*q),(q,v*(H1+u*d),u*D2*p),(z,v*e0,D*a),
          (p3,w*H3,u*D4*q3),(q3,w*(H3+u*b),u*D4*p3),(q4,w*e0,D3*p4)]
    phi=sum(ratio(n,D0,m) for m,n,D0 in vals)+ratio(s*v,D*D2,u)+ratio((s+t)*w,D3*D4,u)
    for eps in [1,u,p,q,a,z,p3,q3,p4,q4]:
        gate=all((eps*n)%m==0 for m,n,_ in vals)
        sm=s*v*pow(D*D2,-1,u)+(s+t)*w*pow(D3*D4,-1,u)
        assert (mod(eps*phi)==0)==(gate and (eps*sm)%u==0)
        count+=1

# Exact s root count with/without the extra affine term possible in one-zero IE.
for al, be, t, ext in product(range(u), repeat=4):
    roots = [s for s in range(u) if (s*(al+be)+t*(be+ext))%u == 0]
    assert len(roots) == (1 if (al+be)%u else u if t*(be+ext)%u==0 else 0)
    if ext == 0 and t and len(roots) == u:
        assert al==be==0

# Shared-j zero under epsilon IE retains occupancy only at primes not in ε.
for eps in [1,p,q,z,a,u]:
    for H,d,e0,v in product(range(-2,3), range(1,3), range(1,3), range(-3,4)):
        target = ((p, H),(q,H+u*d),(z,e0))
        assert all((eps*v*R)%s==0 for s,R in target) == all(
            v*R%s == 0 for s,R in target if eps%s)
    for j,d in product(range(-3,4),range(1,4)):
        if j:
            assert ((eps*j*d)%z==0)==(eps==z)

# Finite completion analogue of the high-pass cap identity:
# at each Fourier t, geometric orthogonality in the d-wave leaves only
# frequencies divisible by q; the high-pass has none of those.
for prime in [17,19,29]:
    vals = {a: (1+a*a)%7 for a in range(-5,6) if a}
    for mod0 in range(prime):
        constant_frequency = sum(w for a,w in vals.items() if a%prime==0)
        assert constant_frequency == 0
        # Exact polynomial modulo z^prime-1: all remaining coefficients are
        # equal, hence their value at any nontrivial prime root is zero.
        coeff = Counter()
        for d in range(prime):
            for a,w in vals.items():
                coeff[a*(mod0-d)%prime] += w
        assert all(coeff[j] == sum(vals.values()) for j in range(prime))
        # Removing d=0 gives exactly minus its contribution at the root.
        for a,w in vals.items():
            coeff[a*mod0%prime] -= w
        assert all(coeff[j]+sum(w for a,w in vals.items() if a*mod0%prime==j)
                   == sum(vals.values()) for j in range(prime))

# Actual mixed pair budget: all small/large L choices cancel as
# M_even*max(L_odd,L_even)*S². Test symbolic exponent in exact rationals.
H, H0, S = Q('.152735'), Q('.150035'), Q('.300185')
for a,b,c,d in product([H,H0],repeat=4):
    L1,M1,L2,M2=max(a,b),min(a,b),max(c,d),min(c,d)
    Lm,Lp=min(L1,L2),max(L1,L2)
    pref=M1+M2+Lm-3*S
    two_short=2*S-Lm-M1
    primes_and_eta=3*S+Lp
    assert pref+two_short+primes_and_eta==M2+Lp+2*S<=2*H+2*S
bounds=[]
for Z,S,Qarch in product([Q('.28995'),Q('.29005')],
                         [Q('.29989'),Q('.300185')],
                         [Q('.5624'),Q('.5625')]):
    h=Z+S+Qarch-1
    assert 2*(2*S+2*h)+2*Z+3*S == 2*Z+7*S+4*h
    bounds.append(2*h-Z)
assert max(bounds)==Q('.01542')<Q('.016')
print(count, 'exact local phase/zero checks; s-fibres, mixed caps, and 8 scale corners')
