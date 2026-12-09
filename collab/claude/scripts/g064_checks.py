# Note 064: numerical checks of the algebra (FR phase identity for q = r p, CRT split,
# lemma G Cauchy expansion and reciprocity, size of incomplete Kloosterman sums).
# Run: python3 -I g064_checks.py
# Part 1: FR phase identity for q = r p in the case delta = d = 1, and the CRT split of its first term.
# All checks compare phases modulo 1 using exact rationals.
from fractions import Fraction as F
from math import gcd
import random

def inv(x, m):
    return pow(x % m, -1, m)

def frac1(x):
    # x mod 1 as Fraction in [0,1)
    return x - (x.numerator // x.denominator)

primes = [p for p in range(1000, 3000) if all(p % d for d in range(2, int(p**0.5) + 1))]
sqfree = [s for s in range(2, 60) if all(s % (d*d) for d in range(2, 8))]
random.seed(1)

def crt_solution(a, n1, q1, n2, q2):
    # m0 mod q1*q2 with m0*n1 = a mod q1, m0*n2 = a mod q2 (q1, q2 coprime)
    r1 = a * inv(n1, q1) % q1
    r2 = a * inv(n2, q2) % q2
    Q = q1 * q2
    return (r1 * q2 * inv(q2, q1) + r2 * q1 * inv(q1, q2)) % Q

bad = 0
tested = 0
for trial in range(3000):
    p1, p2 = random.sample(primes, 2)
    s1, s2 = random.sample(sqfree, 2)
    if gcd(s1, s2) != 1:
        continue
    q1, q2 = s1 * p1, s2 * p2
    n1, n2 = random.randint(2, 40), random.randint(2, 40)
    if n1 == n2 or gcd(n1, n2) != 1 or gcd(n1, q1) != 1 or gcd(n2, q2) != 1 or gcd(n1, q2) != 1 or gcd(n2, q1) != 1:
        continue
    a = random.randint(10**6, 10**7)
    if gcd(a, q1 * q2) != 1:
        continue
    h = random.randint(1, 500)
    tested += 1
    m0 = crt_solution(a, n1, q1, n2, q2)
    lhs = frac1(F(h * m0, q1 * q2))
    # FR (47)-(48) shape with gamma = d = d1 = 1:
    # h m0/(q1 q2) = a h (n1-n2) inv(n2 q1 mod n1 q2)/(n1 q2) + a h/(n1 q1 q2)  (mod 1)
    t1 = F(a * h * (n1 - n2) * inv(n2 * q1, n1 * q2), n1 * q2)
    t2 = F(a * h, n1 * q1 * q2)
    rhs = frac1(t1 + t2)
    if lhs != rhs:
        bad += 1
    # CRT split of the first term on modulus n1*s2*p2 into p2 and (n1*s2):
    Y = a * h * (n1 - n2) * inv(n2 * q1, n1 * q2)
    c1 = frac1(F(Y * inv(n1 * s2, p2), p2) + F(Y * inv(p2, n1 * s2), n1 * s2))
    if c1 != frac1(t1):
        bad += 1
    # mod p2 part equals a h (inv(n2) - inv(n1)) inv(s1 s2 p1) / p2  (all inverses mod p2)
    mp2 = frac1(F(a * h * ((inv(n2, p2) - inv(n1, p2)) % p2) * inv(s1 * s2 * p1, p2), p2))
    if mp2 != frac1(F(Y * inv(n1 * s2, p2), p2)):
        bad += 1
print('phase identity: tested', tested, 'cases, mismatches', bad)
# Checks for lemma G (note 064):
# (1) Cauchy expansion: h*inv(n2 b1 c1) - h2*inv(n2 b1 c1p) == (h c1p - h2 c1) * inv(n2 b1 c1 c1p)  (mod n1 q2)
# (2) reciprocity: theta*Delta*inv(D)/(n1 q2) == -theta*Delta*inv(n1 q2)/D + theta*Delta/(D n1 q2)  (mod 1)
# (3) incomplete Kloosterman sums of length Q < D: max |sum| / sqrt(D) stays O(log D)
from fractions import Fraction as F
from math import gcd, sqrt, log, cos, sin, pi
import random
random.seed(7)
def inv(x, m): return pow(x % m, -1, m)
def frac1(x): return x - (x.numerator // x.denominator)
bad1 = bad2 = 0; n_ok = 0
for _ in range(4000):
    n1, n2 = random.randint(2, 30), random.randint(2, 30)
    b1, c1, c1p = random.randint(50, 400), random.randint(5, 60), random.randint(5, 60)
    q2 = random.randint(500, 3000)
    mod = n1 * q2; D = n2 * b1 * c1 * c1p
    if gcd(mod, D) != 1: continue
    h, h2 = random.randint(1, 99), random.randint(1, 99)
    theta = random.randint(-10**6, 10**6)
    lhs = (h * inv(n2 * b1 * c1, mod) - h2 * inv(n2 * b1 * c1p, mod)) % mod
    rhs = ((h * c1p - h2 * c1) * inv(D, mod)) % mod
    bad1 += (lhs != rhs)
    Delta = h * c1p - h2 * c1
    a = frac1(F(theta * Delta * inv(D, mod), mod))
    b = frac1(F(-theta * Delta * inv(mod, D), D) + F(theta * Delta, D * mod))
    bad2 += (a != b); n_ok += 1
print('tested', n_ok, 'cases; expansion mismatches', bad1, '; reciprocity mismatches', bad2)
worst = 0
for _ in range(60):
    D = random.randint(20000, 60000); Q = random.randint(D // 20, D // 2)
    m = random.randint(1, D - 1)
    re = im = 0.0
    for q in range(Q, 2 * Q):
        if gcd(q, D) == 1:
            ang = 2 * pi * (m * inv(q, D) % D) / D
            re += cos(ang); im += sin(ang)
    r = sqrt(re * re + im * im) / (sqrt(D) * log(D) * (gcd(m, D) ** 0.5))
    worst = max(worst, r)
print('max |sum_{q~Q} e(m inv(q)/D)| / (sqrt(D) log D (m,D)^(1/2)) over 60 trials: %.3f' % worst)
