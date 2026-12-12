"""Check (9) of note 329 and compile the two real-variable covers."""
from cmath import exp
from math import gcd, pi
from random import Random
from check_296 import run_lean


def phase(t, c):
    return exp(2j*pi*(t % c)/c)


def arithmetic():
    rng = Random(329)
    seen = [0]*5
    for _ in range(70000):
        a = rng.choice([3, 5, 7, 11])
        p, u = rng.choice([13, 17, 19, 23]), rng.randint(1, 31)
        e2 = rng.choice([2, 13, 17, 11, 6, 14, 15, 22, 35])
        c0, j = rng.randint(2, 77), rng.randint(-500, 500)
        c = c0*e2
        if gcd(a, c*p) != 1:
            continue
        # The real weight gives the Fourier coefficient at j/(ac).
        # Check the whole CRT class before summing over units.
        d0 = c*pow(p*e2, -1, a) % a
        assert d0 == (c0*pow(p, -1, a)) % a
        z = rng.randrange(1, c)
        if gcd(z, c) != 1:
            continue
        d = a*z+c*(d0*pow(c, -1, a) % a)
        assert d % a == d0 and d % c == (a*z) % c
        k = rng.randint(-999, 999)
        first = phase(a*k*pow(d, -1, c), c)*phase(j*d, a*c)
        last = phase(k*pow(z, -1, c)+j*z, c)*phase(j*pow(p*e2, -1, a), a)
        assert abs(first-last) < 1e-10
        for i, ok in enumerate((True, gcd(a, j) > 1, gcd(c0, e2) > 1, j < 0, gcd(u, c) == 1)):
            seen[i] += int(ok)
    return seen


def grid():
    # Integers in units of 10^(-6). Retain only the log-linear constraints (5).
    n = pair = 0
    rng = Random(1336329)
    for _ in range(180000):
        q = rng.randrange(549500, 562501)
        w = rng.randint((q+1)//2-62600, (q+62900-200000)*5//9)
        if _ % 5 == 0:
            q = rng.randint(562445, 562500)
            w = rng.randint((q+1)//2-62600, 219100)
        low = (1000000+w-2*q-300+2)//3
        rho = rng.randint(55000, 62500)
        if _ % 5 == 0:
            rho = rng.randint(62480, 62500)
        hi = min(51000, (2000000+3*w)//5-q+rho)
        if low > hi:
            continue
        f = rng.randint(low, hi)
        y0, y1 = (f+q-rho-w+1)//2, (1000000-f-q+rho)//3
        if y0 > y1:
            continue
        y = rng.randint(y0, y1)
        h = 2*q+f-1000000
        s = y+rho
        r = s-h
        a = max(12000, 2*f+h-s+500)
        g = f-a
        assert 2*f+h-a-s <= -500 and 6000 <= g <= 32000
        n += 1
        pair += int(f <= 31350)
        cn2 = 2*(2*q-rho-2*h+a-s-500000)-g
        assert cn2 == 2*(2*(q+f-s)-2*rho-2*h-2*f+a-s)-max(0, 1000000+g-4*s-2*rho)
        T = a+h-rho
        def test(x, margin):
            assert x*2 <= (cn2-2*margin)*64
        def check_switch(x, margin):
            test(64*(x+g)+7*max(0, T-x-3*g), margin)
        check_switch(2*a+r-h, 34000)
        check_switch(3*a+r-y, 8800)
        for x, m in ((a, 10000), (3*a-rho, 1700), (T-2*rho+max(0, h-y), 17000),
                     (T+h-rho+2*(f-y), 23000)):
            test(64*x, m)
        z = a+r-2*rho
        test(64*z+7*max(0, T-z), 50000)
        if f <= 31350:
            z = a+r-61000
            test(64*z+7*max(0, T-z), 9800)
    assert n and pair
    return n, pair


if __name__ == '__main__':
    print(arithmetic(), grid(), flush=True)
    run_lean(329, 'SixComplement', 'SixLowerSwitch')
    run_lean('329b', 'CrossedRightFactor', 'SixCrossedRange')
