"""Exact tests of 007-008: exponent budget, prefix clipping and two separate supports."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, isqrt
from random import Random
from check_shift import divisors, factors, prefix, mu, floor_power

rng = Random(0x801041)
counts = Counter()


def check(condition, name, *inputs):
    if not condition:
        raise ArithmeticError((name, inputs))
    counts[name] += 1


def exponent_table():
    for b,e in product((F(111,256),F(11,25),F(12,25),F(1,2)),
                       (0,F(1,32),F(3,50),F(1,16))):
        p = b+e
        cap = F(4,5)-2*p/5
        c,t = b+cap-1,b/2-e
        check(F(23,40) <= cap <= F(401,640) and
              F(9,256) <= c < b/4 and t >= c+e+F(1,20), "break points")
        for beta in (F(9,16), cap-F(1,1000), cap-F(1,10**6)):
            eta = min(F(1,320), (cap-beta)/4)
            check(c+e+3*beta/2-1 <= -6*eta and p+beta/2-1 <= -F(3,20),
                  "adapted free interval")
            check(b-c+beta-1+eta <= -3*eta and p+beta-1-t <= -3*eta,
                  "adapted inner column")
            check(-2+p+2*beta+b/2 <= -F(3,80) and
                  -2+F(7,64)+F(1,4)+b+p+beta <= -5*eta, "adapted spectral budget")


def cutoffs():
    # Exact sigma=1/200 and X=2^200 or an adjacent integer. Clearing
    # powers in j <= X^(4/5-sigma/2)/(a*(b*max(e,X^sigma))^(2/5))
    # gives two integer inequalities with X^(319/80) and X^(1591/400).
    for X in (2**200-1,2**200,2**200+1,2**222+311,2**400):
        low,high = floor_power(X,111,256)+1,isqrt(X)
        U,D = floor_power(X,1,16),floor_power(X,1,4)
        plateau = floor_power(X,1,200)
        cap = floor_power(X,319,80)
        clip = floor_power(X,1591,400)
        target = floor_power(X,399,100)
        root_cap = floor_power(X,119,40)
        root_clip = floor_power(X,591,200)
        s = max(1,floor_power(X,1,2000))
        check(clip**400 <= X**1591 < (clip+1)**400, "direct root verification", X)
        for _ in range(55):
            a = rng.choice((U+1,2*U+1,D,rng.randint(U+1,D)))
            b = rng.choice((low,high,rng.randint(low,high)))
            e = rng.choice([1, plateau,plateau+1,U,rng.randint(1,U)])
            # Never take a floating root near a breakpoint.
            unit = a**5 * b**2
            def small(j):
                if e <= plateau:
                    return unit*j**5 <= clip
                return unit*j**5*e**2 <= cap

            # Equivalent to intersecting two integer prefixes.
            T = floor_power(min(clip,cap//(e*e))//unit,1,5)
            check(small(T) and not small(T+1), "adjacent cutoff labels",X,a,b,e,T)
            for j in {1,T-1,T,T+1}:
                hit = unit*j**5 <= clip and unit*j**5*e*e <= cap
                check(hit == small(j), "plateau split", a,b,e,j)
                if small(j):
                    # s=1, and s=2 when A permits it.
                    q = a*lcm(j,s)
                    check(q**5*(b*e)**2 <= target, "conductor cap",a,b,e,j)
                else:
                    check((a*j)**5*(b*e)**2 > clip,
                          "lower bound on retained marker", a,b,e,j)
            root = isqrt(X//a)
            if a**5*b**4 <= root_clip and a**5*(b*e)**4 <= root_cap:
                check(root <= T, "actual square root covered", a,b,e)
    for _ in range(3000):
        a,s,j,v = (rng.randint(1,125) for _ in range(4))
        if rng.randrange(3) == 1:
            v *= lcm(s,j)
        q = a*lcm(s,j)
        check((a*v%q == 0) == (v%s == 0 and v%j == 0)
              and q%a == q%s == q%j == (a*s*j)%q == 0, "actual left modulus")


def support():
    # Compare the coefficients of each log prime, so cancellation is exact.
    for v in range(2, 4001):
        fs = factors(v)
        if len(set(fs)) != len(fs):
            continue
        for d in sorted(d for d in {1,2,3,5,7,9,isqrt(v),v//max(fs),v-1} if 1 <= d < v):
            large = Counter(fs)
            for j in divisors(v):
                if 1 < j <= d and len(set(factors(j))) == 1:
                    large[factors(j)[0]] -= 1
            large = +large
            true = Counter(fs if len(fs) == 1 else ())
            remainder = Counter(p for p in fs if p > d and v > p)
            check(large == true+remainder, "prime power log decomposition", v,d)
            t = min(isqrt(v),d)
            val = prefix(v,t)
            eligible = (len(fs) > 1 and v//max(fs) > t
                        and (d*d < v or len(fs)%2 == 1))
            check(val == int(len(fs) == 1) + int(eligible)*val,
                  "alternative divisor support",v,d,t)
            if len(fs)>1:
                counts["only log support"] += int(bool(remainder) and val == 0)
                counts["only divisor support"] += int(not remainder and val != 0)
                counts["both supports"] += int(bool(remainder) and val != 0)
    check(all(counts[name] for name in ("only log support","only divisor support","both supports")),
          "supports are genuinely distinct")


if __name__ == "__main__":
    exponent_table()
    cutoffs()
    support()
    for key,size in sorted(counts.items()):
        print(f"{key} = {size:,}")
