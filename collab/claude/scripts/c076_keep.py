#!/usr/bin/env python3
# claude 076: near misses of the H_4 and V_6 cores, and the keep-class second square.
# Draft computation (Monte Carlo), not a proof.  Run from this directory:
#   python3 -B c076_keep.py h4 SEED N     H_4 core from N samples: slack and keep-class coverage
#   python3 -B c076_keep.py v6 SEED N     V_6 sliver: coverage by criteria A/B/C, slack, keep-class
# Exponents are log_A.  Criteria A, B, C are those of claude 075 sec 3 (c075_h4core.py).
import itertools, random, sys
import c075_h4core as H

M = 1e-4
TH = 7 / 64
INF = 9.0


# ---------- V_6 sliver of codex 329 (1) and (3) ----------
def which6(ex, pi, eta, maxk=5):
    n = len(ex)
    for k in range(2, maxk + 1):
        for U in itertools.combinations(range(n), k):
            n1 = sum(ex[i] for i in U)
            for s in U:
                for xi in (0.0, eta):
                    if H.critA(n1, ex[s], pi, eta, xi):
                        return 'A'
                    if k <= 3 and H.critB(n1, ex[s], pi, eta, xi):
                        return 'B'
                if H.critC(n1, ex[s], pi, eta):
                    return 'C'
    return None


def sample6(rng):
    # five small primes near (1-w)/5 and one prime w; q sampled directly
    while True:
        w = rng.uniform(.2495, .27118)
        d = [rng.uniform(-.008, .008) for _ in range(5)]
        m = sum(d) / 5
        s = sorted((1 - w) / 5 + v - m for v in d)
        if s[0] < .1336 or s[-1] > .189:
            continue
        x, y, z, t, u = s
        q = rng.uniform(.5495, .5625)
        pi = rng.uniform(max(111 / 256, q - .0625), .5)
        eta = q - pi
        nu = x + y + w
        if not (t + u + w <= q + .00021 and nu >= .52 and 3 * nu >= q + 1.0079
                and w >= q / 2 - .0626):
            continue
        if not (w > .2495 and (w > .265 or 2.6 * w + 2 * pi - eta > 1.5993)):
            continue
        return [x, y, z, t, u, w], pi, eta


# ---------- minimal relaxation (claude 076 sec 3) ----------
def groups(n1, sig, pi, eta, xi):
    q = pi + eta
    f = n1 - pi - xi
    rho = eta - xi
    if f < M:
        return []
    out = []
    for tau in (sig, sig + rho):
        out.append(('A', 2 * f + n1 + q + rho - 1 - tau,
                    n1 + rho + 1.5 * tau - 1 + H.sp(tau), 1.5 * (n1 + rho) - 1))
    h = 2 * q + f - 1
    v0 = q + f
    out.append(('B', max(2 * f + h - sig, f + h - sig),
                max(v0 + 1.5 * sig - 1 + TH + f + h / 2 - sig, H.S301(v0, sig, q)),
                max(1.5 * v0 - 1, 2 * h - q)))
    return out


def needs(ex, pi, eta, maxk):
    n = len(ex)
    ds = dd = du = INF
    for k in range(2, min(maxk, n - 1) + 1):
        for U in itertools.combinations(range(n), k):
            n1 = sum(ex[i] for i in U)
            for s in U:
                for xi in (0.0, eta):
                    for name, a, b, o in groups(n1, ex[s], pi, eta, xi):
                        if (name == 'B' and k > 3) or o >= 0:
                            continue
                        if a < 0:
                            ds = min(ds, b)
                        if b < 0:
                            dd = min(dd, a)
                        du = min(du, max(a, b))
    return ds, dd, du


def quant(v, p):
    v = sorted(v)
    return v[min(len(v) - 1, int(p * len(v)))]


def report_slack(pts, maxk):
    cols = [[], [], []]
    for ex, pi, eta in pts:
        for c, val in zip(cols, needs(ex, pi, eta, maxk)):
            c.append(val)
    for lab, v in zip(('spectral only', 'diagonal only', 'uniform'), cols):
        print(' ', lab, 'q10', round(quant(v, .1), 4), 'median', round(quant(v, .5), 4),
              'q90', round(quant(v, .9), 4), 'max', round(quant(v, 1.0), 4))
        print('    share covered by relaxing .002 .005 .01 .02:',
              [round(sum(1 for x in v if x < t) / len(v), 3) for t in (.002, .005, .01, .02)])


