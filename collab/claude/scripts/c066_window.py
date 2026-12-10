# Claude 066: the window for Fouvry (C.2) as used in Codex 182, and what it gives on the high segment H.
# Units: exponents of A (x = MN is A up to powers of L).  Modulus q = r s of size A^w, r the factor kept
# outside Cauchy (182 needs r > 2 max(s, N)), short left factor N = A^mu, margin eta (the eta of 182 (1)).
#   182 (1):  2 rho + sigma <= 1 - eta,   (5/4) mu + (7/4) rho + 2 sigma <= 1 - eta,   rho + sigma = w.
#   => window  max(5 mu + 8 w - 4 + 4 eta, w/2, mu) < rho <= 1 - w - eta,  nonempty iff 9 w + 5 mu < 5 - 5 eta.
# Critical conductor on every segment (178 (1)): b d with d in (U/Y^2, U], so w = t + 1/16.
from fractions import Fraction as F

ONE = F(1)
U = F(1, 16)


def window(w, mu, eta):
    lo = max(5 * mu + 8 * w - 4 + 4 * eta, w / 2, mu)
    hi = 1 - w - eta
    return lo, hi


def check_conditions(rho, w, mu, eta):
    sig = w - rho
    c1 = 2 * rho + sig <= 1 - eta
    c2 = F(5, 4) * mu + F(7, 4) * rho + 2 * sig <= 1 - eta
    c3 = rho > sig and rho > mu
    return c1 and c2 and c3


def frac_of_interval(lo, hi, a, b):
    # length of (a, b) inside (lo, hi), as a fraction of b - a
    x = max(lo, a)
    y = min(hi, b)
    return max(F(0), y - x) / (b - a)


print('1. Window algebra (exact):')
for (w, mu) in [(F(17, 32), F(0)), (F(17, 32), F(1, 20)), (F(9, 16), F(0)), (F(1, 2) + F(1, 100), F(1, 10))]:
    lo, hi = window(w, mu, F(0))
    ok = lo < hi
    mid = (lo + hi) / 2
    print('   w = {}, mu = {}: window ({}, {}], nonempty {}, 9w+5mu = {}, midpoint passes 182 (1): {}'.format(
        w, mu, lo, hi, ok, 9 * w + 5 * mu, check_conditions(mid, w, mu, F(0)) if ok else '-'))

print()
print('2. Where R = b sits at the critical conductor w = t + 1/16 (one sample (t, mu) per segment type):')
samples = [(F(29, 64), F(1, 20), 'L, covered by 185'),
           (F(11, 25), F(17, 200), 'L, critical (7t + 5mu > 7/2)'),
           (F(12, 25), F(1, 100), 'H'),
           (F(49, 100), F(0), 'H')]
for (t, mu, tag) in samples:
    w = t + U
    lo, hi = window(w, mu, F(0))
    if lo >= hi:
        pos = 'window empty'
    else:
        pos = 'inside' if lo < t <= hi else ('below' if t <= lo else 'above')
    print('   {}: t = {:.4f}, mu = {:.4f}: window ({:.4f}, {:.4f}], rho = t is {}'.format(
        tag, float(t), float(mu), float(lo), float(hi), pos))

print()
print('3. Thresholds in mu (largest mu that is covered), t in H = (15/32, 1/2]:')
print('   existing R = b (185 at e = U):      mu < (7/2 - 7t)/5, and needs t <= 15/32')
print('   G-C4 type II (b factored):           mu < (71/16 - 9t)/5')
print('   G-C4 type I (small Moebius part m, delta_m -> 0), outside the balanced band:')
print('      unswitched side needs mu < (9t - 4)/5; switched side with R = c/e needs mu < (7t - 49/16)/5,')
print('      switched side with R = (c/e) e1 (a divisor of e) needs mu < (9t - 4)/5')
T0, T1 = F(15, 32), F(1, 2)
rows = [F(0), F(1, 50), F(1, 25), F(1, 16), F(2, 25), F(1, 10), F(3, 20), F(1, 4)]
print('   mu      typeII   typeI(R=c/e)   typeI(with e1)    [share of t in (15/32, 1/2]]')
for mu in rows:
    t_II = (F(71, 16) - 5 * mu) / 9
    t_Ia = max((F(49, 16) + 5 * mu) / 7, (4 + 5 * mu) / 9)
    t_Ib = (4 + 5 * mu) / 9
    s_II = frac_of_interval(T0, t_II, T0, T1)
    s_Ia = frac_of_interval(t_Ia, T1, T0, T1)
    s_Ib = frac_of_interval(t_Ib, T1, T0, T1)
    print('   {:<7} {:6.3f}   {:12.3f}   {:14.3f}'.format(str(mu), float(s_II), float(s_Ia), float(s_Ib)))

print()
print('4. Corner of H where no factorization works for any mu (9 w >= 5 with w = t + 1/16):')
tc = F(5, 9) - U
print('   t >= {} = {:.5f}; share of the t-range of H: {:.3f}'.format(tc, float(tc), float((T1 - tc) / (T1 - T0))))

print()
print('5. Balanced type I pieces at e = U (smooth part r of b equal to c/e); in general the balance sits at e = A^(1 - 2t + delta_m):')
for t in [F(15, 32), F(61, 128), F(31, 64), F(71, 144), F(1, 2)]:
    dm = 2 * t - F(15, 16)
    w = t + U
    # every factorization: R contains r -> R^2 S >= r * (b d) = A ; R inside m d -> R < S
    rr = t - dm
    r2s = rr + w
    print('   t = {:.4f}: m ~ A^{:.4f}, r ~ c/e ~ A^{:.4f}, R = r gives 2 rho + sigma = {:.4f} (needs < 1)'.format(
        float(t), float(dm), float(rr), float(r2s)))

