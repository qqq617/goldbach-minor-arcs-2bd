# Claude 097: independent check of the finite-orthogonality identity behind astra 586 (2)
# sum over X mod ur with (X,u)=1 of Omega_u(A Xbar) e_ur(k X Qbar)
#   = r [r divides k] sum_{|h|<J} lambda_h Kl(A h, (k/r) Qbar; u)
import cmath, math, random
from math import gcd
def md(a, b):
    return divmod(a, b)[1]
def e(t):
    return cmath.exp(2j * math.pi * t)
def kl(a, b, u):
    return sum(e(md(a * pow(x, -1, u) + b * x, u) / u) for x in range(1, u + 1) if gcd(x, u) == 1) if u > 1 else 1
random.seed(5)
worst = 0.0; cases = 0; withcommon = 0
while cases < 300:
    u = random.randint(2, 30); r = random.randint(1, 12); c = u * r
    Q = random.randint(2, 400)
    if gcd(Q, c) != 1:
        continue
    A = random.randint(1, 500); J = random.randint(1, 6)
    k = random.choice([r * random.randint(-20, 20), random.randint(-60, 60)])
    if k == 0:
        continue
    Qc = pow(Q, -1, c)
    lam = {h: (J - abs(h)) / J ** 2 for h in range(-J + 1, J)}
    def Om(y):
        return sum(lam[h] * e(md(h * y, u) / u) for h in lam)
    lhs = sum(Om(A * pow(X, -1, u)) * e(md(k * X * Qc, c) / c) for X in range(c) if gcd(X, u) == 1)
    if md(k, r) == 0:
        Qu = pow(Q, -1, u) if u > 1 else 0
        rhs = r * sum(lam[h] * kl(A * h, (k // r) * Qu, u) for h in lam)
    else:
        rhs = 0
    worst = max(worst, abs(lhs - rhs)); cases += 1
    withcommon += gcd(u, r) > 1 or gcd(A, u) > 1
print('cases', cases, 'with (u,r)>1 or (A,u)>1', withcommon, 'max abs error', worst)
# Fejer positivity on the actual row: |i l / u| <= J P/u <= 1/8 gives real part >= 1/sqrt 2 for each term
print('cos(2 pi / 8) =', round(math.cos(2 * math.pi / 8), 6))
# exponents quoted in 581 and 586 at the first box (ranges from 534 (1))
z_hi, s_lo = .29005, .29989
print('S/N exponent lower bound', round(s_lo - z_hi, 6), ' 2h-sigma upper bound .005285 = exceptional-set exponent in 581')
