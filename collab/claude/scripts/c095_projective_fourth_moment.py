# Claude 095: independent checks for astra 514, 520-523, 528 (no code copied from astra)
# 1. orthogonal-lines identity 514 (1) for m = 5*7*11
# 2. lattice identity behind 520 (3): sum F w(R_C) = -(C/D) sum F w(R_D), D = m/(C V)
# 3. sampled fourth moment of T(c,x) over invertible x, compared with E0 = (MH)^2 + S^2
# 4. box II margins of 523 sec 4 at the corners, and the box I gap on the d axis of 528 (4)
import numpy as np, itertools
def md(a, b):
    return divmod(a, b)[1]
rng = np.random.default_rng(7)
def slopefun(s, H, phase):
    y = np.arange(s)
    hs = np.array([h for h in range(-s + 1, s) if h != 0 and abs(h) <= 3 * H])
    wts = np.exp(-(hs / H) ** 2) * np.exp(2j * np.pi * phase * hs / H)
    return (wts[None, :] * np.exp(-2j * np.pi * np.outer(y, hs) / s)).sum(1)
def Lval(b, s, c, x):
    c, x = np.broadcast_arrays(np.asarray(c), np.asarray(x))
    cm = np.mod(c, s)
    inv = np.zeros_like(cm)
    for r in range(1, s):
        inv[cm == r] = pow(r, -1, s)
    out = b[np.mod(np.mod(x, s) * inv, s)].astype(complex)
    out[cm == 0] = 0
    return out
# 1
ps = [5, 7, 11]; m = 385
bs = [slopefun(s, 2, rng.random()) for s in ps]
uu, vv = np.meshgrid(np.arange(m), np.arange(m), indexing='ij')
F = np.ones((m, m), complex); G = np.ones((m, m), complex)
for b, s in zip(bs, ps):
    F = F * Lval(b, s, uu, vv)
    G = G * Lval(b, s, vv, -uu)
Fh = np.fft.fft2(np.conj(F)).conj()
print('514 (1): max abs error', np.abs(Fh - m * G).max(), 'max abs value', np.abs(Fh).max())
# 2
def w(t):
    return (2 * np.pi * t * t - 1) * np.exp(-np.pi * t * t)
ps4 = [5, 7, 11, 13]; m4 = 5005
bs4 = [slopefun(s, 2, rng.random()).real for s in ps4]
for (C, V) in [(20.0, 3.0), (35.0, 2.0), (50.0, 4.0), (12.0, 7.0)]:
    D = m4 / (C * V)
    def side(T):
        cmax = int(7 * T) + 2; xmax = int(7 * T * V) + 2
        c = np.arange(-cmax, cmax + 1)[:, None]; x = np.arange(-xmax, xmax + 1)[None, :]
        Fv = np.ones((c.size, x.size))
        for b, s in zip(bs4, ps4):
            Fv = Fv * Lval(b, s, c, x).real
        return (Fv * w(np.sqrt(c * c + (x / V) ** 2) / T)).sum()
    l, r = side(C), side(D)
    print('520 lattice identity C', C, 'V', V, 'lhs', round(l, 9), 'rhs', round(-(C / D) * r, 9))
# 3
def primes(a, b):
    return [p for p in range(a, b) if all(md(p, q) for q in range(2, int(p ** .5) + 1))]
def moment(S, H, C, nc):
    P = primes(S, 2 * S); M = len(P)
    hs = np.arange(1, int(4 * H) + 1); wt = np.exp(-(hs / H) ** 2)
    t4 = 0.0; t2 = 0.0; n = 0
    for c in rng.integers(C, 2 * C + 1, size=nc):
        c = int(c); y = np.arange(c)
        Gc = 2 * (wt[None, :] * np.cos(2 * np.pi * np.outer(y, hs) / c)).sum(1)
        T = np.zeros(c)
        for s in P:
            if md(c, s):
                T += Gc[np.mod(y * pow(s, -1, c), c)]
        sel = np.gcd(y, c) == 1; sel[0] = False
        t4 += (T[sel] ** 4).sum(); t2 += (T[sel] ** 2).sum(); n += sel.sum()
    m2, m4 = t2 / n, t4 / n
    return M, m4 / m2 ** 2, m4 / ((M * H) ** 2 + S * S), 1 + S ** 3 * H / C ** 2
for S, H in [(100, 4), (100, 10), (200, 8)]:
    for C in [S * H, 4 * S * H, S * S, 4 * S * S]:
        M, kurt, r, pred = moment(S, H, C, 6 if C > 60000 else 30)
        print('S', S, 'H', H, 'C', C, 'M', M, 'm4/m2^2', round(kurt, 2), 'm4/E0', round(r, 2), '1+S^3H/C^2', round(pred, 2))
# 4
worst = [-9, -9, 9, -9]
for nu, wv, q in itertools.product([.28695, .28705], [.28965, .29580], [.5624, .5625]):
    f = nu + wv - q
    worst[0] = max(worst[0], 2 * nu + wv + 2 * q - 2)
    worst[1] = max(worst[1], nu + 3 * wv + 3 * q - 3)
    worst[2] = min(worst[2], f); worst[3] = max(worst[3], f)
print('523 box II: max 2h-w', round(worst[0], 5), 'max 3h-2nu', round(worst[1], 5), 'f range', round(worst[2], 5), round(worst[3], 5))
x, y, z, t0, pi, eta = .15, .26, .29, .30, .5, .0625
q = pi + eta
lo, hi = y - eta - .0001, pi - t0 + .00015
print('box I center: Y1 row needs d <=', round(lo, 5), ' T row needs d >=', round(hi, 5), ' gap width', round(hi - lo, 5))
for d in [lo, (lo + hi) / 2, hi]:
    print('  d', round(d, 5), 'Z row: f', round(z - eta - d, 5), '2h-sigma', round(2 * z + 3 * pi + 2 * eta - d - 2, 5), '3h-2nu', round(z + 6 * pi + 3 * eta - 3 * d - 3, 5))
print('Z row would need d >', round(2 * z + 3 * pi + 2 * eta - 2, 5), ' or z <', round((lo + 2 - 3 * pi - 2 * eta) / 2, 5))
