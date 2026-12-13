"""Exact checks for the short weights in 403 (formal log scales in millionths)."""
from collections import Counter
from itertools import combinations, product
from random import Random

from check_296 import run_lean


def split(ps):
    """Choose one admissible divisor or classify the remaining large factors."""
    ps = sorted(ps)
    g = 0
    for p in ps:
        if p > 23000:
            break
        g += p
        if g >= 23000:
            return "prefix", g
    big = [x for x in ps if x > 23000]
    for p in big:
        if p <= 55000 or 103000 <= p <= 167250:
            return "single", p
    assert big
    if max(big) > 167250:
        assert len(big) == 1
        return "one large", None
    assert 55000 < min(big) <= max(big) < 103000 and len(big) >= 2
    if len(big) >= 3:
        return "two of three", sum(big[:2])
    for p in big:
        if p+g >= 103000:
            return "with prefix", p+g
    assert all(64250 < p and p+g < 103000 for p in big)
    return "two middle", None


def sums(ps):
    return [sum(c) for k in range(len(ps)+1) for c in combinations(ps, k)]


def cut_weights(ps):
    # All squarefree labels are distinct, even if their exponents coincide.
    first = second = 0
    for mask in range(1 << len(ps)):
        rr = [p for j, p in enumerate(ps) if not mask & (1 << j)]
        if sum(ps)-sum(rr) >= 23000:
            continue
        first -= (-2)**mask.bit_count()
        second += (-3)**mask.bit_count() * sum(
            64250 < b < 103000 and 64250 < sum(rr)-b < 103000
            for b in sums(rr))
    return first, second


def test_local(stats):
    rng = Random(403)
    tests = []
    for x in (1, 22999, 23000, 23001, 55000, 55001, 64250, 64251, 90000,
              102999, 103000, 135000, 167250, 167251):
        for d in (167251, 180000, 190400):
            if d > x:
                tests.append([x, d-x])
    tests.extend([[80000, 80000, 10000], [190400], [167251],
                  [80000, 80000, 1000, 3000, 9000],
                  [11200, 9300, 1780, 168000], [74001, 85000, 18000]])
    for _ in range(21000):
        d = rng.randint(167251, 190400)
        pts = [0]+sorted(rng.sample(range(1, d), rng.randint(0, 9)))+[d]
        tests.append([b-a for a, b in zip(pts, pts[1:])])
    for ps in tests:
        assert 167250 < sum(ps) <= 190400
        tag, choice = split(ps)
        stats[tag] += 1
        if choice is not None:
            assert 23000 <= choice <= 55000 or 103000 <= choice <= 167250
            assert choice in sums(ps)
            continue
        first, second = cut_weights(ps)
        assert first+second == (-1)**len(ps)
        if tag == "two middle":
            assert second == -2*first
        else:
            assert second == 0
        stats["weight identity"] += 1


def test_composition(stats):
    # Check both signs with the original mu(e), allowing powers of small primes.
    mu2 = {0: 1, 1: -2, 2: 1, 3: 0, 4: 0}
    for ps in ([180000], [1000, 178000], [85000, 90000],
               [80000, 82000, 9000], [1650, 2450, 80500, 88000]):
        assert split(ps)[1] is None
        first, second = cut_weights(ps)
        for m, n in product(range(5), repeat=2):
            assert 500*m+750*n < 6000
            bj = sum(mu2[r]*mu2[s] for r in range(m+1) for s in range(n+1))
            e_mu = 0 if max(m, n) >= 2 else (-1)**(m+n+1)
            assert -(first+second)*bj == (-1)**len(ps)*e_mu
            stats["composition"] += 1


def test_exponents(stats):
    for x, y, z, p, e in product((229990, 230010), (229990, 230010),
                                 (229990, 230010), (499990, 500000), (62490, 62500)):
        if not x <= y <= z:
            continue
        q, w = p+e, 1000000-x-y-z
        for f in (x+w+23000-q, x+w+55000-q, x+y+103000-q, x+y+135000-q,
                  x-135000-e, x-167250-e, x+w+29000-q):
            h = 2*q+f-1000000
            assert 240 <= f <= 32540 and 125100 < h < 159100
            assert 3*f+2*q-x < 998000 and 4*q+5*f+2*x < 4*719000
            assert 2*h-q < -240000 and 10*x < 27*h
            stats["endpoints"] += 1


def finite():
    stats = Counter()
    test_local(stats)
    test_composition(stats)
    test_exponents(stats)
    assert len(stats) == 9
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(403, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "BalancedShortWeights")
