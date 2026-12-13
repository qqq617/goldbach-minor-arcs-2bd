# Independent checks for review note 091 (astra 434-437, 442).
# Exact rationals throughout. Not a copy of check_434/436/437.
from fractions import Fraction as Fr
from itertools import product
from math import gcd
import random

def md(a, b):
    return divmod(a, b)[1]

def F(s):
    return Fr(s)

lo, hi = F('0.22999'), F('0.23001')
PI = (F('0.49999'), F('0.5'))
ETA = (F('0.06249'), F('0.0625'))
GAM = (F(0), F('0.0051'))
p = F('0.016')          # log_A P
zE = F('0.017')         # log_A Z
th = Fr(7, 64)
de = 1 - 2 * th         # 25/32

# vertices of {lo<=x<=y<=z<=hi}
XYZ = [(lo, lo, lo), (lo, lo, hi), (lo, hi, hi), (hi, hi, hi)]
V = [(x, y, z, pi, eta, g) for (x, y, z) in XYZ for pi in PI for eta in ETA for g in GAM]
print('vertices', len(V))

def scales(v):
    x, y, z, pi, eta, g = v
    w = 1 - x - y - z
    q = pi + eta
    f = 1 - y - z - pi - g
    h = pi + 2 * eta - y - z - g
    assert h == 2 * q + f - 1
    c = q + f
    assert c == (x + w) + (eta - g)          # C = N R
    return dict(x=x, y=y, z=z, w=w, pi=pi, eta=eta, g=g, q=q, f=f, h=h,
                f1=f - p, h1=h + p, c=c)

def mx(fun):
    return max(fun(scales(v)) for v in V)

def mn(fun):
    return min(fun(scales(v)) for v in V)

def fl(r):
    return float(r)

print('--- 437 five exponents (max over box) ---')
E4 = mx(lambda s: 2 * s['f1'] + s['h1'] - s['x'])
E6 = mx(lambda s: s['f1'] + 2 * s['h1'] - s['c'])
E7 = mx(lambda s: 2 * s['f1'] + 2 * s['h1'] - s['c'] + Fr(1, 4) + s['f1'] / 4 - s['x'] / 2)
E8 = mx(lambda s: s['f1'] + Fr(3, 2) * s['x'] + s['h1'] - s['c'] + Fr(1, 4) + s['f'] / 4 - s['x'])
E9 = mx(lambda s: s['f1'] + Fr(3, 2) * s['x'] + s['h1'] - s['c'] + Fr(3, 2) * p
        + Fr(1, 4) + s['f1'] / 4 - s['x'])
for name, e in (('(4)', E4), ('(6)', E6), ('(7)', E7), ('(8)', E8), ('(9)', E9)):
    print(name, e, fl(e))
# closed forms used in 437
assert E4 == mx(lambda s: 3 * s['f'] + 2 * s['q'] - 1 - s['x'] - p)
assert E9 == mx(lambda s: s['q'] + Fr(5, 4) * s['f'] + s['x'] / 2 - Fr(3, 4) + Fr(5, 4) * p)
# positive parts really positive
print('min 1/2+f1/2-2x', fl(mn(lambda s: Fr(1, 2) + s['f1'] / 2 - 2 * s['x'])))
print('min 1/2+f1/2-x ', fl(mn(lambda s: Fr(1, 2) + s['f1'] / 2 - s['x'])))
# (8) via 436 (13): A' = aA, so sqrt(A' F1) = sqrt(A F)
print('center gamma=0 (9):', fl(Fr(5625, 10000) + Fr(5, 4) * F('0.04') + F('0.115') - Fr(3, 4) + Fr(5, 4) * p))

print('--- window for the dilation exponent p ---')
low = mx(lambda s: 3 * s['f'] + 2 * s['q'] - 1 - s['x'])
up9 = mn(lambda s: (Fr(3, 4) - s['q'] - Fr(5, 4) * s['f'] - s['x'] / 2) / Fr(5, 4))
upF = mn(lambda s: s['f'] / 2)
print('p must exceed', fl(low), ' below (9):', fl(up9), ' below P^2<F:', fl(upF))
assert low < p < min(up9, upF)

