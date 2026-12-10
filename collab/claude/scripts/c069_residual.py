# Claude 069: two small checks behind the note.
# Section 1. Kl_3 over a prime q: its Fourier transform is a Kloosterman sum (Weil suffices),
#   its dilation correlations are exactly -1 - 1/q - 1/q^2 (u != v) by orthogonality alone, additive-shift correlations are of size sqrt q.
# Section 2. Kl_2: twisted dilation correlations are one-variable sums with two poles, at most 2 sqrt q + 2 (Weil).
# Section 3. Geometry of the residual of 068 (a prime, p in r smooth pieces, all 068 routes on):
#   s_star = the largest sub-sum of all left atoms that is at most 1/2.  When numax >= 1/2 the T2 residual
#   is exactly s_star <= t, and the distance t - s_star measures how far the configuration is from the window.
# Exponents of A throughout.  Runtime about 30 seconds.
import cmath
from fractions import Fraction as F


def md(x, q):
    return divmod(x, q)[1]


def kl3_table(q):
    E = [cmath.exp(2j * cmath.pi * k / q) for k in range(q)]
    inv = [0] * q
    for x in range(1, q):
        inv[x] = pow(x, q - 2, q)
    K3 = [0j] * q
    for y1 in range(1, q):
        for y2 in range(1, q):
            s12 = md(y1 * y2, q)
            for x in range(1, q):
                y3 = md(x * inv[s12], q)
                K3[x] += E[md(y1 + y2 + y3, q)]
    return E, inv, [v / q for v in K3]


def section1(q):
    E, inv, K3 = kl3_table(q)

    def S(m, n):
        return sum(E[md(m * y + n * inv[y], q)] for y in range(1, q))
    c = 7
    err = 0.0
    for k in range(1, q):
        ft = sum(K3[md(c * x, q)] * E[md(k * x, q)] for x in range(q))
        err = max(err, abs(ft - (S(1, md(-c * inv[k], q)) - 1 / q)))
    print('Section 1, q =', q)
    print('  max deviation of FT(Kl3) from S(1,-c/k) - 1/q:', '{:.2e}'.format(err))
    for (u, v) in [(1, 1), (1, 2), (3, 5), (7, 11)]:
        cor = sum(K3[md(u * h, q)] * K3[md(v * h, q)].conjugate() for h in range(q))
        print('  dilation correlation u, v =', u, v, ':', round(cor.real, 6), ' (u = v: q - 1 - 1/q - 1/q^2 =', round(q - 1 - 1 / q - 1 / q ** 2, 6), '; u != v: -1 - 1/q - 1/q^2 =', round(-1 - 1 / q - 1 / q ** 2, 6), ')')
    for sh in [1, 2, 5]:
        cor = sum(K3[h] * K3[md(h + sh, q)].conjugate() for h in range(q))
        print('  shift correlation, shift', sh, ': |.| =', round(abs(cor), 4), ' sqrt q =', round(q ** 0.5, 3))


def section2(q):
    E = [cmath.exp(2j * cmath.pi * k / q) for k in range(q)]
    inv = [0] * q
    for x in range(1, q):
        inv[x] = pow(x, q - 2, q)
    K2 = [sum(E[md(y + x * inv[y], q)] for y in range(1, q)) / q ** 0.5 for x in range(q)]
    worst = 0.0
    for (u, v) in [(1, 2), (3, 5), (2, 2)]:
        for j in range(1, q):
            cor = sum(K2[md(u * h, q)] * K2[md(v * h, q)].conjugate() * E[md(j * h, q)] for h in range(q))
            worst = max(worst, abs(cor))
    print('Section 2, q =', q, ': max twisted dilation correlation of Kl2', round(worst, 4), ' 2 sqrt q + 2 =', round(2 * q ** 0.5 + 2, 4))


NU = F(1, 1000)


def mu_max(t, e1):
    return (4 - 7 * t - 8 * e1) / 5


def numax(t, e1):
    w = t + e1
    return min(2 - 6 * w + F(7, 2) * t, 1 - 2 * w + F(3, 2) * t, 1 - t)


def subsums(xs):
    out = {F(0)}
    for x in xs:
        out = out | {s + x for s in out}
    return out


def covered(t, e1, alphas, lams, muR):
    # the route list of c068_typeii.py with useD, useT2, useO1p all on
    mm = mu_max(t, e1)
    sums = subsums(list(alphas) + list(lams))
    if any(NU <= s <= mm for s in sums):
        return True
    top = max(lams)
    if top >= t + e1 or top >= F(1, 2):
        return True
    if len(lams) >= 2:
        two = sorted(lams)[-2:]
        if two[0] + two[1] > F(3, 2) * (t + e1):
            return True
    for i in range(len(lams)):
        lam = lams[i]
        others = list(alphas) + [lams[j] for j in range(len(lams)) if j != i]
        lo = max(4 + 5 * muR - 8 * lam, (1 - lam) / 2, muR)
        if lo < lam and any(lo < s < lam for s in subsums(others)):
            return True
    if any(t < lam and F(5, 2) * t + 3 * e1 < 1 + lam for lam in lams):
        return True
    hi = numax(t, e1)
    return any(t < s < hi for s in sums)


def grid(lo, hi, step):
    x = lo
    while x <= hi:
        yield x
        x += step


def parts(rest, r, cap, step):
    if r == 1:
        if 0 < rest <= cap:
            yield (rest,)
        return
    for lam in grid(rest / r, min(cap, rest), step):
        for tail in parts(rest - lam, r - 1, lam, step):
            yield (lam,) + tail


def section3():
    STEP = F(1, 80)
    print('Section 3: residual geometry, a prime, alpha step 1/320, piece step 1/80')
    for (t, e1) in [(F(11, 25), F(1, 16)), (F(9, 20), F(1, 16)), (F(23, 50), F(1, 16)), (F(15, 32), F(3, 64))]:
        mm = mu_max(t, e1)
        hi = numax(t, e1)
        floor_a = F(1, 16) if t <= F(29, 64) else F(1, 24)
        print(' (t, eta1) =', float(t), float(e1), ' mu_max', round(float(mm), 4), ' numax', round(float(hi), 4))
        for r in (3, 4):
            gaps = []
            al = floor_a + STEP / 4
            while al <= F(1, 4):
                for lams in parts(1 - al, r, 1 - al, STEP):
                    if min(lams) <= mm:
                        continue
                    if not covered(t, e1, [al], list(lams), e1):
                        ss = subsums([al] + list(lams))
                        sstar = max(s for s in ss if s <= F(1, 2))
                        gaps.append(float(t - sstar))
                al += STEP / 4
            gaps.sort()
            n = len(gaps)
            if n == 0:
                print('   r', r, ': no residual')
                continue
            within = [sum(1 for g in gaps if g <= d) for d in (0.005, 0.01, 0.02, 0.04)]
            mid = sum(1 for g in gaps if g < 0)
            print('   r', r, ': residual', n, ' t - s_star min/median/max', round(gaps[0], 4), round(gaps[n // 2], 4), round(gaps[-1], 4))
            print('        at most 0.005, 0.01, 0.02, 0.04 below t:', within, ' with s_star above t (middle hole):', mid)


section1(61)
section2(61)
section3()
