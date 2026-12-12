"""Integer grid and fraction checks for note 282, supplementary to the Lean inequalities."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q


def choices():
    cases, least = Counter(), [100000]*3
    yz = [(y, z) for y in range(257, 344) for z in range(max(y, 317), 344)
          if not 283 <= y <= 316 and (586 <= y+z <= 590 or 606 <= y+z <= 652)]
    for (y, z), x in product(yz, range(135, 242)):
        w = y+z
        U = 1000-w
        if x <= 168:
            if w <= 590:
                u, code, row = U, 3, 1
            elif 2*U+x <= 938:
                u, code, row = U, 1, 2
            else:
                u, code, row = U, 3, 3
        elif x <= 189:
            u, code, row = z, 2, 4
        elif x <= 208:
            if z <= 334:
                u, code, row = z, 2, 5
            elif y > 316:
                u, code, row = y, 2, 6
            else:
                u, code, row = U, 3, 7
        elif 2*(z+x) >= 1085:
            u, code, row = z, 3, 8
        else:
            u, code, row = z, 2, 9
        for e, b in product((59, 61), (479, 481)):
            s = x+e*(code == 1)
            beta = u+e*(code == 2)
            assert 130 <= s <= 241 and beta <= 414
            gains = (beta+s-b-e, 1000-2*beta-s, 1098-3*s-beta)
            assert beta+s >= 542
            assert min(gains) >= 1
            least = list(map(min, least, gains))
            cases[row] += 1
    assert len(cases) == 9
    return sum(cases.values()), sorted(cases.items()), least


def ranges():
    count = 0
    worst = Q(-1)
    for i in (199, 200, 201):
        for j in range(135, 257):
            for k in range(j, 257):
                v = 1000-i-j-k
                if v < k or v >= 344:
                    continue
                s, d = Q(j, 1000), Q(v, 1000)
                assert 543 <= j+v <= Q(1145, 2) and 199 <= j <= 256
                cost = -1+Q(7, 128)+d+5*s/2+max(0, Q(1, 2)-2*s)/4
                worst = max(worst, cost)
                count += 1
    assert worst <= -Q(261, 16000)
    return count, str(worst)


if __name__ == "__main__":
    print("right divisor choices", choices())
    print("two short primes", ranges())
