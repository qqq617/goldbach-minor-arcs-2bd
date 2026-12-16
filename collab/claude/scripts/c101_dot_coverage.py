# c101: independent re-check of the closed boxes claimed on the two dot branches (2026-12-16).
# Written from the criteria in astra 528 (1), 417 (2), 398 (3); does not import or run any dot or astra script.
# Coordinates: x, y, z, w (left exponents), p = pi, e = eta, d = log_A D for the split b = D V.
# All inequalities are affine, so the minimum over a box is attained at a vertex.
from fractions import Fraction as Fr
from itertools import product

U6 = Fr(1, 10 ** 6)


def box(center, r):
    return [(c - r, c + r) for c in center]


def vertices(ranges):
    return product(*ranges)


# ---- criterion 528 (1): U a product of left primes (exponent u), l of exponent ell, t = be/l ----
def c528(u, ell, q):
    # f = u - ell, sigma - 2h = ell - 2u - 3q + 2, 2u - 3h = 3 ell - u - 6q + 3
    return (u - ell, ell - 2 * u - 3 * q + 2, 3 * ell - u - 6 * q + 3)


# ---- criterion 398 (3): beta = log(N R), sig = log S, need four inequalities ----
def c398(beta, sig, q):
    return (Fr(1, 4) - sig, beta + sig - q - Fr(15, 100000),
            Fr(9998, 10000) - 2 * beta - sig, Fr(995, 1000) - beta - q)


# ---- options of the complementary-coverage note (U, l): A..E ----
def option(code, x, y, z, w, p, e, d):
    q = p + e
    if code == 'A':
        return c528(y, d + e, q)
    if code == 'B':
        return c528(z, d + e, q)
    if code == 'C':
        return c528(w, d + e, q)
    if code == 'D':
        return c528(y, d, q)
    if code == 'E':
        return c528(w, p - d, q)
    raise ValueError(code)


PP_BOXES = {
    # id: (center in 1e-6, R, breakpoints, option order)
    '31.02': ((156487, 263809, 287852, 291852, 499765, 57595), 150, [204000], 'AD'),
    '47.12': ((156726, 261480, 286514, 295279, 497557, 59996), 800, [194000, 210000], 'ABD'),
    '47.01': ((169787, 275153, 275774, 279286, 497324, 61073), 25, [190000, 218125], 'ACE'),
    '47.02': ((179523, 272348, 274010, 274118, 495144, 58057), 800, [212000], 'AD'),
    '47.23': ((178707, 270045, 274678, 276570, 495735, 59214), 500, [209000], 'AD'),
    '47.27': ((171105, 272110, 276421, 280364, 497401, 60041), 250, [193000, 219000], 'ACD'),
}


def check_pp():
    print('complementary coverage, criterion 528 (1), d from min(x, p/3) - .0005 to p/2')
    out = {}
    for k, (cen, R, bps, order) in PP_BOXES.items():
        rng = box([Fr(c) * U6 for c in cen], Fr(R) * U6)
        xs, ps = rng[0], rng[4]
        d_lo = min(xs[0], ps[0] / 3) - Fr(5, 10000)
        d_hi = ps[1] / 2
        cuts = [d_lo] + [Fr(b) * U6 for b in bps] + [d_hi]
        worst = None
        for i, code in enumerate(order):
            seg = (cuts[i], cuts[i + 1])
            for v in vertices(rng + [seg]):
                m = min(option(code, *v))
                worst = m if worst is None or m < worst else worst
        out[k] = worst
        print('  ', k, 'min margin', format(float(worst / U6), '.1f'), 'e-6', 'PASS' if worst > 0 else 'FAIL')
    return out


# ---- first-box follow-up: 47.03 ----
def check_4703():
    cen = [Fr(c, 10000) for c in (2277, 2289, 2322, 3112, 4840, 618)]
    rng = box(cen, Fr(3, 10000))
    p_lo, p_hi = rng[4]
    j_lo, j_hi = p_lo / 3 - Fr(5, 10000), p_hi / 2
    rows = [
        ('j <= .169, U=Z, l=De', (j_lo, Fr(169, 1000)), lambda x, y, z, w, p, e, j: c528(z, j + e, p + e)),
        ('.169 <= j <= .19, U=X, l=D', (Fr(169, 1000), Fr(19, 100)), lambda x, y, z, w, p, e, j: c528(x, j, p + e)),
        ('j >= .19, 398 (3), beta=w+eta, sig=j', (Fr(19, 100), j_hi), lambda x, y, z, w, p, e, j: c398(w + e, j, p + e)),
    ]
    print('47.03 box (radius .0003), j in [', float(j_lo), ',', float(j_hi), ']')
    for name, seg, fn in rows:
        mins = None
        for v in vertices(rng + [seg]):
            r = fn(*v)
            mins = r if mins is None else tuple(min(a, b) for a, b in zip(mins, r))
        print('   ', name, 'componentwise min', [format(float(t), '.5f') for t in mins],
              'PASS' if min(mins) > 0 else 'FAIL')


# ---- first-box follow-up: 31.06, rows using 528 (1) and the new transfer criterion ----
def transfer(x, j, p, e):
    # U = X, l = D, t = V e; nu = x, v = p - j, eps = e, sigma = v + eps
    q = p + e
    nu, v, eps = x, p - j, e
    sig = v + eps
    f = nu + sig - q
    h = nu + sig + q - 1
    return (f, v - f, v - 2 * h, 2 * (nu + eps) - 3 * h, Fr(1336, 10000) - f, Fr(2, 3) - nu - sig, h)


