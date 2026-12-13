"""Four-prime consequences of notes 395–396."""
from random import Random

from check_296 import run_lean


def free(beta, w, q):
    h = q-w
    return (100000 <= h and h+200 <= beta <= 300000 and q+w < 1000000
            and 3*beta+h+2*max(0, 250000-beta)+max(0, beta+2*w-1000000) <= 999800)


def cases(row, count):
    x, y, z, w, p, e = row
    q = p+e
    assert 139380 <= x <= y <= z <= w and x+y+z+w == 1000000
    assert p <= 500000 and e <= 62500 and 529000 <= q <= 562500
    assert 512000 <= max(x+w, y+z) <= q+210
    assert y+w <= 600000 and (w <= 365000 or y+w <= q+500)
    assert w <= y+z and z <= 348620
    if 354600 <= x+y <= 374600 or 354600 <= w <= 374600:
        return 0
    if w >= 344200 and z <= 265000:
        return 0
    target = 3
    if z <= 274750:
        assert w <= 400750 and w+50 <= 3*133600 and q+w <= 963250
        assert w-139370 <= 261380
        beta = [u+i for u in (x, y, z) for i in (0, e) if free(u+i, w, q)]
        if w >= 344200:
            if y+w >= q+500:
                assert y in beta
                target = 0
            else:
                assert x+e in beta and x+w >= 506450
                target = 1
        elif beta:
            target = 2
        if beta:
            assert w >= 279200
    if w >= 374600:
        assert x <= 188400 and x+y <= 354600
        if 2*w-max(x+y, z)+q <= 999500:
            target = 4 if x+y >= z else 5
        else:
            assert w > 374800 and 1999500-q-3*w < z < 2*w+q-999500
    count[target] += 1
    return target+1


def main():
    rng = Random(397)
    count = [0]*6
    for row, expected in [
        ((165000, 215000, 270000, 350000), 1),
        ((183000, 218000, 266000, 333000), 3),
        ((165000, 175000, 275000, 385000), 5),
        ((230000, 230000, 230000, 310000), 4),
        ((150000, 160000, 290000, 400000), 4),
    ]:
        assert cases((*row, 500000, 62500), count) == expected
    for i in range(320000):
        w = rng.randint(260000, 423330)
        z = [rng.randint(202000, min(w, 348620)), rng.randint(265000, 274750)][i % 2]
        x = rng.randint(139380, 244000)
        y = 1000000-x-z-w
        if x > y or y > z or w > y+z or z > w or y > 277400:
            continue
        e = [62500, rng.randint(29000, 62500)][(i//2) % 2]
        p = [500000, rng.randint(529000-e, 500000)][(i//4) % 2]
        q = p+e
        if not (512000 <= max(x+w, y+z) <= q+210 and
                y+w <= 600000 and (w <= 365000 or y+w <= q+500)):
            continue
        if min(x+w, y+z) > p+110:
            continue
        cases((x, y, z, w, p, e), count)
    print("y, x+e, below .3442, outside, pair B, singleton B", count)
    assert min(count)


if __name__ == "__main__":
    main()
    run_lean(397, "FreeSlot", "WideFree")
