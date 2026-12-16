"""Finite arithmetic aid for the signed large common-factor trim."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, pi, prod
from random import Random

rng = Random(20261216)
ps = (11,13,17,19)
D = prod(ps)
frequency = normalization = separated = restoration = 0
for u, ell, A in ((2,3,5),(4,3,11),(6,5,7),(8,5,3),(9,7,5)):
    assert gcd(u,ell*A*D)==1
    bulk = artificial = all_single_bad = exact_union_bad = 0j
    for _ in range(400):
        d = rng.randrange(1,400)
        a = rng.randrange(-900,900)
        if gcd(a,d)!=1 or gcd(a*d,D)!=1:
            continue
        slopes = tuple((a*pow(d,-1,p)+p//2)%p-p//2 for p in ps)
        assert all((a-d*v)%p==0 for p,v in zip(ps,slopes))
        if len(set(slopes))==4 and all(slopes):
            assert all(a-d*v for v in slopes)
            separated += 1
        if d == 1 and abs(a)<min(ps)/2:
            assert len(set(slopes))==1
        for g in range(1,90):
            assert g < min(p*q for p,q in combinations(ps,2))
            v0 = exp(2j*pi*F((A*g*d*pow(ell*D,-1,u))%u,u))
            weight = (g+4)*(1+1j*(a%3))*v0
            artificial += weight
            containing = tuple(p for p in ps if g%p==0)
            if not containing:
                assert gcd(g,D)==1
                assert all(((g*a)-(g*d)*v)%p==0 for p,v in zip(ps,slopes))
                bulk += weight
            else:
                exact_union_bad += weight
            for p in containing:
                m = g//p
                Ds = D//p
                assert (A*g*d*pow(ell*D,-1,u)-A*m*d*pow(ell*Ds,-1,u))%u==0
                assert F(g*a,D) == F(m*a,Ds) and F(g*d,u*D) == F(m*d,u*Ds)
                frequency += 1
                all_single_bad += weight
            if d%u==0:
                assert (A*g*d*pow(ell*D,-1,u))%u==0
    assert abs(bulk-(artificial-all_single_bad)) < 1e-8*max(1,abs(bulk))
    assert abs(all_single_bad-exact_union_bad) < 1e-8*max(1,abs(bulk))
    restoration += 1

# Parseval of periodic peaks and zero mean over p+1 projective slopes.
for p in ps:
    for H in range(2,6):
        coeff = {b: complex(rng.randrange(-3,4),rng.randrange(-3,4))
                 for b in range(-H,H+1) if b and 2*abs(b)<p}
        vals = [sum(c*exp(-2j*pi*b*v/p) for b,c in coeff.items())/H
                for v in range(p)] + [0j]
        assert abs(sum(vals)) < 1e-11
        finite = sum(abs(v)**2 for v in vals)/len(vals)
        via = sum(abs(c)**2 for c in coeff.values())*p/((p+1)*H**2)
        assert abs(finite-via) < 1e-11
        normalization += 1

# Composite Ramanujan zero frequency and divisor aggregation. The analytic
# Weil bound for nonzero frequencies is separate; this is not a test of it.
ramanujan = weighted_divisors = 0
for u in range(2,141):
    for n in range(-19,20):
        r = sum(exp(2j*pi*F((n*t)%u,u)) for t in range(u) if gcd(t,u)==1)
        assert abs(r.imag)<1e-10 and abs(r.real)<=gcd(n,u)+1e-10
        ramanujan += 1
for M in (15,27,72,121):
    for md in range(1,180):
        tau = sum(md%d==0 for d in range(1,md+1))
        assert sum(gcd(u,md) for u in range(M,2*M+1)) <= 3*M*tau
        weighted_divisors += 1

beta_low,beta_old,beta_hi,delta = F(".29010"),F(".353"),F(".427"),F(".0025")
boxes=product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
              (F(".5624"),F(".5625")))
worst = [F(-1)]*3
worst_previous = [F(-1)]*2
for z,s,q in boxes:
    f,h,v = z+s-q,z+s+q-1,1-z-q
    p,n,k = z-f,z,h+2*s
    target = 2*z+4*s+2*v
    # High G, one restored factor with completion over the true short
    # ell support, and the same-phase u|d branch after graph expansions.
    raw_high = (n+p)+(beta_hi-s)+(k-beta_hi)+(3*s-beta_hi)+4*v
    raw_middle = F(3,2)*n+(beta_low-s)+(k-beta_low)+(3*s-beta_low)+F(7,2)*v
    raw_axis = p+beta_low+(k-beta_low)+(3*s-beta_low)+3*v
    exps = [raw_high-target,raw_middle-target,raw_axis-target]
    assert exps[0] == 1-2*z-beta_hi
    assert exps[1] == F(1,2)-z+s-q/2-beta_low
    assert exps[2] == s-2*z+q-beta_low
    assert beta_low-z >= F(".00005")
    assert beta_hi < 2*s and (k+3*s-2*beta_hi)>2*s
    assert 2*z+v > 2*s and delta<v/2
    # Retain previous audited direct branches, before ell completion /
    # expanding all near and small vertices at the u|d axis.
    previous = [1-2*z-v/2-beta_old,s-2*z+q+delta-beta_old]
    worst_previous = [max(a,b) for a,b in zip(worst_previous,previous)]
    worst = [max(a,b) for a,b in zip(worst,exps)]
assert worst == [F("-.0069"),F("-.061065"),F("-.007315")]
assert worst_previous == [F("-.006675"),F("-.067715")]
print(f"{frequency} exact factor cancellations; {separated} nonzero separated locks;"
      f" {restoration} weighted artificial extensions; {normalization} local mean/Parseval")
print(f"{ramanujan} composite Ramanujan checks; {weighted_divisors} divisor-average checks")
print("Worst exponents: "+", ".join(str(float(e)) for e in worst))
print("Previous direct regimes: "+", ".join(str(float(e)) for e in worst_previous))