# ---------- keep-class second square (claude 076 sec 4-5) ----------
def crit_keep(n1, sig, pi, eta, xi, whatif=False):
    # xi=eta: j=e, r=1 (sec 4).  xi=0: iota=1 with r2 in the level (sec 5, less checked).
    q = pi + eta
    f = n1 - pi - xi
    rho = eta - xi
    if f < M or 1.5 * (n1 + rho) - 1 > -M:
        return False
    tau = sig + rho
    h = q + rho + n1 - 1
    Ed = f + n1 + q + rho - 1 - tau
    extra = max(rho - f / 2, 0.75 * rho) if rho > 0 else 0.0
    Es = n1 + rho + 1.5 * tau - 1 + 7 / 128 + max(0.0, 0.5 - 2 * tau - rho) / 4 + extra
    if whatif:
        # not available: the 011 sixth-moment branch would need a smooth j-sequence (sec 4.6)
        Es = n1 + 1.5 * tau - 1 + H.sp(tau)
    s12 = max(f + h / 2 - sig, f + TH * (tau + h) - sig)
    return max(Ed, Es, s12) < -M


def keep_ok(ex, pi, eta, xis, maxk, whatif=False):
    n = len(ex)
    for k in range(2, min(maxk, n - 1) + 1):
        for U in itertools.combinations(range(n), k):
            n1 = sum(ex[i] for i in U)
            for s in U:
                for c in xis:
                    if crit_keep(n1, ex[s], pi, eta, eta * c, whatif):
                        return True
    return False


def report_keep(pts, maxk):
    a = sum(1 for p in pts if keep_ok(p[0], p[1], p[2], (1.0,), maxk))
    b = sum(1 for p in pts if keep_ok(p[0], p[1], p[2], (1.0, 0.0), maxk))
    print('  keep-class j=e:', a, 'of', len(pts), round(a / len(pts), 4))
    print('  keep-class j=e or r2 in level:', b, 'of', len(pts), round(b / len(pts), 4))
    c = sum(1 for p in pts if keep_ok(p[0], p[1], p[2], (1.0,), maxk, True))
    print('  what-if, j=e with the 011 branch (not available):', c, 'of', len(pts), round(c / len(pts), 4))


# ---------- codex 333 (3)-(4) used as a cell criterion (claude 076 sec 6) ----------
def conds333(nu, sig, q, al):
    f = nu - q
    h = nu + q - 1
    r = sig - h
    c = [.0002 - al, al + .001 - f, nu + 1.5 * sig - 1 - al / 2 + .00005,
         .4 * sig - r, r - .6 * sig, al - .06 * sig, 7 * al - .4 * sig,
         al + 2 * TH * (h + sig) - h, 3 * al + 2 * TH * sig - (1 - 2 * TH) * r,
         al + (1 + f) / 2 - 2 * sig, al - (1 - 2 * TH) * h,
         TH * (al + h) + (1 - TH) * ((17 / 4 + TH) * al + sig / 4 - h) + (1 - 3 * TH) * (f - al)]
    return max(c)


def ok333(ex, pi, eta, steps=60):
    q = pi + eta
    for i, j in itertools.combinations(range(len(ex)), 2):
        nu = ex[i] + ex[j]
        for s in (i, j):
            sig = ex[s]
            lo = max(.0002, 2 * nu + 3 * sig - 2 + .0001)
            hi = nu - q - .001
            if lo > hi:
                continue
            for t in range(steps + 1):
                if conds333(nu, sig, q, lo + (hi - lo) * t / steps) < -M:
                    return True
    return False


def report_union(pts):
    orig = H.which

    def which_plus(ex, pi, eta, maxk=3):
        r = orig(ex, pi, eta, maxk)
        if r is None and keep_ok(ex, pi, eta, (1.0, 0.0), maxk):
            r = 'K'
        return r
    a = [keep_ok(p[0], p[1], p[2], (1.0, 0.0), 3) for p in pts]
    c = [ok333(p[0], p[1], p[2]) for p in pts]
    H.which = which_plus
    b = [(not x) and H.route_L(p[0], p[1], p[2]) for x, p in zip(a, pts)]
    H.which = orig
    u = sum(1 for x, y, z in zip(a, b, c) if x or y or z)
    print('  keep inside the L corrections adds', sum(b), '; codex 333 criterion alone', sum(c))
    print('  union of keep, keep via L, 333:', u, 'of', len(pts), round(u / len(pts), 4))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'h4'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    N = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    rng = random.Random(seed)
    core = []
    if mode == 'h4':
        for _ in range(N):
            ex, pi, eta = H.sample(rng)
            if H.which(ex, pi, eta) is None and not H.route_L(ex, pi, eta):
                core.append((ex, pi, eta))
        print('H_4 samples', N, 'core', len(core), round(len(core) / N, 4))
        maxk = 3
    else:
        cov = 0
        for _ in range(N):
            ex, pi, eta = sample6(rng)
            if which6(ex, pi, eta) is None:
                core.append((ex, pi, eta))
            else:
                cov += 1
        print('V_6 samples', N, 'covered', cov, round(cov / N, 4))
        maxk = 5
    if not core:
        return
    report_slack(core, maxk)
    report_keep(core, maxk)
    if mode == 'h4':
        report_union(core)


if __name__ == '__main__':
    main()
