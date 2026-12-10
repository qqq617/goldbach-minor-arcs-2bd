# Claude 067: what is left on the segment L after splitting the left prime p (G-C6).
# Exponents of A throughout.  Right side on L: prime b = A^t, e = A^eta1 (F_b < e <= U), quotient k_c = c/e.
# Left side: n = a * (Heath-Brown piece of Lambda(p)), a squarefree with prime factors of sizes alpha_i
# (all > 1/16 on I_1 and > 1/24 on I_2, by 183), and the piece of p made of smooth variables lambda_i
# (Moebius parts shorter than A^nu are lumped away; if they reach A^nu they already give a short factor).
# Routes for one (left piece, right row) pair, margins eta -> 0:
#   short: some sub-product of left atoms lies in [nu, mu_max], mu_max = (4 - 7t - 8 eta1)/5   (182 / Fouvry C.2, R = b)
#   O1   : some smooth lambda_i >= t + eta1 (lattice-point count against the right modulus b e)
#   BV   : some smooth lambda_i >= 1/2 (it becomes the quotient on the left, left modulus <= sqrt(A), 052 (2))
#   O2   : some smooth lambda_i is the quotient on the left and a sub-product R of the other left atoms satisfies
#          max(4 + 5 muR - 8 lambda_i, (1 - lambda_i)/2, muR) < R < lambda_i   (quotient form of the window, 066)
#   D    : two smooth pieces with lambda_i + lambda_j > (3/2) w, w = t + eta1 (Poisson in one, Weil for the
#          incomplete Kloosterman sum in the other; error q^(1/2 + eps) per modulus and per value of the rest)
# A configuration is residual when no route applies.  Shares below use the uniform measure on a grid of
# configurations; they only indicate where the residual sits, the Heath-Brown pieces carry signs.
from fractions import Fraction as F

NU = F(1, 1000)


def mu_max(t, e1):
    return (4 - 7 * t - 8 * e1) / 5


def subsums(xs):
    out = {F(0)}
    for x in xs:
        out = out | {s + x for s in out}
    return out


def route(t, e1, alphas, lams, muR, useD=False):
    mm = mu_max(t, e1)
    atoms = list(alphas) + list(lams)
    for s in subsums(atoms):
        if NU <= s <= mm:
            return 'short'
    top = max(lams)
    if top >= t + e1:
        return 'O1'
    if top >= F(1, 2):
        return 'BV'
    if useD and len(lams) >= 2:
        two = sorted(lams)[-2:]
        if two[0] + two[1] > F(3, 2) * (t + e1):
            return 'D'
    for i in range(len(lams)):
        lam = lams[i]
        others = list(alphas) + [lams[j] for j in range(len(lams)) if j != i]
        lo = max(4 + 5 * muR - 8 * lam, (1 - lam) / 2, muR)
        if lo < lam:
            for s in subsums(others):
                if lo < s < lam:
                    return 'O2'
    return None


def floor_alpha(t):
    return F(1, 16) if t <= F(29, 64) else F(1, 24)


SAMPLES = [(F(11, 25), F(1, 16)), (F(9, 20), F(1, 16)), (F(23, 50), F(1, 16)),
           (F(93, 200), F(1, 16)), (F(23, 50), F(3, 64)), (F(9, 20), F(3, 50))]

print('1. G-C6 on L: with a short left factor of size A^nu the window holds for R = b on all of L')
print('   7t + 8 eta1 <= 7 (15/32) + 8 (1/16) = {} < 4; mu_max(t, eta1) = (4 - 7t - 8 eta1)/5 at the samples:'.format(
    7 * F(15, 32) + F(1, 2)))
for (t, e1) in SAMPLES:
    print('   t = {:.4f}, eta1 = {:.4f}: mu_max = {:.4f}; a row is L-critical exactly when P^-(a) > A^mu_max'.format(
        float(t), float(e1), float(mu_max(t, e1))))

