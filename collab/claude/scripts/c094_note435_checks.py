# Checks for Claude 094: internal algebra of astra 435 (sections 2-5).
# Part A: brute-force the orthogonality bounds (2) and (7) on small moduli.
# Part B: random log-uniform parameters for the inequalities after (8), (9) and in section 5.
import cmath, math, random
random.seed(94)

def md(a, b):
    return divmod(a, b)[1]

def e(x):
    return cmath.exp(2j * math.pi * x)

print('--- (2): sum_m |C_s(z m)|^2 <= c R min(Y R, Y + b s) ---')
worst2 = 0.0
for (b, s) in ((3, 101), (5, 211), (7, 97), (1, 307)):
    p = b * s
    for R in (3, 7, 15):
        rs = [r for r in range(-R, R + 1) if r != 0 and math.gcd(abs(r), p) == 1]
        zr = {r: cmath.exp(2j * math.pi * random.random()) for r in rs}
        lam = 1
        while math.gcd(lam, p) != 1:
            lam = random.randrange(1, p)
        inv = {r: pow(r, -1, p) for r in rs}
        for z in (1, 2, b if b > 1 else 3):
            if md(z, s) == 0:
                continue
            for Y in (50, 400, 2500):
                tot = 0.0
                for m in range(Y, 2 * Y):
                    v = sum(zr[r] * e(md(lam * z * m * inv[r], p) / p) for r in rs)
                    tot += abs(v) ** 2
                bound = R * min(Y * R, Y + b * s)
                worst2 = max(worst2, tot / bound)
print('max ratio (2):', round(worst2, 3))

print('--- (7): sum_m |sum_{a,r} z e_bs(c m a rbar)|^2 <= c (T + b s) U R (1 + U R / s) ---')
worst7 = 0.0
for (b, s) in ((3, 101), (5, 103), (2, 211)):
    p = b * s
    for (U, R) in ((5, 4), (12, 6), (30, 8)):
        As = list(range(U, 2 * U))
        rs = [r for r in range(-R, R + 1) if r != 0 and math.gcd(abs(r), p) == 1]
        coef = {(a, r): cmath.exp(2j * math.pi * random.random()) for a in As for r in rs}
        for cfac in (1, b):
            for T in (60, 500):
                tot = 0.0
                for m in range(T, 2 * T):
                    v = 0
                    for (a, r), zz in coef.items():
                        v += zz * e(md(cfac * m * a * pow(r, -1, p), p) / p)
                    tot += abs(v) ** 2
                bound = (T + b * s) * U * len(rs) * (1 + U * len(rs) / s)
                worst7 = max(worst7, tot / bound)
print('max ratio (7):', round(worst7, 3))

print('--- section 3-5 inequalities on random parameters ---')
def lu(lo, hi):
    return math.exp(random.uniform(math.log(lo), math.log(hi)))
bad = 0
N = 200000
for _ in range(N):
    S = lu(1e6, 1e12)
    b = lu(1, S ** 0.25)
    R = lu(1, S ** 0.5)
    X = lu(1, S)
    Y = lu(max(S, S * S / X * 1.0001), S * S)
    Om = lu(1e-6, 1e6)
    D0 = lu(1, 1e6)
    b1 = lu(1, D0); b2 = lu(1, D0)
    B = b1 * b2
    Z0 = lu(1e-9, 1) / D0
    br5 = (1 + 1 / Om) * (b * S ** 0.25 + b * S ** 1.5 / Y + Y / X + b * S ** 1.25 / X)
    # large common factor, U >= S^(1/4)
    U = lu(S ** 0.25, S)
    no_om = Z0 / U * (1 + b * S * b2 * U / Y) * (1 + U * R / S)
    with_om = Om * Z0 / U * (S * D0 / (Om * B * U * U)) * (1 + b * S * b2 * U / Y) * (1 + U * R / S)
    if no_om > 4 * (1 + b * S / Y + R / S + b * S * R / Y):
        bad += 1
    if 1 + b * S / Y + R / S + b * S * R / Y > 4 * br5:
        bad += 1
    if with_om > 4 * (S ** 0.25 + b * S ** 1.5 / Y):
        bad += 1
    # small common factor, U < S^(1/4)
    U2 = lu(1, S ** 0.25)
    nine = Z0 * (1 + Y * b1 / (X * b2)) * (1 + b * S * b2 * U2 / Y)
    if nine > 4 * (1 + Y / X + b * S ** 1.25 / Y + b * S ** 1.25 / X):
        bad += 1
    # section 5
    lhs5 = X * Y / S ** 3 * (b * S ** 0.25 + b * S ** 1.5 / Y + Y / X + b * S ** 1.25 / X)
    if lhs5 > 4 * (b + Y * Y / S ** 3):
        bad += 1
print('violations:', bad, 'of', 5 * N)
