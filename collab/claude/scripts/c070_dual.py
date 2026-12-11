# Claude 070: the dual D route (Dd) and the hard core of the L residual.
# Section 1. Numerical check of the per-modulus count behind Dd:
#   N(d) = sum over g, f with g f = c (mod d) of w(g/G) w(f/F), against the main term
#   (1/phi(d)) sum over (g f, d) = 1 of w(g/G) w(f/F).  Weil predicts |N - main| << d^(1/2 + eps) + (G + F)/d.
# Section 2. Which configurations of the 068 residual Dd reaches when b = m g (m of size A^mu), and the
#   lam_max range of what is left (the hard core).  Exponents of A, exact fractions, same grid as c069 section 3.
# Section 3. Mass of the residual and of the hard core (vectorized, model measure of 070 section 2.1).
# Section 4. Vectorized routes against the exact route list.
# Section 5. Shape of the hard core, weighted 10/50/90 quantiles.
# No ASCII double quotes and no percent signs in this file.  Runtime about twenty seconds.
import math
from fractions import Fraction as F


def md(x, q):
    return divmod(x, q)[1]


def bump(u):
    if u <= 1 or u >= 2:
        return 0.0
    v = 2 * u - 3
    return math.exp(-1 / (1 - v * v))


def phi(d):
    out = d
    n = d
    p = 2
    while p * p <= n:
        if md(n, p) == 0:
            while md(n, p) == 0:
                n = n // p
            out = out // p * (p - 1)
        p += 1
    if n > 1:
        out = out // n * (n - 1)
    return out


