"""Independent residue and scale checks for note 326. Python 3.10+."""
from collections import Counter
from math import gcd, lcm
from random import Random

from check_296 import run_lean


def crt_check():
    # u1 and u2 may share a prime with the other copy's right factor.
    rng = Random(326)
    stats = Counter()
    for _ in range(90000):
        u1, u2 = rng.sample([5, 7, 11, 13, 17, 19, 23, 29, 31, 35, 55, 77], 2)
        if gcd(u1, u2) > 1:
            continue
        j = rng.choice([i for i in range(1, 14) if (u1-u2) % i == 0])
        delta = rng.choice([i for i in range(1, j+1) if j % i == 0])
        l = j // delta
        r1, r2 = rng.randint(1, 65), rng.randint(1, 65)
        c = u1*r2
        d = u2*r1
        lhs = gcd(c, d) == 1
        rhs = gcd(r1, r2) == gcd(u1, j*r1) == gcd(u2, j*r2) == 1
        assert lhs == rhs
        stats['coprimality'] += 1
        if not lhs:
            continue
        m1, m2 = l*delta*r1, l*delta*r2
        period = lcm(m1, m2)
        assert period == j*r1*r2
        A = rng.choice([37, 41, 82, 101])
        inv = pow(d, -1, c)
        num = A*(1+(u1-u2)*r1*inv)
        assert num % u1 == 0
        m = num//u1
        assert (m*u1-A) % m1 == (m*u2-A) % m2 == 0
        f = (u1-u2)//j
        assert (m*c - A*r2 - A*f*inv*period) % (period*c) == 0
        stats['CRT'] += 1
        if gcd(r1, u2) > 1 or gcd(r2, u1) > 1:
            stats['cross factor'] += 1
        if r1 > u1:
            stats['long'] += 1
        if delta > 1:
            stats['common'] += 1
    assert min(stats.values()) > 100 and len(stats) == 5
    return dict(stats)


def slot_check():
    # d is a divisor exponent of b. Scale everything by a million.
    rng = Random(1326)
    stats = Counter()
    for i in range(80000):
        p = rng.randint(487000, 500000)
        factors = rng.randint(2, 15)
        if i < 4:
            slots = [[125000]*4, [250000]*2, [191000, 309000],
                     [117000, 117000, 117000, 149000]][i]
            p = sum(slots)
        else:
            cut = sorted(rng.sample(range(1, p), factors-1))
            slots = [b-a for a, b in zip([0]+cut, cut+[p])]
        slots.sort()
        if slots[-1] >= p-161500:
            continue
        if any(246000 <= v <= 254000 for v in slots):
            stats['prime'] += 1
            continue
        if slots[-1] > 254000:
            d = p-slots[-1]
            assert 161000 <= d <= 246000
            stats['complement'] += 1
            continue
        if slots[-1] >= 161000:
            stats['single'] += 1
            continue
        while True:
            assert len(slots) >= 4
            d = slots[0]+slots[1]
            if d > 246000:
                assert len(slots) == 4 and 119000 < slots[0] <= 125000
                stats['quarter'] += 1
                break
            if d >= 161000:
                stats['merge'] += 1
                break
            slots = sorted(slots[2:]+[d])
    assert len(stats) == 5 and all(stats.values())
    return dict(stats)


if __name__ == '__main__':
    print(crt_check(), slot_check(), flush=True)
    run_lean(326, 'SixComplement')