print('--- 434 side conditions ---')
print('P^2/F       ', fl(mx(lambda s: 2 * p - s['f'])))
print('P/Z         ', fl(p - zE))
print('(13) R sqrtN/M', fl(mx(lambda s: (s['eta'] - s['g']) + (s['x'] + s['w']) / 2 - (s['y'] + s['z']))))
print('5: PZ^2/S*B1R/M1', fl(mx(lambda s: p + 2 * zE - s['x'] + (s['pi'] + s['g']) + (s['eta'] - s['g']) - (s['y'] + s['z']))))
print('min f1', fl(mn(lambda s: s['f1'])), ' max f1 - 2p (a|g unique)', fl(mx(lambda s: s['f1'] - 2 * p)))
print('Z^2 vs S, D', fl(2 * zE - lo))

print('--- 436 numerics ---')
print('max h1', fl(mx(lambda s: s['h1'])))
print('max S^2/sqrt(A F1)', fl(mx(lambda s: 2 * s['x'] - Fr(1, 2) - s['f1'] / 2)))
R0 = lambda s: p + s['x'] - s['h']
print('R0 range', fl(mn(R0)), fl(mx(R0)))
print('max M*', fl(mx(lambda s: s['x'] + R0(s) + F('0.07'))))
print('delta(x+R0)-x  min', fl(mn(lambda s: de * (s['x'] + R0(s)) - s['x'])),
      ' conservative', fl(de * (lo + F('0.0809')) - hi))
print('p+delta(x+R0-2p)-x min', fl(mn(lambda s: p + de * (s['x'] + R0(s) - 2 * p) - s['x'])),
      ' conservative', fl(p + de * (lo + F('0.0809') - 2 * p) - hi))
print('(12) F1 R0^2 sqrtE/S max', fl(mx(lambda s: s['f1'] + 2 * R0(s) + F('0.035') - s['x'])), 'vs p', fl(p))
print('(6) bound', fl(-F('0.035') + max(0, mx(lambda s: s['h1'] - F('0.14'))) ))
print('K* = H1 S max', fl(mx(lambda s: s['h1'] + s['x'])),
      ' 2theta K* - h max', fl(mx(lambda s: 2 * th * (s['h1'] + s['x']) - s['h'])))
print('theta(1+f1)-x/2 max', fl(mx(lambda s: th * (1 + s['f1']) - s['x'] / 2)),
      ' theta(1+f) max', fl(mx(lambda s: th * (1 + s['f']))))
R0s = lambda s: s['x'] - s['h']
print('sec6 R0 range', fl(mn(R0s)), fl(mx(R0s)),
      ' delta(x+R0)-x min', fl(mn(lambda s: de * (s['x'] + R0s(s)) - s['x'])),
      ' M* max', fl(mx(lambda s: s['x'] + R0s(s) + F('0.07'))))
print('sec6 (12) max', fl(mx(lambda s: s['f1'] + 2 * R0s(s) + F('0.035') - s['x'])),
      ' large e', fl(mx(lambda s: s['h'] - F('0.14') - F('0.035'))))

print('--- 436 table (10): exponents with e-exponent eps ---')
for v in V[:4]:
    s = scales(v)
    for eps in (F(0), F('0.03'), F('0.07')):
        b = p; S = s['x']; H = s['h']
        Y = p + H + S - eps
        Ms = S + R0(s) + eps
        rows = [(2 * b + 3 * S, Ms, (H + Y) - (b + S) - (b + S + S / 2) - H, S / 2 - Ms),
                (3 * S, Ms - 2 * p, (H + Y) - (b + S) - (S + S / 2) - H, p + S / 2 - Ms),
                (2 * S, Ms - 2 * p - S, (H + Y) - (b + S) - S - H, H - S - eps)]
        for cond, Tstar, coef, claim_coef in rows:
            assert cond - Y == Tstar, (cond, Y, Tstar)
            assert coef == claim_coef, (coef, claim_coef)
print('table (10) lengths and coefficients: ok')