print()
print('2. a prime (j = 1), p split into two smooth pieces l1 >= l2 (tau_2 type): residual l1-ranges')
print('   (a = A^alpha, l1 = A^lambda1, l2 = A^(1 - alpha - lambda1); muR = right short factor)')
STEP = F(1, 400)
for (t, e1) in SAMPLES[:4]:
    for (muR, useD) in [(NU, False), (e1, False), (NU, True), (e1, True)]:
        rows = []
        al = floor_alpha(t) + STEP
        while al <= F(1, 4):
            if al > mu_max(t, e1):
                bad = []
                l1 = (1 - al) / 2
                while l1 < 1 - al - mu_max(t, e1):
                    l2 = 1 - al - l1
                    if l2 > mu_max(t, e1) and route(t, e1, [al], [l1, l2], muR, useD) is None:
                        bad.append(l1)
                    l1 += STEP
                if bad:
                    rows.append((al, bad[0], bad[-1]))
            al += 10 * STEP
        tag = ('nu' if muR == NU else 'eta1') + (', with D' if useD else ', without D')
        print('   t = {:.4f}, eta1 = {:.4f}, muR = {}:'.format(float(t), float(e1), tag))
        if not rows:
            print('      no residual tau_2 configuration')
        for (al, b0, b1) in rows:
            print('      alpha = {:.4f}: residual lambda1 in [{:.4f}, {:.4f}]'.format(float(al), float(b0), float(b1)))

print()
print('3. Shares of residual configurations (uniform grid, indicative only):')
print('   entries jr:bad/total, j = number of prime factors of a, r = number of smooth pieces of p;')
print('   muR = nu (e split by Heath-Brown) or eta1 (e kept whole)')
G = F(1, 80)


def grid(lo, hi, step):
    x = lo
    while x <= hi:
        yield x
        x += step


for (t, e1) in SAMPLES:
    fa = floor_alpha(t)
    out = []
    for (muR, useD) in [(NU, False), (e1, False), (NU, True), (e1, True)]:
        for (j, r) in [(1, 2), (1, 3), (2, 2), (2, 3)]:
            tot = 0
            bad = 0
            if j == 1:
                alist = [[al] for al in grid(fa + G / 2, F(1, 4), G)]
            else:
                alist = [[a1, a2] for a1 in grid(fa + G / 2, F(1, 8), G) for a2 in grid(a1, F(1, 4) - a1, G)]
            for alphas in alist:
                rest = 1 - sum(alphas)
                if r == 2:
                    for l1 in grid(rest / 2, rest, G / 2):
                        lams = [l1, rest - l1]
                        if min(lams) <= 0:
                            continue
                        tot += 1
                        bad += route(t, e1, alphas, lams, muR, useD) is None
                else:
                    for l1 in grid(rest / 3, rest, G):
                        for l2 in grid((rest - l1) / 2, min(l1, rest - l1), G):
                            lams = [l1, l2, rest - l1 - l2]
                            if min(lams) <= 0:
                                continue
                            tot += 1
                            bad += route(t, e1, alphas, lams, muR, useD) is None
            out.append('{}{}:{}/{}'.format(j, r, bad, tot))
    print('   t = {:.4f}, eta1 = {:.4f}'.format(float(t), float(e1)))
    print('      without D:  muR=nu   {}  |  muR=eta1  {}'.format(' '.join(out[0:4]), ' '.join(out[4:8])))
    print('      with D:     muR=nu   {}  |  muR=eta1  {}'.format(' '.join(out[8:12]), ' '.join(out[12:16])))

print()
print('4. Shape of the residual (read off from sections 2, 3 and 5):')
print('   every smooth piece of p is below A^((4 + 5 muR)/9), or a long piece exists but no sub-product of the')
print('   other left atoms fits its window; in all cases a has no prime factor <= A^mu_max.')


def parts(rest, r, cap, step):
    # non-increasing r-tuples of positive exponents with sum rest, each <= cap; the first r - 1 on the grid
    if r == 1:
        if 0 < rest <= cap:
            yield (rest,)
        return
    for lam in grid(rest / r, min(cap, rest), step):
        for tail in parts(rest - lam, r - 1, lam, step):
            yield (lam,) + tail


print()
print('5. a prime, p split into r = 2, 3, 4, 5 smooth pieces, with D, muR = nu (grid 1/80):')
print('   entries r: bad/total, and how many residual configurations have every piece of p above A^mu_max')
for (t, e1) in [SAMPLES[0], SAMPLES[2], SAMPLES[4]]:
    fa = floor_alpha(t)
    out = []
    for r in [2, 3, 4, 5]:
        tot = 0
        bad = 0
        big = 0
        for al in grid(fa + G / 2, F(1, 4), G):
            for lams in parts(1 - al, r, 1 - al, G):
                tot += 1
                if route(t, e1, [al], list(lams), NU, True) is None:
                    bad += 1
                    big += min(lams) > mu_max(t, e1)
        out.append('{}: {}/{} ({})'.format(r, bad, tot, big))
    print('   t = {:.4f}, eta1 = {:.4f}:  {}'.format(float(t), float(e1), '   '.join(out)))
