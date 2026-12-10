# Claude 065: size of the critical segment of 184 (3) that is left after 185, and what Weil-only variants add.
# Units are exponents of A.  b ~ A^t prime (weight log b/b ~ dt), e ~ A^eta squarefree (weight 1/e ~ d eta),
# left cofactor a squarefree in (1/16, 1/4] with prime exponents pi_1 < ... < pi_j (measure prod d pi/pi),
# left weight |k(a)-1|, k = number of prime factors <= 1/16.
# Segments (184, 185): I1 = t in (7/16, 29/64] with P^-(a) > 1/16; I2 = t in (29/64, 15/32) with P^-(a) > 1/24.
# Beyond 1/2: t + eta > 1/2 (critical divisors e > F_b).  Critical after 185: 7t + 8eta + 5mu > 4, mu = P^-(a).
# Variants tested on the critical part:
#   F2: Fouvry (C.2) with R = b*e1, S = e2:  5mu + 7w + max(0, 2w-1) <= 4   (needs a divisor of e of suitable size)
#   M:  Maynard I Prop 12.2 read with Q2 = 1:  6mu + 7w < 4 and 2w < 1 + mu
import math
import random

random.seed(6502)
U = 1 / 16
X = 1 / 4


def sample_a(lo):
    j = random.choice([1, 2, 3, 4, 5])
    ps = sorted(math.exp(random.uniform(math.log(lo), math.log(X))) for _ in range(j))
    s = sum(ps)
    if s <= U or s > X:
        return None
    return j, ps, (math.log(X / lo)) ** j / math.factorial(j) * 5


def run(n_samples):
    tot = crit = f2 = m = 0.0
    hist = {}
    for _ in range(n_samples):
        t = random.uniform(7 / 16, 15 / 32)
        eta = random.uniform(0, U)
        w = t + eta
        if w <= 0.5:
            continue
        lo = U if t <= 29 / 64 else 1 / 24
        r = sample_a(lo)
        if r is None:
            continue
        j, ps, wt0 = r
        k = sum(1 for p in ps if p <= U)
        wt = abs(k - 1) * wt0
        if wt == 0:
            continue
        tot += wt
        mu0 = ps[0]
        if 7 * t + 8 * eta + 5 * mu0 <= 4:
            continue
        crit += wt
        if 5 * mu0 + 7 * w + max(0.0, 2 * w - 1) <= 4:
            f2 += wt
        if 6 * mu0 + 7 * w < 4 and 2 * w < 1 + mu0:
            m += wt
        key = min(int(mu0 * 50), 12)
        hist[key] = hist.get(key, 0.0) + wt
    print('critical share of the beyond-1/2 segment of I1 and I2:', round(crit / tot, 3))
    print('  inside it, covered by F2:', round(f2 / crit, 3))
    print('  inside it, covered by Maynard 12.2 with Q2 = 1:', round(m / crit, 4))
    print('critical mass by least left prime exponent:')
    for key in sorted(hist):
        lo_b, hi_b = key / 50, (key + 1) / 50
        print('  [{:.2f}, {:.2f}): {:5.1f} percent'.format(lo_b, hi_b, 100 * hist[key] / crit))


run(1500000)
