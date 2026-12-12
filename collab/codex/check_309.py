"""Complementary triples and all three modulus splittings in note 309."""
from collections import Counter
from random import Random
from check_296 import run_lean

A = 100000


def evaluate(X, p, e, out):
    x,y,z,t,u,w = X
    q, total, n = p + e, sum(X), t+u+w
    assert X == sorted(X) and A-1 <= total <= A
    assert 53125 <= q <= 54950 and p <= 50000 and 0 <= e <= 6250
    if x < 13790:
        assert 96*(6*x+2*q+30)+7*A <= 192*A
        out["mark"] += 1
        return
    if n >= q+20:
        r = max(0,2*n-t-A)+10
        h, f = n+q-A, n-q
        assert n <= 58630 and n-t+q <= 99790
        assert r >= 10 and f-r >= 10 and 2*n-t-A-r <= -10
        assert f+r <= n-t-20000 and h-t <= -20 and 2*(f-r-t)+h <= -6000
        assert 7*A+32*(n+q)+96*(t+r) <= 64*(A-920)
        assert 7*(A+h+t+r)+96*(t+r) <= 64*(50000-5000)
        out["move" if r > 10 else "fixed"] += 1
        return
    assert n <= 54970 and z >= 15009 and t <= 18324
    assert y-x <= 3452 and t-z <= 3320 and y+t+w >= 49999
    for U,V in [((y,t,w),(x,z,u)), ((x,t,w),(y,z,u)), ((x,z,w),(y,t,u))]:
        if sum(U) < sum(V):
            U,V = V,U
        a,m,s = sum(U),sum(V),min(U)
        if a > 51850:
            continue
        if m >= p+1:
            assert m <= 50000
            out["complement"] += 1
        else:
            # Covers the exponent conditions only. Logarithmically close
            # products are handled separately before choosing e.
            assert p >= A-a-2 and 3*a-p+e-A-s <= -130
            assert 192*(a+e-A+1900)+288*(s+e)+7*A+128*(25000-s-e) <= 0
            out["close"] += 1
        return
    b,c = z+w,x+y
    assert x+z+w >= 51850 and 35800 <= b <= 39961
    assert b-9941 <= c and 2*c <= A-b
    if b <= 38760:
        a, f = t,14800
        out["short"] += 1
    else:
        a,f = w,max(14800,q-b+20)
        assert f+e <= w-90 and f <= 16210
        out["long"] += 1
    assert 3*f <= p-70
    for j in (0,7000, f):
        if j <= 7000:
            assert 64*(2*a+25000+j+e+800)+7*A <= 64*A and j+e < a
        if j >= 7000:
            R = e if b <= 38760 else 0
            P = j+e-R
            assert P < a
            cost = (3*a+4*R+P+max(0,50000-2*(a+R))
                    +max(0,a+R+2*(p-j)-A))
            assert cost <= A-(4000 if R else 2000)
    for d in {f,q-b+10,q-b+11,99980-2*b,99981-2*b,p//2}:
        if d < f or 2*d > p:
            continue
        if d <= q-b+10:
            assert b <= 38760
            B,S = b,d+e
            bound = 199700
            out["inner"] += 1
        elif 2*b+d <= 99980:
            B,S = b,d
            bound = 199740
            out["middle"] += 1
        else:
            B,S = c+e,d
            assert B+S-q >= 78 and 2*B+S <= 99360
            bound = 198450
            out["end"] += 1
        assert B+S-q >= 10 and 2*B+S <= 99980 and 2*B+q+2*S <= 180400
        assert 96*(B+q+4*S)+7*A+128*max(0,25000-S) <= 96*bound


def samples():
    rng = Random(309)
    out = Counter()
    for q in [53125, 54500, 54950]:
        for p in [q-6250,50000]:
            for x in range(13360,16667,3):
                evaluate([x]*5 + [A-5*x],p,q-p,out)
                v = A-3*x
                evaluate([x]*3+[v//3]*2+[v-2*(v//3)],p,q-p,out)
    for i in range(70000):
        q = rng.randint(53126,54950)
        p = rng.randint(q-6250,50000)
        total = A-i%2
        base = rng.randint(13790,16200)
        cuts = [0]+sorted(rng.randint(0,total-6*base) for _ in range(5))+[total-6*base]
        X = sorted(base+b-a for a,b in zip(cuts,cuts[1:]))
        evaluate(X,p,q-p,out)
    for key in "mark move fixed complement close short long inner middle end".split():
        assert out[key] > 0
    return out


if __name__ == "__main__":
    print(samples(),flush=True)
    run_lean(309,"TripleUpperRange","SixComplementary")
