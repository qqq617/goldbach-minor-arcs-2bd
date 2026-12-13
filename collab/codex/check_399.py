"""Exact integer checks for the right divisor and larger split factor in 398–399."""
from collections import Counter
from random import Random

from check_296 import run_lean

# Six units per millionth keep p/3, p/2 and w/2 exact.
U = 6
A = 10**6*U


def test_split(b, s, q, seen):
    f = b+s-q
    h = 2*q+f-A
    assert s <= A//4 and f >= 150*U and 2*b+s <= 999800*U
    assert b+q <= 995000*U and 2*b+q+2*s <= 1999900*U
    old = 96*(b+q+4*s)+7*A+128*max(0, A//4-s)
    if old > 96*1999800*U:
        assert 3*f <= s <= 2*h
        assert 17*(b+q+4*s+2*max(0, A//4-s))+max(0, 11*s-17*h) <= 17*1999900*U
        seen["new spectral"] += 1


def single(s, f, q):
    h = 2*q+f-A
    assert 187300*U <= s <= 279000*U and f >= 150*U
    assert 3*f+2*q-s <= 999800*U
    assert 2*(q+f)+3*s <= 2*999800*U and 4*q+5*f+2*s <= 4*749800*U
    assert 58000*U <= h and f <= 74000*U and q+f <= 614000*U
    assert 2*h-q <= -150000*U
    assert 64*(q+2*f)+32*(s+h)+7*A <= 64*979000*U
    assert (134*(4*q+4*f+6*s+max(0, A+f-4*s)) +
            4*max(0, 10*s-27*h, 20*s-67*h) <= 536*999800*U)


def cell(x, y, w, p, e, seen, rng):
    x, y, w, p, e = (a*U for a in (x, y, w, p, e))
    q = p+e
    z = A-x-y-w
    if not (139380*U <= x <= y <= z <= w <= 418000*U and w >= 374600*U and
            529000*U <= q <= 562500*U and y+w <= q+500*U):
        return False
    b, c = sorted((x+y, z))
    if c > 354600*U:
        return False
    inside = (148000*U <= x <= 152000*U and 158000*U <= y <= 162000*U and
              395000*U <= w <= 402000*U)
    t = min(y, p//3)
    d0, d1 = t-500*U, min(q-w, p-c)+150*U
    v0 = w-139380*U
    ok = (max(2*w-c+p, 2*(c+e)-b+p) <= 999500*U and
          2*(b+e)+p//2 <= 999650*U and y+w//2+d0 >= p+150*U and
          2*x+3*(d1+e) <= 999450*U and 2*v0+2*p-3*d0-e <= 999800*U and
          2*p+5*v0-2*d0 <= 2*999800*U and 4*p+7*v0-5*d0-e <= 4*749800*U)
    assert ok or not inside
    if not ok:
        seen["outside"] += 1
        return False
    seen["inside" if inside else "other valid"] += 1
    assert w+100*U <= 3*139380*U and w < 4*133600*U
    f = x+e
    assert q-w+200*U <= f <= 300000*U
    assert 3*f+q-w+2*max(0, A//4-f)+max(0, f+2*w-A) <= 999800*U
    assert 3*(t-300*U) < p
    for t0 in (0, t-250*U, y-e-200*U, y-e-200*U+1):
        if 0 <= t0 <= t-250*U:
            T = y if y >= t0+e+200*U else y+e
            assert T-t0-e >= 200*U
            assert 3*T+e+t0+max(0, A//2-2*T)+max(0, T+2*p-2*t0-A) <= 995700*U
    ds = {d0, p//2, rng.randint(d0, p//2)}
    for cut in (d1, p+150*U-c, p+150*U-b):
        ds.update((cut-1, cut, cut+1))
    for d in sorted(ds):
        if not d0 <= d <= p//2:
            continue
        if d1 <= d:
            if b+d >= p+150*U:
                beta, tag = b+e, "B+e"
            elif c+d >= p+150*U:
                beta, tag = c+e, "C+e"
            else:
                beta, tag = w, "W"
            seen[tag] += 1
            test_split(beta, d, q, seen)
        if d <= d1:
            vs = {w//2, v0, rng.randint(w//2, v0)}
            for cut in (d+e+150*U, p+150*U-x-d):
                vs.update((cut-1, cut, cut+1))
            for s in sorted(vs):
                if not w//2 <= s <= v0:
                    continue
                if s >= d+e+150*U:
                    single(s, s-d-e, q)
                    seen["single"] += 1
                if s <= d+e+150*U:
                    a0 = x if x+s+d >= p+150*U else y
                    test_split(a0+s, d+e, q, seen)
                    seen["x+s" if a0 == x else "y+s"] += 1
    return True


def main():
    rng = Random(398399)
    seen = Counter()
    assert cell(150000, 160000, 400000, 500000, 62500, seen, rng)
    assert not cell(150000, 150000, 410000, 500000, 62500, seen, rng)
    for i in range(64000):
        if i % 8 == 0:
            x, y = rng.randint(148000, 152000), rng.randint(158000, 162000)
            w = rng.randint(395000, 402000)
        else:
            x, y = sorted((rng.randint(139380, 184000), rng.randint(139380, 184000)))
            w = rng.randint(374600, 418000)
        p, e = ((500000, 62500) if i % 3 else
                (rng.randint(468000, 500000), rng.randint(29000, 62500)))
        cell(x, y, w, p, e, seen, rng)
    print(dict(seen))
    for tag in ("inside", "other valid", "outside", "B+e", "C+e", "W",
                "single", "x+s", "y+s", "new spectral"):
        assert seen[tag], tag


if __name__ == "__main__":
    main()
    run_lean(399, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "FreeSlot", "SplitLargest")
