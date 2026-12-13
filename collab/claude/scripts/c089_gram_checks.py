# Numeric sanity checks for Claude 089 (review of codex 372 and 373). Not a proof.
# Run: python3 c089_gram_checks.py
import numpy as np


def recursion(a, b, n):
    r = [1.0, a / (1 + b)]
    while len(r) < n:
        r.append(a * r[-1] - b * r[-2])
    return r


def check_symbol_and_eigen(trials=4000, seed=5):
    rng = np.random.default_rng(seed)
    worst_id, worst_sym, worst_eig = 0.0, 1e9, 1e9
    for _ in range(trials):
        p = int(rng.choice([2, 3, 5, 7, 11, 13, 101]))
        if rng.random() < .2:
            b, a = 0.0, rng.uniform(-1, 1) / np.sqrt(p)
        else:
            b = 1.0 / p
            if rng.random() < .3:
                al = p ** rng.uniform(-7 / 64, 7 / 64)
                a = (al + 1 / al) / np.sqrt(p)
            else:
                a = 2 * np.cos(rng.uniform(0, np.pi)) / np.sqrt(p)
        r = recursion(a, b, 200)
        th = np.linspace(0, 2 * np.pi, 61)
        z = np.exp(1j * th)
        series = np.array([r[0] + 2 * sum(r[m] * np.cos(m * t) for m in range(1, 200)) for t in th])
        closed = (1 - b) * ((1 + b) ** 2 - a * a) / ((1 + b) * np.abs(1 - a * z + b * z * z) ** 2)
        worst_id = max(worst_id, float(np.max(np.abs(series - closed))))
        worst_sym = min(worst_sym, float(closed.min()))
        for e in (1, 2, 4, 8):
            G = np.array([[r[abs(i - j)] for j in range(e + 1)] for i in range(e + 1)])
            worst_eig = min(worst_eig, float(np.linalg.eigvalsh(G).min()))
    print('symbol identity max error', worst_id)
    print('min symbol', worst_sym, 'min Gram eigenvalue', worst_eig)
    p = 2
    print('Kim-Sarnak ratio at p=2', (p ** (7 / 64) + p ** (-7 / 64)) / (p ** .5 + p ** -.5))


def check_rankin_selberg(trials=200, seed=1):
    # r_j against p^(-j/2) N_j / N_0, N_j = sum_m lambda(p^(j+m)) conj(lambda(p^m)) p^(-m)
    rng = np.random.default_rng(seed)
    worst = 0.0
    for _ in range(trials):
        p = int(rng.choice([2, 3, 5, 7, 13]))
        al = np.exp(1j * rng.uniform(0, np.pi)) if rng.random() < .5 else p ** rng.uniform(-7 / 64, 7 / 64) + 0j
        lam = lambda m: sum(al ** (m - 2 * i) for i in range(m + 1))
        N = lambda j: sum(lam(j + m) * np.conj(lam(m)) * p ** (-m) for m in range(400))
        r = recursion(lam(1).real / np.sqrt(p), 1 / p, 8)
        for j in range(7):
            worst = max(worst, abs(p ** (-j / 2) * N(j) / N(0) - r[j]))
    print('Rankin-Selberg local ratio vs recursion, max error', worst)


def exponents_373():
    Rs, R0, R1 = .3525, .30, .3522
    U0 = 4 / 17
    rows = [
        ('large U const R*^2/S', 2 * Rs - 1),
        ('large U const R* R/S', Rs + R1 - 1),
        ('large U const R*^2 R^2/S^2', 2 * Rs + 2 * R1 - 2),
        ('large U count R*^2/U^3', 2 * Rs - 3 * U0),
        ('short length R*^4 R/S^2', 4 * Rs + R1 - 2),
        ('short const R*^4/(S v^2), v>=S^(7/34)', 4 * Rs - 1 - 2 * 7 / 34),
        ('short rest R*^4/(R^2 S)', 4 * Rs - 2 * R0 - 1),
        ('short rest v R*^2/S, v<S^(7/34)', 7 / 34 + 2 * Rs - 1),
        ('sec4 ratio 1', .0004 + 10 * Rs + 2 * U0 - 4),
        ('sec4 ratio 2', .0002 + 2 * Rs + 2 * R1 - 2),
        ('sec4 ratio 3', .0002 + 4 * Rs + U0 - 2),
        ('sec4 ratio 4', .0002 + 6 * Rs + 2 * U0 - 2 * R0 - 2),
    ]
    for name, val in rows:
        print(' ', name, round(val, 5), 'ok' if val < 0 else 'FAIL')


if __name__ == '__main__':
    check_symbol_and_eigen()
    check_rankin_selberg()
    print('373 exponents (log_S, worst case over the stated ranges):')
    exponents_373()