def section1():
    print('Section 1: g f = c (mod d) with smooth weights, G = F = d^(9/10)')
    print('   d        main         error      error/sqrt(d)   trivial G')
    for d in [30011, 30030, 65536, 99991, 100000, 196883, 223092]:
        G = d ** 0.9
        Fs = G
        c = md(7919 * 104729 + 1, d)
        while math.gcd(c, d) != 1:
            c += 1
        gs = [g for g in range(int(G), int(2 * G) + 1) if math.gcd(g, d) == 1]
        wf_all = 0.0
        for f in range(int(Fs), int(2 * Fs) + 1):
            if math.gcd(f, d) == 1:
                wf_all += bump(f / Fs)
        wg_all = sum(bump(g / G) for g in gs)
        main = wg_all * wf_all / phi(d)
        cnt = 0.0
        for g in gs:
            wg = bump(g / G)
            if wg == 0.0:
                continue
            f0 = md(c * pow(g, -1, d), d)
            k0 = -((f0 - int(Fs)) // d)
            f = f0 + k0 * d
            while f <= 2 * Fs:
                cnt += wg * bump(f / Fs)
                f += d
        err = cnt - main
        print('   {:<8d} {:<12.1f} {:<10.2f} {:<15.3f} {:.0f}'.format(d, main, err, abs(err) / d ** 0.5, G))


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


def covered068(t, e1, alphas, lams, muR):
    # the route list of c068_typeii.py with D, T2, O1p on (same as c069 section 3)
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


def dd_ok(t, e1, lams, mu):
    # dual D: free smooth left piece z, Poisson in g (size t - mu) and f (size 1 - t - e1);
    # condition (3/2)(1 - z) < (t - mu) + (1 - t - e1), or one of g, f longer than the modulus 1 - z
    lg = t - mu
    lf = 1 - t - e1
    for z in lams:
        if F(3, 2) * (1 - z) < lg + lf or lg > 1 - z or lf > 1 - z:
            return True
    return False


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


def floor_alpha(t):
    return F(1, 16) if t <= F(29, 64) else F(1, 24)


def section2():
    G = F(1, 80)
    print('Section 2: the 068 residual (a prime, r smooth pieces), and what the dual D reaches for b = m g')
    print('   columns: residual / total | Dd at mu = 0 | Dd for every mu <= t/8 | hard core lam_max range')
    for (t, e1) in [(F(11, 25), F(1, 16)), (F(9, 20), F(1, 16)), (F(23, 50), F(1, 16)), (F(15, 32), F(3, 64))]:
        fa = floor_alpha(t)
        for r in (3, 4):
            tot = 0
            res = []
            for al in grid(fa + G / 2, F(1, 4), G):
                for lams in parts(1 - al, r, 1 - al, G):
                    tot += 1
                    if not covered068(t, e1, [al], lams, NU):
                        res.append((al, lams))
            c0 = sum(1 for (al, lams) in res if dd_ok(t, e1, lams, F(0)))
            c8 = sum(1 for (al, lams) in res if dd_ok(t, e1, lams, t / 8))
            core = [max(lams) for (al, lams) in res if not dd_ok(t, e1, lams, F(0))]
            rng = '[{:.4f}, {:.4f}]'.format(float(min(core)), float(max(core))) if core else 'empty'
            print('   t = {:.4f}, eta1 = {:.4f}, r = {}: {}/{} | {} | {} | {}'.format(
                float(t), float(e1), r, len(res), tot, c0, c8, rng))


# Section 3. Mass (vectorized port of the route list; same measure as the F6 scratch run of 069 section 7):
#   t uniform on (7/16, 15/32); a = k primes with density prod d alpha / alpha on (1/24, 1/4), floors 1/16 on I_1
#   (t <= 29/64) and 1/24 on I_2, total at most 1/4, weight |k(a) - 1| with k(a) = number of prime factors <= 1/16
#   (184 (3)); eta1 uniform on the critical interval from max(1/2 - t, (4 - 7t - 5 alpha_min)/8) to 1/16,
#   with eta1 >= 257/512 - t in addition when k >= 3;
#   p = r smooth pieces, uniform on the simplex, extra weight (1 - sum alpha)^r.
import itertools
import numpy as np

NUf = 0.001
_SUB = {}


def smat(n):
    if n not in _SUB:
        _SUB[n] = np.array(list(itertools.product([0.0, 1.0], repeat=n)))
    return _SUB[n]


def vsub(atoms):
    return atoms @ smat(atoms.shape[1]).T


def route_vec(t, e1, al, lams, muR):
    k = al.shape[1]
    r = lams.shape[1]
    atoms = np.concatenate([al, lams], axis=1)
    sums = vsub(atoms)
    w = t + e1
    mm = (4 - 7 * t - 8 * e1) / 5
    cov = np.any((sums >= NUf) & (sums <= mm[:, None]), axis=1)
    top = lams.max(axis=1)
    cov |= (top >= w) | (top >= 0.5)
    if r >= 2:
        ls = -np.sort(-lams, axis=1)
        cov |= ls[:, 0] + ls[:, 1] > 1.5 * w
    for i in range(r):
        lam = lams[:, i]
        keep = [j for j in range(k + r) if j != k + i]
        so = vsub(atoms[:, keep])
        lo = np.maximum(np.maximum(4 + 5 * muR - 8 * lam, (1 - lam) / 2), muR)
        cov |= (lo < lam) & np.any((so > lo[:, None]) & (so < lam[:, None]), axis=1)
    cov |= np.any((lams > t[:, None]) & ((2.5 * t + 3 * e1)[:, None] < 1 + lams), axis=1)
    hi = np.minimum(np.minimum(2 - 6 * w + 3.5 * t, 1 - 2 * w + 1.5 * t), 1 - t)
    cov |= np.any((sums > t[:, None]) & (sums < hi[:, None]), axis=1)
    return cov


def sample(rng, N, k, r):
    t = rng.uniform(7 / 16, 15 / 32, N)
    al = np.sort(np.exp(rng.uniform(np.log(1 / 24), np.log(1 / 4), (N, k))), axis=1)
    floor = np.where(t <= 29 / 64, 1 / 16, 1 / 24)
    wt = ((al[:, 0] > floor) & (al.sum(axis=1) <= 0.25)) * np.abs((al <= 1 / 16).sum(axis=1) - 1)
    lo = np.maximum(0.5 - t, (4 - 7 * t - 5 * al[:, 0]) / 8)
    if k >= 3:
        lo = np.maximum(lo, 257 / 512 - t)
    length = np.clip(1 / 16 - lo, 0, None)
    wt = wt * length
    e1 = lo + rng.uniform(0, 1, N) * length
    rest = 1 - al.sum(axis=1)
    g = rng.exponential(size=(N, r))
    lams = -np.sort(-(g / g.sum(axis=1, keepdims=True) * rest[:, None]), axis=1)
    wt = wt * rest ** r
    return t, e1, al, lams, wt


def section3():
    rng = np.random.default_rng(20261211)
    N = 120000
    print('Section 3: residual share of the 068 routes, and the part no dual D reaches (hard core)')
    print('   k r | residual share | core share of residual, mu = 0 | same, every mu <= t/8')
    for k in (1, 2):
        for r in (2, 3, 4, 5, 6):
            t, e1, al, lams, wt = sample(rng, N, k, r)
            live = wt > 0
            cov = np.ones(N, dtype=bool)
            idx = np.nonzero(live)[0]
            cov[idx] = route_vec(t[idx], e1[idx], al[idx], lams[idx], np.full(len(idx), NUf))
            res = (~cov) & live
            top = lams.max(axis=1)
            c0 = res & (top <= (1 + 2 * e1) / 3)
            c8 = res & (top <= (1 + 2 * e1 + t / 4) / 3)
            R = (wt * res).sum()
            print('   {} {} | {:.4f} | {:.3f} | {:.3f}'.format(k, r, R / wt.sum(), (wt * c0).sum() / R, (wt * c8).sum() / R))


def section4():
    rng = np.random.default_rng(5)
    bad = 0
    tot = 0
    for (k, r) in [(1, 2), (1, 3), (1, 4), (2, 3)]:
        n = 300
        t = rng.uniform(7 / 16, 15 / 32, n)
        e1 = rng.uniform(1 / 32, 1 / 16, n)
        al = rng.uniform(1 / 16, 1 / 8, (n, k))
        rest = 1 - al.sum(axis=1)
        g = rng.exponential(size=(n, r))
        lams = g / g.sum(axis=1, keepdims=True) * rest[:, None]
        cov = route_vec(t, e1, al, lams, np.full(n, NUf))
        for i in range(n):
            ex = covered068(F(float(t[i])), F(float(e1[i])), [F(float(x)) for x in al[i]],
                            [F(float(x)) for x in lams[i]], NU)
            tot += 1
            bad += int(ex != bool(cov[i]))
    print('Section 4: vectorized routes against the exact route list: {} mismatches of {}'.format(bad, tot))



def wq(x, w, qs):
    o = np.argsort(x)
    c = np.cumsum(w[o])
    c = c / c[-1]
    return [float(x[o][np.searchsorted(c, q)]) for q in qs]


def section5():
    # shape of the hard core (residual of 068 with lam_max <= (1 + 2 eta1)/3), weighted 10/50/90 quantiles;
    # dT2 = t - s_star on the thin part (s_star = largest sub-sum <= 1/2), dDd = 1/2 + eta1 - 3 lam_max / 2
    rng = np.random.default_rng(11)
    N = 120000
    print('Section 5: shape of the hard core, weighted 10/50/90 quantiles')
    for (k, r) in [(1, 3), (1, 4), (2, 3)]:
        t, e1, al, lams, wt = sample(rng, N, k, r)
        live = wt > 0
        idx = np.nonzero(live)[0]
        cov = np.ones(N, dtype=bool)
        cov[idx] = route_vec(t[idx], e1[idx], al[idx], lams[idx], np.full(len(idx), NUf))
        top = lams.max(axis=1)
        core = (~cov) & live & (top <= (1 + 2 * e1) / 3)
        atoms = np.concatenate([al, lams], axis=1)[core]
        ss = vsub(atoms)
        sstar = np.where(ss <= 0.5, ss, -1).max(axis=1)
        w = wt[core]
        tc = t[core]
        thin = sstar <= tc
        f = lambda v: '/'.join('{:.3f}'.format(x) for x in v)
        print('   k = {}, r = {}: thin share {:.3f}; t {}; eta1 {}; lam_max {}; t - s_star (thin) {}; Dd shortfall {}'.format(
            k, r, (w * thin).sum() / w.sum(), f(wq(tc, w, [.1, .5, .9])), f(wq(e1[core], w, [.1, .5, .9])),
            f(wq(top[core], w, [.1, .5, .9])), f(wq((tc - sstar)[thin], w[thin], [.1, .5, .9])),
            f(wq(0.5 + e1[core] - 1.5 * top[core], w, [.1, .5, .9]))))


if __name__ == '__main__':
    section1()
    print()
    section2()
    print()
    section3()
    print()
    section4()
    print()
    section5()
