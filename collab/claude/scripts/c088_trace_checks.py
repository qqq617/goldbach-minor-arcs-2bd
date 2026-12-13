# Independent numeric sanity checks for the review of codex note 371 (Claude 088).
# Not a proof. Uses mpmath only. Run: python3 c088_trace_checks.py
from fractions import Fraction
from math import gcd
import mpmath as mp

mp.mp.dps = 20


def residue_shift(a, x, h=lambda t: 1):
    # (old line) minus (line below the pole) for Phi(h;x) = (2i/pi) int t h(t) J_{2it}(x)/cosh(pi t) dt,
    # pole at t = -i j/2, j = 2a+1.  Equals -2 pi i times the residue.
    j = 2 * a + 1
    t0 = -1j * mp.mpf(j) / 2
    res = (2j / mp.pi) * t0 * h(t0) * mp.besselj(2j * t0, x) / (mp.pi * mp.sinh(mp.pi * t0))
    return -2j * mp.pi * res


def check_residues():
    print('residue: shift vs 2(-1)^a j/pi J_j(x)')
    for a in range(3):
        j = 2 * a + 1
        for x in (mp.mpf('0.3'), mp.mpf('2.5')):
            lhs = residue_shift(a, x)
            rhs = 2 * (-1) ** a * j / mp.pi * mp.besselj(j, x)
            print(' a', a, 'x', x, 'abs diff', mp.nstr(abs(lhs - rhs), 3))


def F_h(x, B):
    # F_h(x) = 2i int t h(t) J_{2it}(x)/cosh(pi t) dt along the real axis; integrand g(-t) = -conj g(t)
    h = lambda t: mp.e ** (-(t / B) ** 2)
    g = lambda t: (t * h(t) * mp.besselj(2j * t, x) / mp.cosh(mp.pi * t)).imag
    return -4 * mp.quad(g, [0, 2, 6, 12, 8 * B])


def F_total(x, B):
    hi2 = mp.e ** (mp.mpf(1) / (4 * B * B))  # h(i/2)
    val = F_h(x, B) - 2 * hi2 * mp.besselj(1, x)
    for k in range(4, int(B) + 1, 2):
        j = k - 1
        val += 2 * mp.pi * j * (1j ** (-k)).real * mp.besselj(j, x)
    return val, hi2


def check_small_and_large(B=4):
    print('B', B, ': F_h(x)/x tends to h(i/2); F(x)/x^(3/2) stays bounded; x^(1/2) F(x) bounded')
    for x in ('0.003', '0.01', '0.03', '0.1', '0.3', '1'):
        x = mp.mpf(x)
        tot, hi2 = F_total(x, B)
        print(' x', mp.nstr(x, 3), 'F_h/x', mp.nstr(F_h(x, B) / x, 8), 'h(i/2)', mp.nstr(hi2, 8),
              'F/x^1.5', mp.nstr(tot / x ** 1.5, 6))
    for x in ('5', '20', '80'):
        x = mp.mpf(x)
        tot, _ = F_total(x, B)
        print(' x', x, 'sqrt(x) F', mp.nstr(mp.sqrt(x) * tot, 6))


def check_energy():
    print('energy bound: |J_{2it}(x)| sqrt(x) exp(-pi t) (1+t)^(-1/2), max over samples')
    worst = 0
    for t in (0.5, 2, 5, 10):
        for x in (1, 3, 10, 40, 150):
            v = abs(mp.besselj(2j * t, x)) * mp.sqrt(x) * mp.e ** (-mp.pi * t) / mp.sqrt(1 + t)
            worst = max(worst, v)
    print(' max', mp.nstr(worst, 5))
    print('integer order: |J_j(x)| sqrt(x/j), max over samples')
    worst = 0
    for j in (1, 3, 9, 27, 81):
        for x in (1, j / 2 + 1, j, 2 * j, 5 * j, 30 * j):
            worst = max(worst, abs(mp.besselj(j, x)) * mp.sqrt(mp.mpf(x) / j))
    print(' max', mp.nstr(worst, 5))


def check_spacing():
    print('spacing of reduced d/c, Q | c, C <= c < 2C, against Q/(4C^2)')
    for Q, C in ((1, 7), (3, 12), (4, 16), (6, 30), (9, 36), (12, 48)):
        pts = []
        for c in range(C, 2 * C):
            if c // Q * Q != c:
                continue
            for d in range(c):
                if gcd(d, c) == 1:
                    pts.append(Fraction(d, c))
        pts = sorted(set(pts))
        gaps = [pts[i + 1] - pts[i] for i in range(len(pts) - 1)] + [pts[0] + 1 - pts[-1]]
        ok = min(gaps) >= Fraction(Q, 4 * C * C)
        print(' Q', Q, 'C', C, 'points', len(pts), 'min gap', min(gaps), 'bound', Fraction(Q, 4 * C * C), ok)


if __name__ == '__main__':
    check_residues()
    check_spacing()
    check_energy()
    check_small_and_large(4)
