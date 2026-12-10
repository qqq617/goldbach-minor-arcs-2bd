# Claude 068: the Weil-only Type II window with the rigid factorization r = b, q = e (Polymath8a Thm 5.8(iv)),
# the Type I route O1' (smooth piece longer than b), and the residual on the segment L after adding both.
# Exponents of A throughout; x = A.  Right side on L: prime b = A^t, e = A^eta1, w = t + eta1.
# Type II (r = b e_s outside the Cauchy-Schwarz, q = rough part of e inside), beta = a sub-product of left atoms
# of size A^nu with the Siegel-Walfisz property, alpha = the rest.  Conditions, rho = t:
#   (a) 5 rho / 2 + 6 (w - rho) < 2 - nu      (Weil term R^(5/2) Q^6 < M^2 N)
#   (b) rho + 4 (w - rho) < 2 - 2 nu          (R Q^4 < M^2)
#   (c) rho < 1 - nu                          (R < M)
#   (d) rho < nu                              (diagonal: r just below the beta length)
#   (e) rho < 1/2                             (Bombieri-Vinogradov for the outer modulus r)
# so nu lies in (t, numax) with numax = min(2 - 5t/2 - 6 eta1, 1 - t/2 - 2 eta1, 1 - t).
# O1' (Fouvry-Iwaniec Type I, Cauchy-Schwarz over (b, m), Poisson in the smooth piece): a smooth piece
# lambda with t < lambda and 5t/2 + 3 eta1 < 1 + lambda.
# Other routes as in c067_residual.py: short, O1, BV, D, O2.
from fractions import Fraction as F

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


def route(t, e1, alphas, lams, muR, useD=True, useT2=False, useO1p=False):
    mm = mu_max(t, e1)
    atoms = list(alphas) + list(lams)
    sums = subsums(atoms)
    for s in sums:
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
    if useO1p:
        for lam in lams:
            if t < lam and F(5, 2) * t + 3 * e1 < 1 + lam:
                return 'O1p'
    if useT2:
        hi = numax(t, e1)
        for s in sums:
            if t < s < hi:
                return 'T2'
    return None


def floor_alpha(t):
    return F(1, 16) if t <= F(29, 64) else F(1, 24)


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


SAMPLES = [(F(11, 25), F(1, 16)), (F(9, 20), F(1, 16)), (F(23, 50), F(1, 16)),
           (F(93, 200), F(1, 16)), (F(23, 50), F(3, 64)), (F(9, 20), F(3, 50))]

print('1. Type II window (t, numax) with r = b, q = e, and the feasibility bound t < (4/5 - 12 eta1/5)/(7/5):')
for (t, e1) in SAMPLES + [(F(15, 32), F(1, 16)), (F(15, 32), F(3, 64)), (F(15, 32), F(1, 32))]:
    hi = numax(t, e1)
    tag = 'window ({:.4f}, {:.4f})'.format(float(t), float(hi)) if hi > t else 'empty'
    print('   t = {:.4f}, eta1 = {:.4f}, w = {:.4f}: {}; t-bound {:.4f}'.format(
        float(t), float(e1), float(t + e1), tag, float((F(4, 5) - F(12, 5) * e1) / F(7, 5))))
print('   which of (a), (b), (c) sets numax at the samples:')
for (t, e1) in SAMPLES:
    w = t + e1
    a = 2 - 6 * w + F(7, 2) * t
    b = 1 - 2 * w + F(3, 2) * t
    c = 1 - t
    m = min(a, b, c)
    print('   t = {:.4f}, eta1 = {:.4f}: {}'.format(float(t), float(e1), 'a' if m == a else ('b' if m == b else 'c')))
    assert b > m or b == m and a == b

print()
print('2. a prime (j = 1), p split into two smooth pieces l1 >= l2: residual l1-ranges, muR = eta1, with D')
STEP = F(1, 400)
for (t, e1) in SAMPLES[:4]:
    for (useT2, useO1p) in [(False, False), (True, True)]:
        rows = []
        al = floor_alpha(t) + STEP
        while al <= F(1, 4):
            if al > mu_max(t, e1):
                bad = []
                l1 = (1 - al) / 2
                while l1 < 1 - al - mu_max(t, e1):
                    l2 = 1 - al - l1
                    if l2 > mu_max(t, e1) and route(t, e1, [al], [l1, l2], e1, True, useT2, useO1p) is None:
                        bad.append(l1)
                    l1 += STEP
                if bad:
                    rows.append((al, bad[0], bad[-1]))
            al += 10 * STEP
        tag = 'with T2 and O1p' if useT2 else 'routes of 067'
        print('   t = {:.4f}, eta1 = {:.4f}, {}:'.format(float(t), float(e1), tag))
        if not rows:
            print('      no residual tau_2 configuration')
        for (al, b0, b1) in rows:
            print('      alpha = {:.4f}: residual lambda1 in [{:.4f}, {:.4f}]'.format(float(al), float(b0), float(b1)))

