# c081: split the right prime b (390/398 route) on the reconstructed H_4^(399) residual (draft).
# Usage: python3 c081_split_sweep.py [n_points] [seed]
# The residual predicate is my reading of 379 (1), 344 (1), 303 (2), 382 (1), 386 (1), 391 (1),
# 397 (1), 399 (1)-(2), plus the sampling filter of check_397. Criteria after the split are
# 398 (3), 398 (4), 389 (1), 307 (3) as implemented in c079_barrier.py.
import sys, random, collections
from c079_barrier import covered, pos

def F397(beta, w, q):
    h = q-w
    return (.10 <= h and h+.0002 <= beta <= .30 and q+w < 1
            and 3*beta+h+2*pos(.25-beta)+pos(beta+2*w-1) <= .9998)

def box399(x, y, z, w, p, e):
    q = p+e
    if not (.3746 <= w <= .418 and y+w <= q+.0005):
        return False
    B = min(x+y, z); C = max(x+y, z)
    if C > .3546:
        return False
    D0 = min(y, p/3)-.0005; D1 = min(q-w, p-C)+.00015; V0 = w-.13938
    return (2*w-C+p <= .9995 and 2*(C+e)-B+p <= .9995 and 2*(B+e)+p/2 <= .99965 and
            y+w/2+D0 >= p+.00015 and 2*x+3*(D1+e) <= .99945 and
            2*V0+2*p-3*D0-e <= .9998 and p+2.5*V0-D0 <= .9998 and p+1.75*V0-1.25*D0-.25*e <= .7498)

def base(x, y, z, w, p, e):
    q = p+e
    if not (.13938 <= x <= y <= z <= w and y <= .2774 and w <= y+z):
        return False
    if not (p <= .5 and e <= .0625 and .529 <= q <= .5625 and .512 <= max(x+w, y+z) <= q+.00021):
        return False
    if min(x+w, y+z) > p+.00011:
        return False
    if x <= .14 and 6.5*x+2*p+1.5*e <= 1.99972 and (97/14)*x+e/2 <= .99972:
        return False
    return 6*x+2*q+7/96 >= 1.99969

def removed(x, y, z, w, p, e):
    q = p+e
    if y+w >= .60 or (w >= .365 and y+w >= q+.0005) or (w >= .375 and x+y >= .355):
        return '382'
    if w >= .3442 and z <= .265:
        return '386'
    if .3546 <= x+y <= .3746 or .3546 <= w <= .3746:
        return '391'
    if z <= .27475 and any(F397(b, w, q) for b in (x, y, z, x+e, y+e, z+e)):
        return '397'
    if w >= .3746 and 2*w-max(x+y, z)+q <= .9995:
        return '397'
    if box399(x, y, z, w, p, e):
        return '399'
    return None

def residual(rng, n):
    out = []
    while len(out) < n:
        p = rng.uniform(.4665, .5); e = rng.uniform(0, .0625)
        if not .529 <= p+e <= .5625:
            continue
        w = rng.uniform(.25, .42); z = rng.uniform(.13938, w); x = rng.uniform(.13938, z); y = 1-x-z-w
        pt = (x, y, z, w, p, e)
        if base(*pt) and removed(*pt) is None:
            out.append(pt)
    return out

# ---- full-weight step: exponent (4) of 390, rows of 390 (3) ----
def E(a, t, eta, pi, r):
    T0 = a+r
    return -1+3*T0+eta+t+pos(.5-2*T0)+pos(T0+2*pi-2*t-1)

def fw_ok(a, t, eta, pi, marg=.001):
    q = pi+eta
    for r in (0, eta):
        if r == 0 and not t+eta+.0002 <= a:
            continue
        if r == eta and not (t+.0002 <= a < t+eta+.0002):
            continue
        if q+a+r-1 > -.01 or q+a-1 > -.01:
            continue
        if E(a, t, eta, pi, r) <= -marg:
            return True
    return False

def fw_cut(a, eta, pi, step=.0005, astra=False):
    # astra True: 398 sec 2 as written (a in [.13938,.1884], every t up to the cut must work)
    # astra False: any left prime, cut stops before the first failing t
    # astra 'any_a': any left prime, every t up to the cut must work
    # astra 'early': a in [.13938,.1884], cut stops before the first failing t
    restrict = astra in (True, 'early'); full = astra in (True, 'any_a')
    top = min(a, pi/3) if astra is True else pi/3
    if restrict and not .13938 <= a <= .1884:
        return None
    f0 = None; t = 0.0
    while t <= top-.0003+1e-12:
        if not fw_ok(a, t, eta, pi):
            if full and t <= min(a, pi/3)-.0003:
                return None
            return f0
        f0 = t; t += step
    return f0

def split_ok(left, pi, eta, f0, step=.0005):
    q = pi+eta; d = max(f0-.0005, 0.0)
    while d <= pi/2+1e-12:
        if not covered(left, (d, pi-d, eta), q):
            return False, round(d, 4)
        d += step
    return True, None

def route(pt, astra=False):
    x, y, z, w, p, e = pt; left = (x, y, z, w)
    last = ('fw', None)
    for a in sorted(set(left)):
        f0 = fw_cut(a, e, p, astra=astra)
        if f0 is None:
            continue
        ok, dbad = split_ok(left, p, e, f0)
        if ok:
            return ('ok', round(a, 4), round(f0, 4))
        last = ('gap', dbad)
    return last

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    rng = random.Random(seed)
    pts = residual(rng, n)
    modes = (True, False, 'any_a', 'early') if len(sys.argv) > 3 and sys.argv[3] == 'abl' else (True, False)
    for astra in modes:
        c = collections.Counter(); unc = []
        for pt in pts:
            r = route(pt, astra)
            c[r[0]] += 1
            if r[0] != 'ok':
                unc.append(pt)
        lab = {True: '398 sec 2 as written', False: 'exact E, free cut', 'any_a': 'any short prime, full cut', 'early': 'a<=.1884, early stop'}[astra]
        print(lab, ': residual points', n, dict(c))
        if astra is False:
            for i, nm in enumerate('x y z w pi eta'.split()):
                v = sorted(t[i] for t in unc)
                if v:
                    print('   uncovered', nm, 'min', round(v[0], 4), 'median', round(v[len(v)//2], 4), 'max', round(v[-1], 4))
    for pt in ((.23, .23, .23, .31, .5, .0625), (.23, .23, .23, .31, .5, .035), (.15, .15, .29, .41, .5, .0625)):
        print('point', pt, ':', route(pt, False))