print('--- 442 table ---')
for nm, Rs, R in (('361/368', Fr(6, 17), Fr(2, 7)), ('373/374', F('0.3525'), F('0.30')), ('394', Fr(3, 8), Fr(2, 7))):
    print(nm, 3 * Rs - 1 - R / 2, fl(3 * Rs - 1 - R / 2), ' first two', fl(2 * Rs - 1))

print('--- W_t coset matrix of 436 sec 4 ---')
def primes(n):
    return [k for k in range(2, n) if all(md(k, d) for d in range(2, int(k ** .5) + 1))]
PR = primes(400)
random.seed(91)
cnt = 0
for _ in range(3000):
    b, s, t = random.sample(PR, 3)
    a = random.choice([r for r in PR if r not in (b, s, t)])
    pp = b * s
    l = random.randrange(1, 500)
    e = random.randrange(1, 50)
    if gcd(l * e, pp) != 1:
        continue
    x0 = md(l * e * pow(a * t, -1, pp), pp)
    dp = pow(x0 * t, -1, pp)
    zp = (x0 * t * dp - 1) // pp
    assert x0 * t * dp - pp * zp == 1
    M = ((x0 * t, zp), (pp * t, dp * t))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert det == t and md(pp * t, s * t) == 0
    assert md(dp, pp) == md(a * pow(l * e, -1, pp), pp)      # dual phase has no t
    yv = Fr(random.randrange(1, 100), random.randrange(1, 100))
    eps = 1 / (pp * pp * t * yv)
    # z = -d'/p + i eps ; compute M z exactly as (re, im)
    zr, zi = Fr(-dp, pp), eps
    nr, ni = M[0][0] * zr + M[0][1], M[0][0] * zi
    dr, di = M[1][0] * zr + M[1][1], M[1][0] * zi
    den = dr * dr + di * di
    wr = (nr * dr + ni * di) / den
    wi = (ni * dr - nr * di) / den
    assert wr == Fr(x0, pp) and wi == yv
    cnt += 1
print('coset/action checks passed:', cnt)

print('--- lift identity for Gamma (434 sec 3) ---')
def mu(n):
    r, k = 1, 2
    while k * k <= n:
        if md(n, k) == 0:
            n //= k
            if md(n, k) == 0:
                return 0
            r = -r
        k += 1
    return -r if n > 1 else r
def phi(n):
    return sum(1 for i in range(1, n + 1) if gcd(i, n) == 1)
def divs(n):
    return [d for d in range(1, n + 1) if md(n, d) == 0]
def kern(k, i, U, Z):
    # sum over q|k, q<=Z, primitive chi mod q of chi(i) conj chi(U), divided by phi(k)
    tot = 0
    for q in divs(k):
        if q > Z:
            continue
        tot += sum(mu(q // d) * phi(d) for d in divs(q) if md(i - U, d) == 0)
    return Fr(tot, phi(k))
nl = 0
for l in range(1, 31):
    for a in (2, 3, 5, 7, 11, 13):
        if md(l, a) == 0:
            continue
        for U in range(1, 3 * a * l, 7):
            if gcd(U, a * l) != 1:
                continue
            for i0 in range(l):
                if gcd(i0, l) != 1 and l > 1:
                    continue
                for Z in (1, 3, 6, 40):
                    lifts = [i for i in range(a * l) if md(i, l) == md(i0, l) and gcd(i, a * l) == 1]
                    assert len(lifts) == a - 1
                    lhs = sum(kern(a * l, i, U, Z) for i in lifts)
                    assert lhs == kern(l, i0, U, Z), (l, a, U, i0, Z)
                    nl += 1
print('lift identities passed:', nl)

print('--- dispersion normalisation (symbolic exponents) ---')
for v in V[:8]:
    s = scales(v)
    G = s['f1']; C = s['c']; Ds = C - s['x']; S = s['x']; H = s['h']
    DG = C + Ds + 2 * S - G
    D0 = 2 * C - H
    assert -H + (G + C + Ds + DG) / 2 == D0
    # diagonal of W_G relative to D_G at G=F1
    assert (G + C + Ds + S + s['h1']) - DG == 2 * G + s['h1'] - S
    # gain versus undilated diagonal 2f+h-x
    assert 2 * G + s['h1'] - S == (2 * s['f'] + s['h'] - S) - p
print('normalisation identities: ok')