print()
print('3. a prime, p split into r = 2, 3, 4, 5 smooth pieces, muR = nu, with D (grid 1/80):')
print('   entries r: bad/total for the routes of 067, then with T2 and O1p added')
G = F(1, 80)
for (t, e1) in [SAMPLES[0], SAMPLES[1], SAMPLES[2], SAMPLES[4], SAMPLES[5]]:
    fa = floor_alpha(t)
    old = []
    new = []
    for r in [2, 3, 4, 5]:
        tot = 0
        b0 = 0
        b1 = 0
        for al in grid(fa + G / 2, F(1, 4), G):
            for lams in parts(1 - al, r, 1 - al, G):
                tot += 1
                if route(t, e1, [al], list(lams), NU, True) is None:
                    b0 += 1
                    if route(t, e1, [al], list(lams), NU, True, True, True) is None:
                        b1 += 1
        old.append('{}: {}/{}'.format(r, b0, tot))
        new.append('{}: {}/{}'.format(r, b1, tot))
    print('   t = {:.4f}, eta1 = {:.4f}'.format(float(t), float(e1)))
    print('      067 routes:     {}'.format('   '.join(old)))
    print('      plus T2, O1p:   {}'.format('   '.join(new)))

print()
print('4. a with two prime factors (j = 2), p split into r = 2, 3 smooth pieces, muR = nu, with D (grid 1/80):')
for (t, e1) in [SAMPLES[0], SAMPLES[2], SAMPLES[4]]:
    fa = floor_alpha(t)
    out = []
    for r in [2, 3]:
        tot = 0
        b0 = 0
        b1 = 0
        for a1 in grid(fa + G / 2, F(1, 8), G):
            for a2 in grid(a1, F(1, 4) - a1, G):
                for lams in parts(1 - a1 - a2, r, 1 - a1 - a2, G):
                    tot += 1
                    if route(t, e1, [a1, a2], list(lams), NU, True) is None:
                        b0 += 1
                        if route(t, e1, [a1, a2], list(lams), NU, True, True, True) is None:
                            b1 += 1
        out.append('{}: {} -> {} of {}'.format(r, b0, b1, tot))
    print('   t = {:.4f}, eta1 = {:.4f}:  {}'.format(float(t), float(e1), '   '.join(out)))

print()
print('5. Examples of residual configurations left after T2 and O1p (a prime, r = 3), t = 0.44, eta1 = 1/16:')
(t, e1) = SAMPLES[0]
shown = 0
for al in grid(floor_alpha(t) + G / 2, F(1, 4), G):
    for lams in parts(1 - al, 3, 1 - al, G):
        if route(t, e1, [al], list(lams), NU, True, True, True) is None and shown < 12:
            print('   alpha = {:.4f}, lambdas = {}'.format(float(al), ', '.join('{:.4f}'.format(float(x)) for x in lams)))
            shown += 1

print()
print('6. Where the residual sits after T2 and O1p: a prime, r = 3 and 4, muR = nu, with D (grid 1/80).')
print('   For each (t, eta1): residual count, the alpha range, and the range of the smallest and largest pieces.')
for (t, e1) in [SAMPLES[0], SAMPLES[1], (F(91, 200), F(1, 16)), SAMPLES[2],
                (F(15, 32), F(1, 20)), (F(15, 32), F(3, 64)), (F(15, 32), F(1, 25))]:
    fa = floor_alpha(t)
    for r in [3, 4]:
        tot = 0
        res = []
        for al in grid(fa + G / 2, F(1, 4), G):
            for lams in parts(1 - al, r, 1 - al, G):
                tot += 1
                if route(t, e1, [al], list(lams), NU, True, True, True) is None:
                    res.append((al, lams))
        if res:
            als = [x[0] for x in res]
            lo = [min(x[1]) for x in res]
            hi = [max(x[1]) for x in res]
            print('   t = {:.4f}, eta1 = {:.4f}, r = {}: {}/{}; alpha in [{:.4f}, {:.4f}]; smallest piece in [{:.4f}, {:.4f}];'
                  ' largest piece in [{:.4f}, {:.4f}]'.format(float(t), float(e1), r, len(res), tot, float(min(als)),
                                                             float(max(als)), float(min(lo)), float(max(lo)),
                                                             float(min(hi)), float(max(hi))))
        else:
            print('   t = {:.4f}, eta1 = {:.4f}, r = {}: 0/{}'.format(float(t), float(e1), r, tot))

print()
print('7. The corner of L where T2 with rho = t is empty, and moving part of e into the outer modulus.')
# On L the pair (t, eta1) runs over the triangle 7/16 < t <= 15/32, 1/2 - t < eta1 <= 1/16.
# T2 with rho = t needs 7t/2 + 6 eta1 < 2; the rest is the corner triangle below.
t_star = (2 - 6 * F(1, 16)) / F(7, 2)
e_star = (2 - F(7, 2) * F(15, 32)) / 6
frac = (F(15, 32) - t_star) * (F(1, 16) - e_star) / (F(1, 32) * F(1, 32))
print('   corner: 7t/2 + 6 eta1 >= 2, vertices (t, eta1) = ({}, 1/16), (15/32, {}), (15/32, 1/16); area share {} = {:.4f}'.format(
    t_star, e_star, frac, float(frac)))