print()
print('6. Mirror check on L = (7/16, 15/32): existing 185 versus G-C1 (enlarging R by a divisor of d):')
for t in [F(7, 16), F(29, 64), F(15, 32)]:
    m185 = (F(7, 2) - 7 * t) / 5
    mC1 = (F(71, 16) - 9 * t) / 5
    print('   t = {:.4f}: 185 covers mu < {:.4f}; with R = b d1 up to mu < {:.4f}; gain {:.4f} = (15/16 - 2t)/5'.format(
        float(t), float(m185), float(mC1), float(mC1 - m185)))

print()
print('7. Quotient form: write A - n = q * s with the quotient s a single smooth variable of size A^s, so w = 1 - s.')
print('   Window becomes  max(4 + 5mu - 8s, (1 - s)/2, mu) < rho <= s - eta,  nonempty iff s > (4 + 5mu)/9.')
for (s, mu) in [(F(15, 32), F(0)), (F(4, 9), F(0)), (F(1, 2), F(1, 10)), (F(7, 16), F(1, 300))]:
    lo_q = max(4 + 5 * mu - 8 * s, (1 - s) / 2, mu)
    lo_w, hi_w = window(1 - s, mu, F(0))
    print('   s = {}, mu = {}: quotient-form window ({}, {}], agrees with section 1: {}'.format(
        s, mu, lo_q, s, lo_q == lo_w and s == hi_w))
print('   Check against 185: quotient k_c = c/e of size 1 - t - eta1, R = b of size t;')
print('   t > 4 + 5mu - 8(1 - t - eta1)  <=>  7t + 8 eta1 + 5mu < 4,  and  t <= 1 - t - eta1  <=>  2t + eta1 <= 1.')
ok = True
for (t, e1, mu) in [(F(29, 64), F(1, 20), F(1, 25)), (F(9, 20), F(3, 50), F(1, 20)), (F(11, 25), F(1, 16), F(1, 10))]:
    s = 1 - t - e1
    lo_q = max(4 + 5 * mu - 8 * s, (1 - s) / 2, mu)
    a1 = (lo_q < t <= s)
    a2 = (7 * t + 8 * e1 + 5 * mu < 4) and (2 * t + e1 <= 1) and (t > (1 - s) / 2) and (t > mu)
    ok = ok and (a1 == a2)
print('   185 condition recovered on samples: {}'.format(ok))
print('   Corner as a function of mu (k_c at e = U has size 15/16 - t; it fails to be a quotient once 15/16 - t <= (4 + 5mu)/9):')
for mu in [F(0), F(1, 300), F(1, 100), F(1, 50)]:
    tc_mu = F(15, 16) - (4 + 5 * mu) / 9
    share = frac_of_interval(max(tc_mu, T0), T1, T0, T1)
    print('   mu = {:<6}: corner t >= {:.5f}, share of the t-range of H {:.3f}'.format(str(mu), float(tc_mu), float(share)))
print('   Balanced band in quotient form: the two largest smooth right variables s1 >= s2 satisfy s1 - s2 < eta,')
print('   both lie in (4/9, 5/9), and the rest has size 1 - s1 - s2 < (1 - s1)/2, so no factor of the modulus fits.')

print()
print('8. Splitting the left prime p (Heath-Brown) gives a short left factor N = A^nu, nu > 0 fixed and small,')
print('   so the N >= x^nu branch of 182 (Fouvry C.2 itself, four divisor-bounded sequences) applies with mu = nu.')
print('   On L (t <= 15/32 - eps, eta1 <= 1/16) take R = b, S = e, quotient k_c = c/e of size s = 1 - t - eta1:')
worst = 7 * F(15, 32) + 8 * F(1, 16)
print('   max of 7t + 8 eta1 on L = {} = {:.5f} < 4, slack {} = 5 * {}'.format(worst, float(worst), 4 - worst, (4 - worst) / 5))
print('   so 7t + 8 eta1 + 5 nu + 4 eta < 4 holds on all of L once 5 nu + 4 eta < 7/32, and 2t + eta1 <= 1 - 2 eps.')
print('   Hence the L-critical rows exist only because the short factor P^-(a) is too large: mu > (4 - 7t - 8 eta1)/5 >= 7/160.')
for (t, e1) in [(F(7, 16), F(1, 16)), (F(29, 64), F(1, 16)), (F(15, 32) - F(1, 1000), F(1, 16)), (F(29, 64), F(1, 32))]:
    mumax = (4 - 7 * t - 8 * e1) / 5
    print('   t = {:.4f}, eta1 = {:.4f}: covered for every left piece with a sub-product in [A^nu, A^{:.4f}]'.format(
        float(t), float(e1), float(mumax)))
print('   Left pieces with no such sub-product (tau_k type): the part of p made of short Moebius pieces is < A^nu, and')
print('   every smooth piece of p exceeds A^mumax.  Two kinds of them are trivial:')
print('   (O1) a smooth piece >= q L^K, q = b e the right modulus: lattice-point count, error O(1) per (q, rest);')
print('   (O2) a smooth piece >= sqrt(A) L^D: use it as the quotient on the left; the left modulus is <= sqrt(A)/L^D, 052 (2).')
print('   tau_2 type pieces left over on L (p ~ l1 l2 with p >= A^(3/4) / L^C), up to powers of L:')
for (name, top) in [('with (O1) only', F(17, 32)), ('with (O1) and (O2)', F(1, 2))]:
    print('   {}: each smooth piece lies in (A^{}, A^{})'.format(name, F(3, 4) - top, top))
