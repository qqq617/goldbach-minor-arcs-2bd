"""Compare Y4's exponent scan with Lichtman Proposition 3.2's range."""

from fractions import Fraction as F
from itertools import combinations_with_replacement


def subset_lengths(shape):
    lengths = {0}
    for factor in shape:
        lengths |= {length + factor for length in lengths}
    return lengths


def covers(shape, level, *, revised_t2, include_t5):
    lengths = {F(length, 20) for length in subset_lengths(shape) if length}
    if any(F(1, 100) <= v < min(F(1, 10), 1 - 9 * level / 5) for v in lengths):
        return True
    if F(shape[-1], 20) > level:
        return True
    two_smooth = F(shape[-1] + shape[-2], 20)
    t2_level = 2 * two_smooth / 3 if revised_t2 else two_smooth - F(1, 3)
    if level < t2_level:
        return True
    t5_lower = (12 * level - 4) / 5
    return include_t5 and any(t5_lower < v < 1 - t5_lower for v in lengths)


def main():
    shapes = [shape for count in range(2, 7)
              for shape in combinations_with_replacement(range(1, 20), count)
              if sum(shape) == 20]
    cases = [(False, False), (True, False), (False, True), (True, True)]
    print(len(shapes), "shapes (positive factors, step 0.05, 2 to 6 factors)")
    print("level  old T2  corrected T2  old T2 + T5  corrected T2 + T5")
    for level in (F(505, 1000), F(52, 100), F(54, 100), F(555, 1000)):
        counts = [
            sum(not covers(shape, level, revised_t2=t2, include_t5=t5) for shape in shapes)
            for t2, t5 in cases
        ]
        print(f"{float(level):.3f}", *counts)
    for shape in ((4, 8, 8), (6, 6, 8), (4, 4, 4, 8), (4, 4, 4, 4, 4)):
        result = covers(shape, F(505, 1000), revised_t2=True, include_t5=True)
        print(tuple(float(F(n, 20)) for n in shape), "covered" if result else "uncovered")

    # Area for 255/512 < exponent(bd) and the original b,d exponent ranges.
    area = F(1, 512) + F(1, 8192)
    for level in (F(5, 9), F(55, 100), F(54, 100), F(53, 100)):
        ratio = (F(9, 16) - level) ** 2 / (2 * area)
        print(f"area above {level}: {ratio} ({float(ratio):.2%})")


if __name__ == "__main__":
    main()
