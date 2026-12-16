"""Check the finite signs/scale in the direct reverse audit; not a GRH proof."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, prod

primes = (2, 3, 5, 7)
D, u = prod(primes), 11
iu, iD = pow(u, -1, D), pow(D, -1, u)
e = lambda t: exp(2j*pi*float(t % 1))
close = lambda a, b: abs(a-b) <= 4e-9*max(1, abs(a), abs(b))
pts = list(product(*(range(p) for p in primes)))
center = lambda v, p: (v+p//2) % p-p//2
raw = {}
for pt in pts:
    v = tuple(center(x, p) for x, p in zip(pt, primes))
    raw[pt] = F(prod((i+2)*x+1 for i, x in enumerate(v))) if all(v) and len(set(v)) == 4 else F(0)
assert any(raw.values())
def average(table, i):
    return {v: sum(table[v[:i]+(t,)+v[i+1:]] for t in range(primes[i]))/primes[i]
            for v in pts}
projected = raw.copy()
for i in range(4):
    avg = average(projected, i)
    projected = {v: projected[v]-avg[v] for v in pts}
assert any(projected.values())
for i in range(4):
    assert not any(average(projected, i).values())

units = {v: pow(v, -1, D) for v in range(D) if gcd(v, D) == 1}
def direction(d, a):
    if d % D not in units:
        return 0
    s = a*units[d % D]
    return float(projected[tuple(s % p for p in primes)])

# Test finite Fourier orientation with the second coordinate negated.
torus = [(b, j, direction(b, -j)) for b, j in product(range(D), repeat=2)
         if direction(b, -j)]
ft_cases = [(0, 0), (1, 0), (0, 1), (1, 1), (3, 11), (19, 6),
            (-23, 53), (37, -91), (-109, -147), (210, 211)]
for nu_b, nu_j in ft_cases:
    lhs = sum(w*e(F(nu_b*b+nu_j*j, D)) for b, j, w in torus)
    assert close(lhs, D*direction(nu_j, nu_b)), (nu_b, nu_j, lhs)

shift_cases = 0
for xi0, nu_j in product(range(1, u), range(-110, 111)):
    alpha = xi0*iu % D
    assert (F(nu_j, D)*(F(xi0, u)-alpha)-F(xi0*nu_j*iD, u)).denominator == 1
    shift_cases += 1

# Direct infinite Poisson with a non-even translated Gaussian; tails beyond
# five standard scales are far smaller than the floating check tolerance.
m, scale_d, scale_a = 3, 15.4, 16.7
center_d, center_a = 3.1, -2.3
W = lambda d, a: exp(-pi*(((d-center_d)/scale_d)**2+((a-center_a)/scale_a)**2))
def W_hat(x, y):
    return scale_d*scale_a*exp(-pi*((scale_d*x)**2+(scale_a*y)**2))*e(-center_d*x-center_a*y)
for xi0 in (1, 4, 7, 10):
    lhs = 0j
    rhs = 0j
    H_j = {j: W_hat((j+xi0/u)/(D*m), 0) for j in range(-192, 193)}
    H_b = {b: W_hat(0, b/(D*m))/(scale_d*scale_a*m**2) for b in range(-192, 193)
           if gcd(b, D) == 1}
    for b, wb in H_b.items():
        lhs += wb*sum(wj*direction(u*b, -(xi0+u*j)) for j, wj in H_j.items())
    for d, a in product(range(-35, 36), repeat=2):
        coeff = direction(d, a)
        if coeff:
            rhs += coeff*W(m*d, m*a)*e(F(-xi0*d*iD, u))
    assert close(lhs, D*rhs), (xi0, lhs, D*rhs)

lock_cases = 0
for ell, h, A, m, d in product(range(1, u), range(1, u), range(1, u), (1, 2, 7), range(u)):
    c = ell*h*pow(A*m, -1, u)
    short = sum(e(F(xi0*(c-d*iD), u)) for xi0 in range(1, u))/u
    constant = sum(e(F(-xi0*d*iD, u)) for xi0 in range(1, u))/(u*(u-1))
    islock = int((ell*D*h-A*m*d) % u == 0)
    assert close(short, islock-1/u)
    assert close(short+constant, (islock-1/(u-1)) if d else 0)
    lock_cases += 1

G = F('.2895')
worst = [F(-1)]*4
for z, s, q in product((F('.28995'), F('.29005')), (F('.29989'), F('.300185')),
                       (F('.5624'), F('.5625'))):
    h, f, v = z+s+q-1, z+s-q, 1-z-q
    np = F(3, 2)*q+F(7, 2)*s-z-1-2*G
    raw_origin = 1+s-2*z-2*G
    vals = (np-F(3, 2)*F('.0212'), raw_origin-F('.15'), raw_origin-z, v-f-G)
    worst = [max(a, b) for a, b in zip(worst, vals)]
assert worst == [F('-.0063525'), F('-.008715'), F('-.148665'), F('-.16929')]
print(f'{len(ft_cases)} finite FT checks, {shift_cases} rational-shift checks, 4 Gaussian reverse Poisson checks')
print(f'{lock_cases} exact Gauss/short lock checks; worst exponents ' + ', '.join(str(float(v)) for v in worst))
