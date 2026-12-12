"""Difference coefficients for composite indices and exact exponent checks in note 307."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random
from check_296 import run_lean


def composite():
    out = Counter()
    for S, H, F in ((7,2,5), (8,5,3), (13,6,4), (17,4,7), (23,8,5)):
        hs = [j for j in range(-H,H+1) if j]
        norms = Counter()
        for s,t in product(range(S,2*S),repeat=2):
            g = gcd(s,t)
            data = Counter()
            for h,k in product(hs,repeat=2):
                y = h*t-k*s
                if not y:
                    out["zero"] += 1
                    continue
                assert y % g == y % gcd(h,k) == 0
                data[y] += 1
                out["nonzero"] += 1
            for y,r in data.items():
                assert r*max(s,t) <= 2*H*g+max(s,t)
                if H*g > S:
                    assert r*S <= 3*H*g
                    out["large_gcd"] += 1
                else:
                    assert r <= 3
                for f in range(1,F+1):
                    norms[s*t, abs(y*f)] += r
        blocks = Counter()
        for (z, y), a in norms.items():
            K = 1 << (y.bit_length()-1)
            blocks[K] += a*a
        for K, v in blocks.items():
            # Finite examples only. The estimate in the note allows A^epsilon.
            assert v < 8000*S*H*K
            out["dyadic"] += 1
    return out


def triplets():
    rng = Random(307)
    out = Counter()
    # Use units of 1/100000. Sums keep all four/five decimal endpoints exact.
    def evaluate(r,t,w,p,e,d):
        q, n = p+e, r+t+w
        assert 52500 <= q <= 53125 and p <= 48600 and e <= 6250
        assert r <= t <= w and 51400 <= n <= 53175
        B = t+w
        if B > 37750 and r+w <= 37750:
            B = r+w
            out["change"] += 1
        a,f = (r,14380) if B >= 34260 else (t,15400)
        assert 14400 <= a <= 19400 and a-f >= 20 and B+f-p >= 40 and 3*f < p
        if 2*d > p or d < f:
            return
        if d <= q-B+20:
            b,s = B,d+e
            assert 96*(b+q+4*s)+700000+128*max(0,25000-s) <= 96*198300
            out["inner"] += 1
        elif B <= 37750 or d <= 20300:
            b,s = B,d
            assert 64*(b+q+3*s+25000)+700000 <= 64*199800
            out["middle"] += 1
        else:
            b,s = r+t+e,d
            assert r+w > 37750 and 28800 <= r+t <= 30850
            assert 64*(b+q+3*s+25000)+700000 <= 64*199100
            out["last"] += 1
        assert b+s-q >= 20 and 2*b+s <= 99800 and 2*b+q+2*s <= 180000
        out["small_H"] += 7*(2*b+3*s-100000) > 32*(b+s+q-100000)
    for r,t,w in ((14400,19200,19300),(15000,15200,22950),(17132,17133,17135),
                  (14400,14400,24375),(15000,18650,16500+3000)):
        for p,q in [(46251,52501),(46875,53125),(48600,53125),(48600,52501)]:
            for d in (14380,15400,17200,20300,20301,p//2):
                evaluate(r,t,w,p,q-p,d)
    for _ in range(90000):
        n = rng.randint(51400,53175)
        r = rng.randint(14400,n//3)
        t = rng.randint(r,(n-r)//2)
        w = n-t-r
        q = rng.randint(52501,53125)
        p = rng.randint(q-6250,48600)
        evaluate(r,t,w,p,q-p,rng.randint(14380,p//2))
    assert min(out["last"],out["middle"],out["inner"],out["change"]) > 0
    return out


if __name__ == "__main__":
    print(composite(), triplets(), flush=True)
    run_lean(307, "TripleUpperRange")
