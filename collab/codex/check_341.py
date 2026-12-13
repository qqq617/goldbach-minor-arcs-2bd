"""Integer checks for note 341. No floating point inference about large A."""
from collections import Counter
from itertools import product
from math import gcd, lcm

from check_296 import run_lean


def phase_checks():
    counts = Counter()
    A = 2**6 * 17
    for p, pp, u, up, v, vp in product((19, 29, 31), (19, 29, 31),
                                       (7, 11), (7, 11), (13, 23), (13, 23)):
        s, sp = p*u*v, pp*up*vp
        m1, m2 = gcd(p*u, pp*up), gcd(v, vp)
        Z, W = lcm(p*u, pp*up), lcm(v, vp)
        m = m1*m2
        assert m == gcd(s, sp) and Z*W*m == s*sp and gcd(Z, W) == 1
        for g in (1, 3, 5, 9, 15):
            if (p-pp) % g or gcd(Z*W, g) != 1:
                continue
            for d in (2, 5, 6, 7, 11, 14, 21, 76):
                if gcd(d, g*W) != 1:
                    continue
                for c in (2, 3, 5, 8, 13, 23, 25, 26, 39, 46, 117):
                    C, D = c*W, d*Z
                    if (c-d*p) % g or gcd(C, D) != 1:
                        continue
                    assert gcd(g, C*D) == 1
                    B, Bp = d*pow(g, -1, C) % C, c*pow(g, -1, D) % D
                    a, ap = pow(p*W, -1, g), p*pow(Z, -1, g)
                    assert (d-g*B-C*a) % (g*C) == 0
                    assert (c-g*Bp-D*ap) % (g*D) == 0
                    for h, hp in product((-9, -1, 2, 7), (-5, -1, 2, 11)):
                        k, rem = divmod(h*sp-hp*s, m)
                        assert rem == 0
                        delta = 2 if h < 0 else 1
                        t = A*delta*g
                        orig = t*(h*(W//v)*pow(d*p*u, -1, c*v)
                                  - hp*(W//vp)*pow(d*pp*up, -1, c*vp))
                        new = t*k*pow(D, -1, C)
                        assert (new-orig) % C == 0
                        rev = -t*k*pow(C, -1, D)
                        assert (D*new-C*rev-t*k) % (C*D) == 0
                        for j in (-2, 0, 3, 10):
                            s1 = A*delta*k*pow(Z*B, -1, C)+j*B
                            s2 = -A*delta*k*pow(W*Bp, -1, D)+j*Bp
                            assert (g*orig+j*d-g*s1-C*j*a) % (g*C) == 0
                            assert (g*rev+j*c-g*s2-D*j*ap) % (g*D) == 0
                            counts["both completions"] += 1
                        counts["7"] += 1
                        counts["9" if m2 >= m1 else "10"] += 1
                        counts["zero"] += int(k == 0)
                        counts["noncoprime"] += int(gcd(c, W)*gcd(d, Z) > 1)
                        counts["nontrivial g"] += int(g > 1)
    return counts


def divisor_checks():
    # Z^3>U, C>=BZ and U<=BZ^2, B<C (now letters are integer cutoffs).
    counts = Counter()
    primes = []
    for p in range(2, 4097):
        if all(p % r for r in primes if r*r <= p):
            primes.append(p)
    for Z0, B, C, U in ((13, 16, 208, 384), (17, 23, 402, 960),
                        (29, 43, 1280, 3900), (23, 29, 667, 1800)):
        for e in range(B, U+1):
            ps = [p for p in primes if e % p == 0]
            if any(e % (p*p) == 0 for p in ps):
                continue
            divs = [1]
            for p in ps:
                divs += [p*j for j in divs]
            large = [p for p in ps if p > Z0]
            assert len(large) <= 2
            eligible = not any(B <= j <= C for j in divs)
            if len(large) == 1:
                r = large[0]
                separated = r > C and e//r < B
            elif len(large) == 2:
                r, rp = large
                separated = r < rp and e//r < B and r*rp > C
                assert r*r <= U
            else:
                separated = False
            assert eligible == separated
            if eligible:
                counts[len(large)] += 1
            counts["total"] += 1
    return counts


def exponents():
    # All exponents in units 10^-6. Upper bounds use 128 times that unit.
    unit = 10**6
    counts, worst = Counter(), [-unit*128]*4
    for w in (249500, 250000, 260000, 265000, 270000, 271180):
        for x in (138350, 140000, 145000, (unit-w)//5):
            for y in (x, (unit-w-x)//4):
                if 4*y+x+w > unit:
                    continue
                n = x+y+w
                for p, e in product((489000, 495000, 500000),
                                    (49500, 55000, 62000, 62500)):
                    q = p+e
                    if q < 549500 or not 520000 <= n <= q+210:
                        continue
                    for r in (30500, 31250, 37000, 37001, e-5000, e):
                        f, s = n-q+r, x+2*r
                        h = f+2*q-unit
                        if f < 30300:
                            continue
                        E = 128*(q-unit)+64*f+192*s
                        assert -E == 64*(unit-n-3*x+500000-p+8*(62500-e)+7*(e-r))
                        assert -E >= 48*(unit-w-5*x)+448*(62500-r)
                        assert f+h-s <= -20340 and 2*h-n+x <= -41500
                        counts["boxes"] += 1
                        for i, j, k in product(range(2), repeat=3):
                            a, b = x*i+r*j, r*k
                            loss = min(14*unit, 7*unit+32*max(0, unit//2-2*s+a+b)
                                       +32*max(0, 2*f-abs(a-b)))
                            total = E+128*i*f-192*(a+b)+64*max(0, h-s+a+b)+loss
                            row = 0 if i else 3-(j+k)
                            if row == 3 and r > 37000:
                                counts["unrestricted"] += 1
                                continue
                            worst[row] = max(worst[row], total)
                            assert total <= -128*(4000, 40000, 14000, 800)[row]
                            counts["controlled"] += 1
    return counts, worst


if __name__ == "__main__":
    print("341 arithmetic", phase_checks(), flush=True)
    print("341 divisors", divisor_checks(), flush=True)
    print("341 grid, upper bounds in units of 1/128000000", exponents(), flush=True)
    run_lean(341, "TwoRight")
