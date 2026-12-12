"""Note 320. Direct integer convolutions, sorted left triples, Lean audit."""
from itertools import combinations_with_replacement
from collections import Counter
from check_296 import run_lean


def integer_checks(N=30000):
    counts = Counter()
    div = [[] for _ in range(N+1)]
    for d in range(1,N+1):
        for k in range(d,N+1,d):
            div[k].append(d)
    primes = [i for i in range(N+1) if len(div[i]) == 2]
    mu = [0]+[1]*N
    for p in primes:
        for m in range(p,N+1,p):
            mu[m] *= -1
        for m in range(p*p,N+1,p*p):
            mu[m] = 0
    mu2 = [sum(mu[d]*mu[e//d] for d in div[e]) for e in range(N+1)]
    for z in (2,3,5,7,11,20,31,50,80,101,160):
        for e in range(z+1, N+1):
            t = e
            for p in primes:
                if p > z:
                    break
                while t % p == 0:
                    t //= p
            g = e//t
            if g > z:
                continue
            if len(div[t]) not in (2,3,4):
                continue
            if len(div[t]) == 4 and div[t][1]**3 == t:
                continue
            small = sum(mu2[d] for d in div[e] if d <= z)
            tail = sum(mu2[d] for d in div[e] if e//d <= z)
            w2 = -sum((2 if d <= z else 1)*mu2[d] for d in div[e] if e//d > z)
            assert all((d <= z) == (g%d == 0) for d in div[e])
            assert small == mu[g] and tail == mu2[t]*mu[g]
            assert mu2[t] == 1+3*mu[t]
            assert w2 == -small-mu[e]+tail == 2*mu[e]
            counts[{2:'one prime',3:'square',4:'two different primes'}[len(div[t])]] += 1
            counts['small repeated factor'] += mu[g] == 0
    assert min(counts.values()) > 0
    return counts


def scale_checks():
    counts = Counter()
    # Units 10^-5, total equals 1. Include a mesh and exact endpoint ties.
    grid = list(range(13360,18901,200))+[15000,15625,16666,18900]
    for x,y,z,t,u in combinations_with_replacement(sorted(grid),5):
        w = 100000-x-y-z-t-u
        if not 21200 <= w <= 27200:
            continue
        for b,eta in ((48700,6250),(49200,6230),(50000,6250),(50000,4950)):
            q = b+eta
            n = x+y+w
            if t+u+w >= q+20:
                if u+w+q <= 99980:
                    counts['whole modulus t'] += 1
                    assert t+u+w <= 59920
                else:
                    counts['whole modulus u'] += 1
                    assert q+20 <= x+u+w <= 59920 and x+w+q <= 98100
                continue
            assert w <= 27118
            if n <= b+20:
                if x+z+w >= b+20:
                    r = x+z+w
                    counts['xzw'] += 1
                else:
                    r = y+z+w
                    counts['yzw'] += 1
                assert b+20 <= r <= 53330 and 3*r-b+2*eta-100000-w <= -800
                assert w <= 23300
                assert 192*(r+eta-100000+600)+288*w+700000+128*(25000-w) <= 0
            elif 2*w <= q-12520:
                assert n <= 53120 and y+eta <= 22610
                assert 3*n-b+eta-100000-y <= -20
                counts['low slot'] += 1
            else:
                counts['apply 319'] += 1
                assert n >= b+20 and n <= q+20
    for s in ('whole modulus t','whole modulus u','xzw','yzw','low slot','apply 319'):
        assert counts[s], s
    return counts


if __name__ == '__main__':
    print(dict(integer_checks()), flush=True)
    print(dict(scale_checks()), flush=True)
    run_lean(320, 'LowerSixDivisor', 'HalfDivisor')
