"""Finite checks for notes 348–350. Run from the repository root."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

from check_295 import divisors
from check_296 import run_lean


def check_lift():
    ans = Counter()
    A = 2*3*5*7
    for p, pp, u, up, v, vp in product((11, 17, 29), (11, 17, 29),
                                       (13, 19), (13, 19), (23, 31), (23, 31)):
        s, t = p*u*v, pp*up*vp
        Z, W = lcm(p*u, pp*up), lcm(v, vp)
        m = gcd(s, t)
        assert Z*W*m == s*t and gcd(Z, W) == 1
        for g in (1, 2, 3, 4, 5, 6, 9, 12, 18):
            if (p-pp) % g:
                continue
            lam = pow(p, -1, g)
            a1 = lam*pow(g, -1, v) % v
            a2 = lam*pow(g, -1, vp) % vp
            a = lam*pow(g, -1, W) % W
            beta, rem = divmod(lam-g*a, W)
            assert rem == 0 and (beta*p*W-1) % g == 0
            for c, z in product((2, 3, 5, 6, 7, 11, 23, 46, 62, 69, 93, 138), range(-4, 6)):
                b0 = z+c*a
                b1, b2 = z+c*a1, z+c*a2
                d = c*lam+g*z
                C = c*W
                assert d == g*b0+C*beta
                ok = gcd(b1*p*u, c*v) == gcd(b2*pp*up, c*vp) == 1
                assert ok == (gcd(b0*Z, C) == 1)
                if not ok:
                    continue
                for h, hp in ((1, 1), (3, -2), (-1, 4), (-7, -9)):
                    k, rem = divmod(h*t-hp*s, m)
                    assert not rem
                    left = A*(h*(W//v)*pow(b1*p*u, -1, c*v)
                              - hp*(W//vp)*pow(b2*pp*up, -1, c*vp))
                    right = A*k*pow(b0*Z, -1, C)
                    assert (left-right) % C == 0
                    if gcd(c, g) == 1:
                        orig = A*g*(h*(W//v)*pow(d*p*u, -1, c*v)
                                    - hp*(W//vp)*pow(d*pp*up, -1, c*vp))
                        assert (orig-left) % C == 0
                        ans["original"] += 1
                    for j in (-4, 0, 5):
                        assert (g*left+j*d-g*(right+j*b0)-C*j*beta) % (g*C) == 0
                        ans["completions"] += 1
                    ans["lifted"] += 1
                    ans["gcd(c,g)>1"] += gcd(c, g) > 1
                    ans["gcd(c,W)>1"] += gcd(c, W) > 1
                    ans["gcd(g,A)>1 and disjoint"] += gcd(g, A) > 1 and m == 1
                    ans["zero"] += k == 0
    return ans


def check_poles():
    ans = Counter()
    for g, a, b1, b2 in product(range(1, 33), range(1, 17), range(1, 14), range(1, 14)):
        if gcd(a, b1*b2) > 1:
            continue
        ag = gcd(g, a)
        g1, g2 = g//gcd(g, b1*a), g//gcd(g, b2*a)
        for d in divisors(gcd(g1, g2)):
            assert g % (d*gcd(g, b1)*ag) == g % (d*gcd(g, b2)*ag) == 0
            # Clear denominators from (3) in 348.
            assert d**4*g**2 <= d**2*ag**2*b1*b2*g1**2*g2**2
            ans["pole factors"] += 1
            ans["double reduction"] += ag > 1 and g1 != g2 and d > 1
    return ans


def check_multiples():
    ans = Counter()
    for s, t in ((35, 33), (35, 39), (65, 77), (77, 65), (105, 143)):
        for H in (3, 5, 9, 13):
            vec = {}
            for h1, h2 in product(range(-H, H+1), repeat=2):
                k = h1*t-h2*s
                if h1*h2 and k > 0:
                    assert k not in vec
                    vec[k] = (h1, h2)
            for v in (1, 2, 3, 5, 11):
                if gcd(v, s*t) > 1:
                    continue
                for D in divisors(s*t):
                    ds, dt = gcd(D, s), gcd(D, t)
                    assert ds*dt == D
                    for i in range(max(vec).bit_length()):
                        K = 2**i
                        values = [k for k in vec if K <= k < 2*K and k % (v*D) == 0]
                        if not values:
                            continue
                        assert all(vec[k][0] % ds == vec[k][1] % dt == 0 for k in values)
                        assert len(values) <= 2*(H//ds)*(1+K//(s*v*dt))
                        assert len(values)*v*D < 2*K
                        ans["nonempty blocks"] += 1
                        ans["both level factors"] += ds > 1 and dt > 1
    return ans


def check_scales():
    ans = Counter()
    zeta = Q(7, 64)
    for x, n, q, r in product(range(1394, 1502, 7), range(5200, 5630, 31),
                               range(5495, 5626, 10), (370, 400, 440, 480, 510, 515)):
        x, n, q, r = (Q(v, 10000) for v in (x, n, q, r))
        if not (2*x+Q(".2495") <= n <= min(1-3*x, q+Q(".00021"))
                and Q("1.5993") <= Q("2.6")*(n-2*x)+2*q-3*r):
            continue
        s = x+2*r
        f = n-q+r
        if f < Q(".0303"):
            continue
        h = f+2*q-1
        E = q+f/2+3*s/2-1
        B = E+max(0, Q(".25")-s)
        C = B+f/4
        assert s < 2*h and f+h < s and 4*f <= s
        assert B+f/2 <= Q("-.0114")
        assert B+f/2+zeta*s-(Q(1, 2)-zeta)*(s-h) <= Q("-.0123")
        assert B+zeta*(2*h-s)+(f+s-h-2*r)/2 <= Q("-.0143")
        ans["grids"] += 1
        for b in (0, h/2, h/2-(3*s-4*h)/8, h-2*s/5, 2*h-s, h):
            if b < 0 or b > h:
                continue
            raw = max(-b/Q(2), (s-2*h-b)/4, h/2-b)
            if b <= 2*h-s:
                dual = max(0, (3*s-4*h)/8, (2*s-3*h+b)/4)
                raw = min(raw, dual)
                ans["transform admissible"] += 1
            assert C+zeta*b+raw <= Q("-.00116")
            ans["costs"] += 1
    return ans


if __name__ == "__main__":
    for check in (check_lift, check_poles, check_multiples, check_scales):
        out = check()
        print(dict(out), flush=True)
        assert min(out.values()) > 0
    run_lean(350, "TwoRight", "InnerRight")
