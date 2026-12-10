# Claude 065: exact exponent check that the box used by Codex 186-251 lies inside the range of 185 (1).
# Units are exponents of A.  185 (1) uses Fouvry (C.2) through 182 with short prime u = P^-(a).
# Its two conditions are  b^2 e <= A^(1-2eps)  and  b^7 e^8 u^5 <= A^(4-eta_F).
from fractions import Fraction as F

t_hi, eta_hi, mu_hi = F(450, 1000), F(59, 1000), F(74, 1000)
t_lo, eta_lo, mu_lo = F(449, 1000), F(58, 1000), F(73, 1000)

worst = 7 * t_hi + 8 * eta_hi + 5 * mu_hi
print('worst 7t+8eta+5mu over the box:', worst, float(worst))
print('margin below 4:', float(4 - worst))
print('worst 2t+eta:', float(2 * t_hi + eta_hi))

# lower bound for the moving limit W_b(a) on the box, for several eta_F
for etaF in (F(1, 400), F(1, 1000), F(1, 10000)):
    w = (4 - etaF - 7 * t_hi - 5 * mu_hi) / 8
    print('eta_F =', etaF, ' min exponent of W_b(a):', float(w), ' markers end at', float(eta_hi))

# F_b = sqrt(A)/(b L^D): exponent range on the box
print('F_b exponent range:', float(F(1, 2) - t_hi), float(F(1, 2) - t_lo))

# the check printed in 186 with the sieve divisor d <= A^(1/2000)
print('186 check:', float(5 * mu_hi + 7 * t_hi + 8 * (eta_hi + F(1, 2000))))

# the genuinely critical divisors of the same box are e > W_b(a), i.e. e in (A^0.0599.., U]
U = F(1, 16)
print('critical e on this box: exponents in (', float((4 - 7 * t_hi - 5 * mu_hi) / 8), ',', float(U), ']')
