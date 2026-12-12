"""Integer and rational checks for note 308. No spectral theorem is tested here."""
from collections import Counter
from random import Random
from fractions import Fraction as Q
from check_296 import run_lean

A = 100000
ZERO = Q(0)


def evaluate(X, p, q, hist):
    x,y,z,w = X
    if not (14400 <= x <= y <= z <= w <= y+z and 99999 <= sum(X) <= A):
        return
    e = q-p
    assert 52500 <= q <= 52900 and 0 <= e <= 6250 and p <= 50000
    first = x+w >= y+z
    n = max(x+w,y+z)
    s = x if first else y
    if n >= q+10 or min(x+w,y+z) >= p+1:
        hist['early'] += 1
        return
    D = 3*n-p+2*e-A
    assert min(p-47088,5812-e,58722-n-e,23266-D) >= 0
    def simple(v,t,b,r):
        assert 3*v-b+2*r-A-t <= -100
        assert (v+r+Q(3,2)*t-A+Q(7*A,192)+Q(2,3)*max(0,A//4-t)) <= -100
    def extended(v, a, r):
        h,f = v+q+r-A, v-q+r
        assert 23400 <= a <= 27100 and v+r <= 59000 and f >= 50
        assert 2*f+h-a <= -100 and Q(7*A,64)+f+Q(h,2)-a <= -10
        spec = v+r+Q(3*a,2)-A+max(0,A//4+Q(f,4)-a)
        spec += max(0,Q(10*a-27*h,134),Q(20*a-67*h,134))
        assert spec <= -350
    if n <= 51400:
        simple(n,s+e if s <= 19000 else s,p,e)
        hist['low'] += 1
        return
    if w >= 37750:
        assert x <= 15160 and w <= 38510
        assert w+x >= 51400 and w-2*x-Q(3*A,64) >= 2700
        hist['long'] += 1
        return
    if s >= 23400:
        extended(n,s,e)
        hist['high_s'] += 1
        return
    if D-s <= -100:
        simple(n,s,p,e)
        hist['diagonal'] += 1
        return
    if p >= 48600:
        simple(n,s+e if s <= 20600 else s,p,e)
        hist['high_p'] += 1
        return
    assert s <= 6*n+2*q-4*A+106 <= 23366
    wide = False
    if first:
        if x >= 20500:
            extended(z+w,z,0)
            hist['outer_alt'] += 1
            return
        a,B,F = x,w,max(14360,p-w+40)
        label = 'outer_switch'
    elif y+w >= q+10:
        simple(y+w,y,q,0)
        hist['middle_alt'] += 1
        return
    elif w >= 33275:
        a,B,F = y,w,15400
        label = 'middle_w'
    elif x+y <= 37750:
        a,B,F = (y,x+y,15200) if y <= 20500 else (x,x+y,14380)
        label = 'middle_pair'
    else:
        a,B,F = x,x+y,15200
        label = 'middle_wide'
        wide = True
    hist[label] += 1
    assert 14400 <= a <= 20500 and 14360 <= F <= 15700
    assert a-F >= 20 and 3*F+50 <= p and 3*a+4*e+F <= 99960
    for t in (7000,F):
        c = 3*a+4*e+t-A+max(0,50000-2*(a+e))+max(0,a+e+2*p-2*t-A)
        assert c <= -40
    if not wide:
        assert 31900 <= B <= 37750 and B+F-p >= 30
    pivot = p-w+30 if wide else q-B+20
    for d in (F,p//2,pivot-1,pivot,pivot+1):
        if d < F or 2*d > p:
            continue
        if wide:
            beta,tau = (B,d) if d <= pivot else (w+e,d)
        elif d > pivot:
            beta,tau = B,d
        elif B >= 33275:
            beta,tau = B,d+e
        else:
            beta,tau = B+e,d
        offset = max(0,25000-tau)
        assert beta+tau-q >= 20 and 2*beta+tau <= 99800
        assert 2*beta+q+2*tau <= 180000
        assert beta+q+4*tau+min(Q(7*A,64)+offset,Q(7*A,96)+Q(4*offset,3)) <= 199800
        hist['divisors'] += 1


def sweep():
    rng = Random(308)
    counts = Counter()
    for _ in range(110000):
        q = rng.randint(52501,52900)
        v = rng.randint(51000,q+9)
        p = rng.randint(max(q-6250,99999-v-1),50000)
        total = rng.randint(99999,A)
        if rng.randrange(2):
            x = rng.randint(14400,(total-v)//2)
            y = rng.randint(x,(total-v)//2)
            X = x,y,total-v-y,v-x
        else:
            y = rng.randint(17200,v//2)
            z = v-y
            w = rng.randint(z, max(z, min(z+500,total-v-14400)))
            X = total-v-w,y,z,w
        evaluate(X,p,q,counts)
    for q in (52501,52750,52900):
        for i in range(14400,23400,25):
            for v in (q-200,q-60,q+9):
                p = A-v+1
                evaluate([i,i,A-v-i,v-i],p,q,counts)
                evaluate([A-2*v+i,i,v-i,v-i],p,q,counts)
    evaluate((14420,18810,33380,33390),47810,52900,counts)
    assert min(counts[k] for k in ("outer_alt","outer_switch","middle_alt","middle_pair","middle_w",
                                    "middle_wide","long","high_s","diagonal")) > 0
    return counts


if __name__ == "__main__":
    print(sweep(), flush=True)
    run_lean(308, "ShortPrimeMiddlePair", "TripleUpperRange", "FourUpperRange")
