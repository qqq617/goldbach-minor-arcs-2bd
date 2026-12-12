#!/usr/bin/env python3
# claude 075: map of the open part of the half-weight four-prime term H_4 (codex 325).
# Draft computation (Monte Carlo), not a proof.  Usage:
#   python3 -B c075_h4core.py SEED N        sweep N samples, print shares by route
#   python3 -B c075_h4core.py xi SEED N      also print the usable divisor window on core cells
# Exponents are log_A.  Left primes x<=y<=z<=w, right b=A^pi prime, e=A^eta.
# Worst case for the divisor choice: e prime, so the outer modulus is b (j=1) or b*e (j=e).
import itertools, random, sys

TH = 7 / 64
MARG = 1e-4


def sp(t):
    a = max(0.0, 0.25 - t)
    return min(7 / 128 + a / 2, 7 / 192 + 2 * a / 3)


def S301(v0, s0, q):
    # codex 322 (3), the distinct-prime term of 301 (8)
    h0 = v0 + q - 1
    return (v0 + 1.5 * s0 - 1 + max(0.0, 0.25 + (v0 - q) / 4 - s0)
            + max(0.0, 10 * s0 - 27 * h0 + 40 * max(0.0, s0 / 4 - h0)) / 134)


def critA(n1, sig, pi, eta, xi):
    # moments/012 (3): outer l=b*j, j=A^xi, inner prime s=A^sig, rest of e inner
    q = pi + eta
    f = n1 - pi - xi
    rho = eta - xi
    if f < 1e-4:
        return False
    if 1.5 * (n1 + rho) - 1 > -MARG:
        return False
    for tau in (sig, sig + rho):
        Ed = 2 * f + n1 + q + rho - 1 - tau
        Es = n1 + rho + 1.5 * tau - 1 + sp(tau)
        if Ed < -MARG and Es < -MARG:
            return True
    return False


def critB(n1, sig, pi, eta, xi):
    # 301 route as used in codex 319 sec 2 and 322 sec 4
    q = pi + eta
    f = n1 - pi - xi
    if f < 1e-4:
        return False
    h = 2 * q + f - 1
    v0 = q + f
    c = [2 * f + h - sig, 1.5 * v0 - 1, 2 * h - q, f + h - sig,
         v0 + 1.5 * sig - 1 + TH + f + h / 2 - sig, S301(v0, sig, q)]
    return max(c) < -2 * MARG


def critC(n1, sig, pi, eta):
    # auxiliary prime of codex 322 sec 3 (full modulus outer, n1>=q+.0002)
    q = pi + eta
    f = n1 - q
    h = n1 + q - 1
    r0 = 1e-4
    if f < 2e-4:
        return False
    c = [f - .071, h - sig, f + h / 2 - sig, 1.5 * n1 - 1, 2 * n1 - sig - 1,
         2 * h - n1, f + r0 - (n1 - sig),
         TH - 1 + (n1 + q) / 2 + 1.5 * (sig + r0),
         TH - .5 + 1.5 * (sig + r0) + TH * (h + sig + r0)]
    return max(c) < -MARG


def which(ex, pi, eta, maxk=3):
    n = len(ex)
    for k in range(2, min(maxk, n - 1) + 1):
        for U in itertools.combinations(range(n), k):
            n1 = sum(ex[i] for i in U)
            for s in U:
                for xi in (0.0, eta):
                    tag = 'j1' if xi == 0.0 else 'je'
                    if critA(n1, ex[s], pi, eta, xi):
                        return 'A' + tag
                    if k <= 3 and critB(n1, ex[s], pi, eta, xi):
                        return 'B' + tag
                if critC(n1, ex[s], pi, eta):
                    return 'C'
    return None


