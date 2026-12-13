# Exponent checks for Claude 090 (review of codex 361, 362, 363, 368). Not a proof.
# All quantities are log_S exponents. Run: python3 c090_upstream_exponents.py
import itertools


def grid(lo, hi, n):
    return [lo + (hi - lo) * k / n for k in range(n + 1)]


def check_361_368():
    print('361 / 362 / 368 exponent claims (worst case over R* <= 6/17, U <= 4/17, R in [2/7, 1/2]):')
    Rs, U = 6 / 17, 4 / 17
    rows = [
        ('361 (5)  5 R* + U - 2', 5 * Rs + U - 2),
        ('361 sec4 2 R* - 3 U (U >= 4/17)', 2 * Rs - 3 * U),
        ('362 sec5 4 R* + 1/2 - 2', 4 * Rs + .5 - 2),
        ('362 sec5 7/34 + 12/17 - 1', 7 / 34 + 12 / 17 - 1),
        ('368 (9) line3 4 R* + U - 2', 4 * Rs + U - 2),
        ('368 (9) line4 4 R* + 2 U - 2', 4 * Rs + 2 * U - 2),
    ]
    for name, val in rows:
        print('  ', name, round(val, 5), 'ok' if val <= 1e-12 else 'FAIL')


def one_pole_third_term(R_lo, Rs_hi, label):
    # Worst case of the third term of 363 (4) relative to W' after the first-switch kernel
    # sum_{Z,V} V^2 Z^-1 (1+V^2/Z)^-D, with v' = 1 (worst), Z <= L0 <= R*^2/d*^2.
    # route A (363 (5)-(6) with the factor V kept): exponent L0/2 + 2X - W = 3 R* - 1 - delta.
    # combined with route B (b_2 | D_0): exponent (L0 + beta - R)/2 + 2 R* - 1, beta <= delta.
    worstA, worstAB = -9, -9
    for R, v, delta in itertools.product(grid(R_lo, min(.5, Rs_hi + .2), 60), grid(0, .7, 70), grid(0, .36, 36)):
        X = v + R
        if X > 1:
            continue
        Rstar = min(X, Rs_hi)
        if delta > Rstar:
            continue
        vstar = X - Rstar
        W = 1 + 2 * vstar
        L0 = 2 * Rstar - 2 * delta
        A = L0 / 2 + 2 * X - W
        beta = delta
        zstar = L0 + beta - R
        if zstar >= L0:
            AB = A
        elif zstar <= 0:
            AB = L0 + 2 * X - R - W + beta
        else:
            AB = zstar / 2 + 2 * X - W
        worstA, worstAB = max(worstA, A), max(worstAB, AB)
    print('  ', label, 'route A only:', round(worstA, 4), ' A and B combined:', round(worstAB, 4))


if __name__ == '__main__':
    check_361_368()
    print('363 one-pole third term, relative exponent after the kernel sum (must be < 0):')
    one_pole_third_term(.30, .3525, '373 range (R >= .30, R* <= .3525)')
    one_pole_third_term(2 / 7, 6 / 17, '361 range (R >= 2/7, R* <= 6/17)')
