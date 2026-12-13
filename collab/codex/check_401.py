"""Tests for the two right weights in 401. Exponents are integers in millionths."""
from collections import Counter
from itertools import product
from math import prod
from random import Random

from check_296 import run_lean


def subsets(parts):
    sums = [0]
    for a in parts:
        sums += [t+a for t in sums]
    return sums


def sieve(mask, cut, sizes):
    total = 0
    j = mask
    while j:
        if sizes[j] <= cut:
            total += (-1)**j.bit_count()
        j = (j-1) & mask
    return total+1


def check_b(parts, stats):
    p = sum(parts)
    assert min(parts) > 0 and 499990 <= p <= 500000
    sizes = subsets(parts)
    all_bits = len(sizes)-1

    def good(t):
        d = min(t, p-t)
        return 118900 <= d <= 167250 or d >= 190400

    stats["b"] += 1
    big = max(parts)
    if len(parts) > 1 and p-big > 166600:
        if p-big < 190400:
            if p-big > 167250:
                stats["retained"] += 1
                assert 2*big > p
                assert sieve(all_bits, 166600, sizes) == sieve(
                    all_bits ^ (1 << parts.index(big)), 166600, sizes)
            else:
                assert good(p-big)
        elif not any(good(v) for v in parts):
            mid = [v for v in parts if 167250 < v < 190400]
            if len(mid) >= 2:
                stats["pair"] += 1
                assert good(sum(mid[:2]))
            else:
                s = sum(mid)
                for a in sorted(parts):
                    if a < 118900:
                        s += a
                        if s >= 190400:
                            break
                assert 190400 <= s < 309300 and good(s)
                stats["greedy"] += 1
    if any(good(v) for v in sizes):
        return
    stats["no good subset"] += 1
    remainder = 0
    for mask, d in enumerate(sizes):
        if 167250 < d < 190400:
            r = sieve(mask, 166600, sizes)*sieve(all_bits ^ mask, 24000, sizes)
            remainder += r
            if r:
                stats["positive" if r > 0 else "negative"] += 1
    prime = int(len(parts) == 1)
    assert sieve(all_bits, 166600, sizes)-prime == remainder, (parts, remainder)


def check_e(parts, powers, stats):
    assert 62490 <= sum(a*r for a, r in zip(parts, powers)) <= 62500
    stats["e"] += 1
    beta = 0
    for v in product(*(range(r+1) for r in powers)):
        d = sum(a*t for a, t in zip(parts, v))
        if 6000 <= d <= 39000:
            stats["prefix"] += 1
            return
        if d <= 6000:
            beta += prod((1, -2, 1)[t] if t <= 2 else 0 for t in v)
    mobius = 0 if max(powers) > 1 else (-1)**len(parts)
    assert beta == -mobius, (parts, powers, beta)
    stats["e exact"] += 1
    stats["square"] += mobius == 0


def finite():
    rng = Random(401)
    seen = Counter()
    for p in (499990, 500000):
        check_b([p], seen)
        for d in (118899, 118900, 135000, 166599, 166600, 166601, 167250,
                  167251, 180000, 190399, 190400, p//2):
            check_b([d, p-d], seen)
            check_b([d//2, d-d//2, p-d], seen)
            for j in (1, 12000, 23999, 24000, 24001, 167250, 167251, 190400):
                check_b([d, j, p-d-j], seen)
    for _ in range(26000):
        p = rng.randint(499990, 500000)
        cuts = [0]+sorted(rng.sample(range(1, p), rng.randint(1, 9)))+[p]
        check_b([y-x for x, y in zip(cuts, cuts[1:])], seen)
        parts = [rng.randint(1, 9000)]
        powers = [rng.randint(1, 5)]
        parts.append(rng.randint(62490, 62500)-parts[0]*powers[0])
        check_e(parts, powers+[1], seen)
    for d in (1, 5999, 6000, 6001, 23000, 23499, 23500, 39000, 39001):
        check_e([d, 62500-d], [1, 1], seen)
    print(dict(seen), flush=True)
    for tag in ("pair", "greedy", "positive", "negative", "prefix", "square"):
        assert seen[tag]


if __name__ == "__main__":
    finite()
    run_lean(401, "QuotientTransfer", "RightProduct", "SplitCriteria", "BalancedCore")