def long004(u, Y, pi, eta):
    # moments/004 (2) with j0=e, cell by cell: short prime u<=1/4, long variable Y
    q = pi + eta
    if not (.127 <= u <= .25):
        return False
    beta = u + eta
    c = [q - Y - beta, TH + max(0.0, .25 - beta) + 3 * beta + q - Y - 1]
    if 1 - Y > q:
        c.append(2 * (q - Y) - pi)
    else:
        c.append(2 * q - Y + u - 1)
    return max(c) < -MARG


def corrections_ok(rest, w, pi, eta, steps=40):
    lo = .1336
    for t in range(steps + 1):
        p = lo + (w / 2 - lo) * t / steps
        ex = rest + [p, w - p]
        if which(ex, pi, eta, maxk=4) is None and not any(
                long004(ex[i], ex[h], pi, eta)
                for i in range(5) for h in range(5) if i != h):
            return False
    if w >= 3 * lo:
        for t1 in range(11):
            for t2 in range(11):
                p = lo + (w / 3 - lo) * t1 / 10
                pp = p + ((w - p) / 2 - p) * t2 / 10
                ex = rest + [p, pp, w - p - pp]
                if which(ex, pi, eta, maxk=5) is None:
                    return False
    return True


def route_L(ex, pi, eta):
    for i in range(4):
        for h in range(4):
            if i != h and long004(ex[i], ex[h], pi, eta):
                rest = [ex[k] for k in range(4) if k != h]
                if corrections_ok(rest, ex[h], pi, eta):
                    return True
    return False


def sample(rng):
    # uniform rejection sampling of the open H_4 region of codex 325 sec 3
    while True:
        x = rng.uniform(.1336, .25)
        y = rng.uniform(.1336, .2774)
        z = rng.uniform(.1336, .5)
        w = 1 - x - y - z
        if not (x <= y <= z <= w) or w > y + z:
            continue
        nu = max(x + w, y + z)
        if not (.512 < nu <= .5627):
            continue
        pi = rng.uniform(111 / 256, .5)
        eta = rng.uniform(0, .0625)
        q = pi + eta
        if not (.529 < q <= .5625) or nu >= q + .0002:
            continue
        return [x, y, z, w], pi, eta


def xi_window(ex, pi, eta, steps=250):
    good = []
    for t in range(1, steps):
        xi = eta * t / steps
        ok = any(critA(sum(ex[i] for i in U), ex[s], pi, eta, xi)
                 or (k <= 3 and critB(sum(ex[i] for i in U), ex[s], pi, eta, xi))
                 for k in (2, 3) for U in itertools.combinations(range(4), k)
                 for s in U)
        if ok:
            good.append(xi)
    return (min(good), max(good)) if good else None


def main():
    args = sys.argv[1:]
    do_xi = bool(args) and args[0] == 'xi'
    if do_xi:
        args = args[1:]
    seed = int(args[0]) if args else 1
    N = int(args[1]) if len(args) > 1 else 20000
    rng = random.Random(seed)
    by = {}
    core = []
    for _ in range(N):
        ex, pi, eta = sample(rng)
        k = which(ex, pi, eta)
        if k is None:
            k = 'L' if route_L(ex, pi, eta) else 'R'
        by[k] = by.get(k, 0) + 1
        if k == 'R':
            core.append((ex, pi, eta))
    print('samples', N)
    for k in sorted(by):
        print(k, by[k], round(by[k] / N, 4))
    if core:
        print('core min 2pi+eta', round(min(2 * c[1] + c[2] for c in core), 4))
        print('core min pi', round(min(c[1] for c in core), 4),
              'min eta', round(min(c[2] for c in core), 4))
    if do_xi:
        lens = []
        for ex, pi, eta in core:
            wdw = xi_window(ex, pi, eta)
            if wdw:
                lens.append(wdw[1] - wdw[0])
        if lens:
            lens.sort()
            print('xi window length min', round(lens[0], 4), 'median',
                  round(lens[len(lens) // 2], 4), 'cells', len(lens), 'of', len(core))


if __name__ == '__main__':
    main()
