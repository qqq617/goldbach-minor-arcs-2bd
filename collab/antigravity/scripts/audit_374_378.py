r"""Independent numerical and exact-rational stress-test suite for Codex 374-378
(Six-Prime Remainder Removal main-mode integration).

Standalone (Python 3.10+ stdlib only; does NOT import any script from goldbach-minor-arcs-2bd).
Checks:
1. 374 §2: Exact short-arc spacing multiplicity bound <= 2*tau(Dm).
2. 374 §3: All 8 large-D bounds on (.56, .75) and both bounds on [.75, 2], plus prime-divisor gap (.55, .756).
3. 375 §2,4,5: Single-zero-axis exponent, oldspace inequality X <= B*g1*sqrt(Q).
4. 376 §4: Continuous-spectrum saving sqrt(F/S) <= A^{-.10399}.
5. 377 §3: Unified Bessel differential operator ((z0*d/dz0)^2 + 16*pi^2*eps*Lam*y) J = eig * J
   across BOTH signs eps*y > 0 (J_{j0}, J_{2i*tau}) and eps*y < 0 (K_{2i*tau}).
6. 378 §4: Exponent savings for v0 >= S^{.0001} and T < S^{1.29}.
"""
from fractions import Fraction as F
from math import gcd, pi, sqrt


def tau(n):
    c = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            c += 2 if d * d != n else 1
        d += 1
    return c


def test_374_spacing_and_exponents():
    checks = 0
    max_ratio = 0.0
    for s in (1009, 2003):
        for v in (1, 2, 3):
            for Dm in (1, 6, 12, 15):
                R = 12
                if Dm * 2 * R >= s // 3:
                    continue
                arc = 1.0 / (6.0 * v * R * R)
                pts = []
                for r in range(-R, R + 1):
                    if r == 0 or gcd(abs(r), s) != 1:
                        continue
                    alpha = ((Dm * pow((v * r) % s, -1, s)) % s) / s
                    pts.append((alpha, r))
                for a0, _ in pts:
                    cnt = 0
                    for a1, _ in pts:
                        dist = abs(a1 - a0)
                        dist = min(dist, 1.0 - dist)
                        if dist <= arc:
                            cnt += 1
                    assert cnt <= 2 * tau(Dm), f"Multiplicity exceeded: {cnt} > 2*{tau(Dm)}"
                    max_ratio = max(max_ratio, cnt / (2 * tau(Dm)))
                    checks += 1

    # 374 §3 divisor gap (.55, .756) and all large-D bounds
    assert F(".55") < F(".56") and F(".75") < F(".53") + F(".226")
    bounds_mid = [
        -F(".56") / 2,                             # D^{-1/2}
        1 + F(".75") / 2 - F(".226") - F("1.29"),  # S*sqrt(D)/(d*T)
        F(".3522") + F(".75") / 2 - 1,             # R*sqrt(D)/S
        F(".3522") + F(".75") / 2 - F("1.29"),     # R*sqrt(D)/T
        F("1.3523") - F(".56") - 1,                # T/(D*S)
        -F(".226"),                                # 1/d
        F(".3522") + F("1.3523") - 2,              # R*T/S^2
        F(".3522") - 1,                            # R/S
    ]
    assert max(bounds_mid) <= F("-.02"), bounds_mid
    bounds_hi = [
        F(".3522") - F(".75") / 2,                 # R/sqrt(D)
        F("1.3523") + F(".3522") - F(".75") - 1,   # T*R/(D*S)
    ]
    assert max(bounds_hi) <= F("-.02"), bounds_hi
    return checks, max_ratio, float(max(bounds_mid)), float(max(bounds_hi))


def test_375_376_378_exponents():
    # 375 §2 single-zero-axis: g^3 Q^{-25/64} <= A^{-.01}, g>=1 => Q >= A^{.0256}
    exp_375_axis = F(-1, 300) - F(71, 192) * F(64, 2500)
    assert exp_375_axis < F("-.012"), exp_375_axis

    # 375 §5 oldspace inequality: g / (D*h1) <= g / gcd(g, D*h1)
    for g in (1, 6, 12, 30, 35):
        for Dh in (1, 2, 3, 4, 5, 6, 10, 15, 20):
            g1 = g // gcd(g, Dh)
            assert F(g, Dh) <= g1

    # 376 §4 continuous-spectrum saving: sqrt(F/S) <= A^{(.06272 - .2707)/2}
    exp_376_cont = (F(".06272") - F(".2707")) / 2
    assert exp_376_cont < F("-.10"), exp_376_cont

    # 378 §4 (7) savings
    assert F(".3522") - F(".3525") <= F("-.0001")
    assert F("1.29") - 1 - F(".304") == F("-.014")
    return float(exp_375_axis), float(exp_376_cont)


def test_377_bessel_operator():
    """Verify ((z0*d/dz0)^2 + 16*pi^2*eps*Lam*y) J = eig * J numerically via 4th-order stencil
    for Holomorphic J_{j0} (eps*y > 0), Maass J_{2i*tau} (eps*y > 0), and Maass K_{2i*tau} (eps*y < 0)."""
    def bessel_J_complex(nu, x, terms=55):
        val = (x / 2.0) ** nu
        term = val
        for m in range(1, terms):
            term *= -(x * x / 4.0) / (m * (m + nu))
            val += term
        return val

    def bessel_I_complex(nu, x, terms=55):
        val = (x / 2.0) ** nu
        term = val
        for m in range(1, terms):
            term *= (x * x / 4.0) / (m * (m + nu))
            val += term
        return val

    def check_op(func, eig, lam0, y, eps, z0=1.3):
        h = 1e-3
        def g(z):
            lam = lam0 / (z * z)
            x = 4.0 * pi * sqrt(lam * abs(y))
            return func(x)
        gp = (-g(z0 + 2*h) + 8*g(z0 + h) - 8*g(z0 - h) + g(z0 - 2*h)) / (12 * h)
        gpp = (-g(z0 + 2*h) + 16*g(z0 + h) - 30*g(z0) + 16*g(z0 - h) - g(z0 - 2*h)) / (12 * h * h)
        lam = lam0 / (z0 * z0)
        lhs = (z0 * z0 * gpp + z0 * gp) + 16.0 * pi * pi * eps * lam * y * g(z0)
        rhs = eig * g(z0)
        return abs(lhs - rhs) / max(1.0, abs(rhs))

    tau_val = 1.7
    err_hol = check_op(lambda x: bessel_J_complex(5, x), 25.0, lam0=0.4, y=0.7, eps=1)
    err_maass_pos = check_op(lambda x: bessel_J_complex(2j * tau_val, x), -4.0 * tau_val * tau_val, lam0=0.4, y=0.7, eps=1)
    err_maass_neg = check_op(
        lambda x: bessel_I_complex(2j * tau_val, x) - bessel_I_complex(-2j * tau_val, x),
        -4.0 * tau_val * tau_val, lam0=0.4, y=-0.7, eps=1,
    )
    assert max(err_hol, err_maass_pos, err_maass_neg) < 1e-9, (err_hol, err_maass_pos, err_maass_neg)
    return err_hol, err_maass_pos, err_maass_neg


if __name__ == "__main__":
    print("374:", test_374_spacing_and_exponents())
    print("375/376/378:", test_375_376_378_exponents())
    print("377 Bessel op errors:", test_377_bessel_operator())
    print("ALL 374-378 STRESS TESTS PASSED")
