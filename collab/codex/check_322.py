"""Finite checks for the local steps of 321 and 322."""
from collections import Counter
from random import Random

from check_296 import run_lean


def integer_checks(limit=24000):
    div = [[] for _ in range(limit+1)]
    large = [1]*(limit+1)
    for d in range(1, limit+1):
        prime = d > 1 and len(div[d]) == 1
        for n in range(d, limit+1, d):
            div[n].append(d)
            if prime:
                large[n] = d
    mu = [0, 1]
    for n in range(2, limit+1):
        mu.append(-sum(mu[i] for i in div[n][:-1]))
    mu2 = [sum(mu[i]*mu[n//i] for i in div[n]) for n in range(limit+1)]
    counts = Counter()
    for z in (1, 2, 3, 4, 6, 7, 9, 11, 15, 19, 23, 29, 32, 47, 61, 113):
        inv = [0, 1]
        for n in range(2, limit+1):
            inv.append(-sum(inv[n//i] for i in div[n] if 1 < i <= z))
        # Here the series is evaluated independently of the recurrence for inv.
        nu = [0]*(limit+1)
        length = 1
        while length <= limit:
            new = [0]*(limit+1)
            for n in range(1, limit+1):
                new[n] = mu[n]+sum(mu[d]*nu[n//i//d] for i in div[n]
                                   if i > z for d in div[n//i])
                if n < length*(z+1):
                    assert new[n] == inv[n]
            nu = new
            length *= z+1
        assert nu == inv
        coeff = [sum(mu[i]*inv[n//i] for i in div[n]) for n in range(limit+1)]
        for n in range(1, limit+1):
            free = -sum(coeff[n//i] for i in div[n] if i > z)
            assert mu[n] == free+inv[n]
            if large[n] > z:
                assert inv[n] == 0 and mu[n] == free
                counts['has large prime'] += 1
                if not mu[n]:
                    counts['non-squarefree'] += 1
                if n < (z+1)**3:
                    half2 = -sum((1+(n//i <= z))*mu2[n//i] for i in div[n] if i > z)
                    # The extra small-cofactor condition in 320 cannot be dropped.
                    if half2 != 2*mu[n]:
                        counts['half fails outside 320'] += 1
            else:
                counts['smooth'] += 1
    assert counts['half fails outside 320'] > 0
    return counts


def scale_checks():
    # Exponents scaled by 10^5. Every comparison below is an integer comparison.
    A = 100000
    counts = Counter()
    rng = Random(321322)
    def spectral(v, s, q):
        h = v+q-A
        b = max(0, A+v-q-4*s)
        c = max(0, 10*s-27*h+10*max(0, s-4*h))
        assert 268*(v-A+20)+402*s+67*b+2*c <= 0

    cases = [(13360, 28880, 28880, 28880),
             (13360, 13360, 30340, 42940), (20500, 20500, 20500, 38500),
             (21500, 21500, 21500, 35500), (14425, 28525, 28525, 28525),
             (15600, 28100, 28100, 28200), (25000,)*4,
             (13500, 13500, 30300, 42700)]
    for _ in range(50000):
        pts = sorted([0, 46560]+[rng.randint(0, 46560) for _ in range(3)])
        cases.append(sorted(13360+b-a for a, b in zip(pts, pts[1:])))
    for x, y, z, w in cases:
        if w > y+z:
            continue
        outer = x+w >= y+z
        n, s = (x+w, x) if outer else (y+z, y)
        d = n-s
        assert n <= 60000 and n+d <= A and d <= 43320
        for q in (52900, 56250, rng.randint(52900, 56250)):
            if n >= q+20:
                f, h = n-q, n+q-A
                if s <= 20500 or (outer and s <= 21500):
                    assert f <= 7100 and h-s <= -430 and 2*f+h-2*s <= -9400
                    assert 7*A-64*A+32*(n+q)+96*(s+10) <= -64*170
                    assert 7*A-32*A+96*(s+10)+7*(h+s+10) <= -64*2700
                    counts['outer aux' if outer else 'middle aux'] += 1
                elif s <= 24500:
                    assert n <= 57760 and 3*n-q-A-s <= -120
                    assert 192*(n-A+270)+288*s+7*A+128*(25000-s) <= 0
                    counts['plain'] += 1
                elif n <= 57050 or s <= 28100:
                    assert 2*f+h-s <= -4120 and 7*A+64*(f-s+1600)+32*h <= 0
                    spectral(n, s, q)
                    counts['prime spectrum'] += 1
                else:
                    assert not outer and x <= 14425 and w <= 29590 and x+w <= 42950
                    counts['corner'] += 1
                continue
            if 21750 <= s <= 27100:
                power, join = 3050, False
            elif d <= 39450 and s <= 27740:
                power, join = 2100, s < 18900
            elif d <= 40650:
                power, join = 1500, s < 17100
            else:
                power, join = 250, False
            counts[power, join] += 1
            for f in (max(0, n-q), power+20):
                rho = q+f-n
                if rho > 6250 or f > power+20:
                    continue
                t = s+rho if join else s
                assert 3*f+2*q-A-t <= -40
                if power < 3050 and s <= 25000:
                    assert t <= 25150
                    assert 192*(q+f-A+250)+288*t+7*A+128*max(0, 25000-t) <= 0
                else:
                    spectral(q+f, s, q)
                    assert 64*(q+2*f-A+4700)+32*(s+2*q+f-A)+7*A <= 0
    for key in ('corner', 'plain', 'outer aux', 'middle aux', 'prime spectrum',
                (3050, False), (2100, False), (2100, True), (1500, False),
                (1500, True), (250, False)):
        assert counts[key], key
    return counts


if __name__ == '__main__':
    print(dict(scale_checks()), flush=True)
    print(dict(integer_checks()), flush=True)
    run_lean(322, 'TruncatedInverse', 'FourIntervals')
