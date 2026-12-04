"""Check Lichtman Proposition 5.2 in the continuous exponent model."""

from fractions import Fraction as F
from itertools import product


THETA = F(7, 32)


def supported_range(level, minimum, residue_exponent, margin):
    """Return the interval of log_x N for one placement of the fixed factors."""
    min_first, min_second, min_third = minimum
    second = max(min_second, 2 * level - 1 + 10 * margin)
    first_cap = level - second - min_third
    if first_cap < min_first:
        return None

    baseline = 2 * level + 3 * second
    difference_limit = min(
        (1 - 8 * margin - 2 * level + second) / 2,
        2 - 15 * margin - baseline - THETA * residue_exponent,
        (2 - 15 * margin - baseline - 2 * THETA * (level - 2 * second))
        / (1 + 2 * THETA),
    )
    if difference_limit < margin:
        return None
    return min_first + margin, first_cap + difference_limit


def placements(factors):
    """Return the lower bounds on log_x Q_i from assigning whole factors."""
    for buckets in product(range(3), repeat=len(factors)):
        bounds = [F(0), F(0), F(0)]
        for factor, bucket in zip(factors, buckets):
            bounds[bucket] += factor
        yield tuple(bounds)


def first_gap(models, residue_exponent=F(1), margin=F(0)):
    """Return endpoints of the first gap in the Type II interval, if any."""
    intervals = []
    for level, factors in models:
        if sum(factors) > level:
            continue
        for minimum in set(placements(factors)):
            interval = supported_range(level, minimum, residue_exponent, margin)
            if interval is not None:
                intervals.append(interval)

    cursor = margin
    upper = F(1, 3) + margin
    for left, right in sorted(intervals):
        if left > cursor:
            return cursor, min(left, upper)
        cursor = max(cursor, right)
        if cursor >= upper:
            return None
    return cursor, upper


def segment_models(prime_level, short_level, count, length, *, swap, fixed_short):
    level = prime_level + short_level
    factors = (length,) * count
    if fixed_short:
        factors += (short_level,)
    yield level, factors
    # Size-only relaxation: the switched count still needs a new main term.
    if swap:
        yield 1 - length, (1 - level,) + factors[1:]


def threshold(prime_level, short_level, count, *, swap, fixed_short):
    for tick in range(int(1000 * prime_level / count), -1, -1):
        length = F(tick, 1000)
        models = segment_models(
            prime_level, short_level, count, length, swap=swap, fixed_short=fixed_short
        )
        if first_gap(models) is None:
            return length
    raise ValueError("The exponent range is uncovered even with zero-length segments")


def main():
    print("Calibration, fully flexible modulus (zero-margin limiting exponents)")
    for residue_exponent in (F(1), F(0)):
        limit = min((5 - residue_exponent * THETA) / 8, (5 - 4 * THETA) / (8 - 6 * THETA))
        assert first_gap([(limit, ())], residue_exponent) is None
        assert first_gap([(limit + F(1, 10**6), ())], residue_exponent) is not None
        print(f"  residue exponent {residue_exponent}: {limit} = {float(limit):.9f}")

    print("Equal segment thresholds, step 0.001, short-factor exponent 1/16")
    print("  prime exp  segments  unswitched  size-only switch  fixed short + switch")
    for prime_level in (F(1, 2), F(47, 100)):
        for count in range(1, 5):
            results = [
                threshold(prime_level, F(1, 16), count, swap=swap, fixed_short=fixed)
                for swap, fixed in ((False, False), (True, False), (True, True))
            ]
            print(f"  {float(prime_level):.2f}       {count}        " +
                  "       ".join(f"{float(value):.3f}" for value in results))


if __name__ == "__main__":
    main()