def check_3106():
    cen = [Fr(c, 10000) for c in (2126, 2308, 2338, 3228, 4954, 618)]
    rng = box(cen, Fr(3, 10000))
    p_lo, p_hi = rng[4]
    j_lo, j_hi = p_lo / 3 - Fr(5, 10000), p_hi / 2
    print('31.06 box (radius .0003), j in [', float(j_lo), ',', float(j_hi), ']')
    rows = [
        ('j <= .17, 528 (1), U=Z, l=De', (j_lo, Fr(17, 100)), lambda x, y, z, w, p, e, j: c528(z, j + e, p + e)),
        ('.17 <= j <= .20, transfer, U=X, l=D, t=Ve', (Fr(17, 100), Fr(20, 100)), lambda x, y, z, w, p, e, j: transfer(x, j, p, e)),
        ('.20 <= j <= .225, 528 (1), U=Z, l=D', (Fr(20, 100), Fr(225, 1000)), lambda x, y, z, w, p, e, j: c528(z, j, p + e)),
    ]
    for name, seg, fn in rows:
        mins = None
        for v in vertices(rng + [seg]):
            r = fn(*v)
            mins = r if mins is None else tuple(min(a, b) for a, b in zip(mins, r))
        print('   ', name, 'componentwise min', [format(float(t), '.5f') for t in mins],
              'PASS' if min(mins) > 0 else 'FAIL')
    print('    (row j >= .225 uses 445 (7)-(8); not re-derived here)')


def sample_inside():
    # the 463 sample coordinates (1e-6) and whether each lies in its claimed box
    pts = {
        '31.02': (156487, 263809, 287852, 291852, 499765, 57595),
        '47.12': (156726, 261480, 286514, 295279, 497557, 59996),
        '47.01': (169787, 275153, 275774, 279286, 497324, 61073),
        '47.02': (179523, 272348, 274010, 274118, 495144, 58057),
        '47.23': (178707, 270045, 274678, 276570, 495735, 59214),
        '47.27': (171105, 272110, 276421, 280364, 497401, 60041),
        '47.03': (227715, 228899, 232175, 311211, 483967, 61830),
        '31.06': (212645, 230791, 233802, 322762, 495385, 61754),
    }
    centres = {'47.03': (227700, 228900, 232200, 311200, 484000, 61800),
               '31.06': (212600, 230800, 233800, 322800, 495400, 61800)}
    for k, p in pts.items():
        if k in PP_BOXES:
            c, R = PP_BOXES[k][0], PP_BOXES[k][1]
        else:
            c, R = centres[k], 300
        dist = max(abs(a - b) for a, b in zip(p, c))
        print('   ', k, 'max coordinate distance to box centre', dist, 'e-6, radius', R, 'inside' if dist <= R else 'OUTSIDE')


def convex_criterion():
    # parallel branch, convex-coverage section 1: (1) and (2) with m(u) = max(2u+3q-2, u/3+2q-1)
    def m(u, q):
        return max(2 * u + 3 * q - 2, u / 3 + 2 * q - 1)
    pts = {
        'box I centre': (150000, 260000, 290000, 300000, 500000, 62500),
        'box II centre': (156000, 267000, 287000, 290000, 500000, 62500),
        '31.02': (156487, 263809, 287852, 291852, 499765, 57595),
        '31.06': (212645, 230791, 233802, 322762, 495385, 61754),
        '31.16': (166098, 275288, 275554, 283060, 499582, 61696),
        '31.18': (224441, 225708, 232719, 317132, 495896, 61750),
        '47.01': (169787, 275153, 275774, 279286, 497324, 61073),
        '47.02': (179523, 272348, 274010, 274118, 495144, 58057),
        '47.03': (227715, 228899, 232175, 311211, 483967, 61830),
        '47.12': (156726, 261480, 286514, 295279, 497557, 59996),
        '47.18': (186136, 267076, 273256, 273532, 498426, 61750),
        '47.20': (221976, 224603, 228222, 325200, 494399, 61438),
        '47.23': (178707, 270045, 274678, 276570, 495735, 59214),
        '47.27': (171105, 272110, 276421, 280364, 497401, 60041),
    }
    print('convex-coverage criterion (1)-(2) at the box centres and the 12 samples:')
    for k, v in pts.items():
        x, y, z, w, p, e = [Fr(c) * U6 for c in v]
        q = p + e
        d0 = min(x, p / 3) - Fr(5, 10000)
        c1 = min(y - m(z, q), z - m(w, q), p / 2 - m(y, q), w - p / 2, d0 + e - m(y, q))
        b1, b2 = w - e - m(y, q), 2 * w - q
        ok = c1 > 0 and (b1 > 0 or b2 > 0)
        print('   ', k, '(1) min', format(float(c1), '.5f'), ' (2)', format(float(b1), '.5f'),
              format(float(b2), '.5f'), 'pass' if ok else 'fail')


if __name__ == '__main__':
    check_pp()
    check_4703()
    check_3106()
    print('sample points inside their boxes:')
    sample_inside()
    convex_criterion()