assert t_star == F(13, 28) and e_star == F(23, 384) and frac == F(1, 84)


def split_interval(t, e1, sums):
    # Largest open interval (lo, hi) for sigma = rho - t, the exponent of the divisor e_s of e put into the outer
    # modulus r = b e_s; q = e / e_s stays inside.  Conditions (a)-(e) with general rho and R Q^2 < x.
    w = t + e1
    best = None
    for s in sums:
        lo = max(F(0), (s - 2 + 6 * w) / F(7, 2) - t, (s - 1 + 2 * w) / F(3, 2) - t, 2 * w - 1 - t)
        hi = min(e1, s - t, 1 - s - t, F(1, 2) - t)
        if lo < hi and (best is None or hi - lo > best[1] - best[0]):
            best = (lo, hi)
    return best


print('   Residual after T2 (rho = t) and O1p, a prime, r = 3 and 4, grid 1/80: how many configurations admit some')
print('   sigma-interval, the smallest such lower end lo, the largest lo, and the narrowest interval width.')
for (t, e1) in [SAMPLES[0], SAMPLES[1], SAMPLES[2], (F(15, 32), F(1, 20)), (F(15, 32), F(3, 64)),
                (F(15, 32), F(1, 16))]:
    fa = floor_alpha(t)
    for r in [3, 4]:
        res = 0
        ok = 0
        los = []
        widths = []
        for al in grid(fa + G / 2, F(1, 4), G):
            for lams in parts(1 - al, r, 1 - al, G):
                if route(t, e1, [al], list(lams), NU, True, True, True) is None:
                    res += 1
                    iv = split_interval(t, e1, subsums([al] + list(lams)))
                    if iv is not None:
                        ok += 1
                        los.append(iv[0])
                        widths.append(iv[1] - iv[0])
        if ok:
            print('   t = {:.4f}, eta1 = {:.4f}, r = {}: {} of {} residual admit a split; lo in [{:.4f}, {:.4f}];'
                  ' narrowest width {:.4f}'.format(float(t), float(e1), r, ok, res, float(min(los)), float(max(los)),
                                                    float(min(widths))))
        else:
            print('   t = {:.4f}, eta1 = {:.4f}, r = {}: {} of {} residual admit a split'.format(
                float(t), float(e1), r, ok, res))

print()
print('8. Variant T2-I: the Type I arrangement of Polymath 5.5 (only q2 duplicated) with the Weil bound in place of')
print('   q-van der Corput.  Conditions: (a1) R^(5/2) Q^(11/2) < M^2 N, (b) as before, (c1) R Q < M, (d), (e).')
print('   In exponents with rho = t: nu in (t, min(2 - 5.5 w + 3 t, 1 - 2 w + 1.5 t, 1 - w)).')


def numax_I(t, e1):
    w = t + e1
    return min(2 - F(11, 2) * w + 3 * t, 1 - 2 * w + F(3, 2) * t, 1 - w)


for (t, e1) in SAMPLES + [(F(15, 32), F(1, 16)), (F(15, 32), F(1, 20)), (F(15, 32), F(3, 64)), (F(29, 64), F(1, 16))]:
    a2 = numax(t, e1)
    a1 = numax_I(t, e1)
    s2 = '({:.4f}, {:.4f})'.format(float(t), float(a2)) if a2 > t else 'empty'
    s1 = '({:.4f}, {:.4f})'.format(float(t), float(a1)) if a1 > t else 'empty'
    print('   t = {:.4f}, eta1 = {:.4f}: T2 {}   T2-I {}'.format(float(t), float(e1), s2, s1))
# On L (t <= 15/32, eta1 <= 1/16) the T2-I window is nonempty exactly when 2t + eta1 < 1 and 7t/2 + 11 eta1/2 < 2;
# the second holds on all of L, the first fails only at the vertex (15/32, 1/16).
assert F(7, 2) * F(15, 32) + F(11, 2) * F(1, 16) < 2
print('   Residual counts (a prime, r = 3 and 4, grid 1/80) with T2 and O1p, then also T2-I:')


def route_I(t, e1, alphas, lams):
    if route(t, e1, alphas, lams, NU, True, True, True) is not None:
        return 'old'
    hi = numax_I(t, e1)
    for s in subsums(list(alphas) + list(lams)):
        if t < s < hi:
            return 'T2-I'
    return None


for (t, e1) in [SAMPLES[2], SAMPLES[3], (F(15, 32), F(1, 20))]:
    fa = floor_alpha(t)
    out = []
    for r in [3, 4]:
        tot = 0
        b1 = 0
        b2 = 0
        for al in grid(fa + G / 2, F(1, 4), G):
            for lams in parts(1 - al, r, 1 - al, G):
                tot += 1
                v = route_I(t, e1, [al], list(lams))
                if v != 'old':
                    b1 += 1
                    if v is None:
                        b2 += 1
        out.append('{}: {} -> {} of {}'.format(r, b1, b2, tot))
    print('   t = {:.4f}, eta1 = {:.4f}:  {}'.format(float(t), float(e1), '   '.join(out)))
