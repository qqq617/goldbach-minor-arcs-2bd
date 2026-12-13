# c086: 326 sec 2 with a two- or three-prime left short column on the H_4^(399) residual (draft).
# Usage: python3 c086_composite_326.py [mode] [variant] [n] [seed]
# mode: typeb | direct | route | all
#   typeb : the 20 points left by 084 and 085, the balanced point of 401 and the corner of 084
#   direct: share of residual points covered with no split of b (and with a split of e only)
#   route : full route of 084 (full weight, switch, split of b) with the composite column added
# variant: any     = the marked prime may be any prime of U1 (as in 281 sec 1 and 401 sec 2)
#          largest = the marked prime is the largest prime of U1
# Conditions (strict): the box of 398 (4), the list of 284 (7) quoted in 326 sec 2,
# q+f<=.596 from 401 sec 2, f<=.056 for the inverse, and every other prime of U1 above F.
import sys, random, collections
from itertools import combinations, product
import c079_barrier as B
import c081_split_sweep as S
import c084_dual_small_t as D

TYPEB = [
    (0.2353, 0.2438, 0.2442, 0.2767, 0.4995, 0.0522), (0.1706, 0.2713, 0.2734, 0.2846, 0.4882, 0.0588),
    (0.1456, 0.2709, 0.2817, 0.3018, 0.4992, 0.0551), (0.1492, 0.2733, 0.2753, 0.3022, 0.4999, 0.0617),
    (0.1564, 0.2658, 0.2838, 0.2941, 0.4971, 0.0531), (0.1541, 0.2685, 0.273, 0.3043, 0.4934, 0.0554),
    (0.1592, 0.2651, 0.2686, 0.3071, 0.4963, 0.0419), (0.1776, 0.2699, 0.2708, 0.2817, 0.4992, 0.0509),
    (0.1552, 0.272, 0.2764, 0.2964, 0.492, 0.0573), (0.1465, 0.2711, 0.2782, 0.3042, 0.4939, 0.0575),
    (0.1551, 0.2651, 0.2813, 0.2985, 0.4976, 0.059), (0.1621, 0.2745, 0.2791, 0.2843, 0.4953, 0.0586),
    (0.1618, 0.2691, 0.2745, 0.2946, 0.4986, 0.056), (0.154, 0.2702, 0.285, 0.2908, 0.4972, 0.0621),
    (0.1564, 0.266, 0.2717, 0.3059, 0.492, 0.0607), (0.1646, 0.2693, 0.2759, 0.2902, 0.4881, 0.0624),
    (0.1669, 0.27, 0.2728, 0.2903, 0.4974, 0.0557), (0.1601, 0.2677, 0.2784, 0.2938, 0.4975, 0.0602),
    (0.1638, 0.2682, 0.2686, 0.2994, 0.4935, 0.0475), (0.1533, 0.2731, 0.282, 0.2916, 0.497, 0.0589)]
EXTRA = [(.23, .23, .23, .31, .5, .0625), (.2265625, .2265625, .2265625, .3203125, .5, .0625)]

def ok_strict(s, f, q):
    h = 2*q+f-1
    return (B.c398_4(s, f, q) and f <= .056 and q+f <= .596 and .0991 <= h <= .172
            and 2*f+h-s <= -.0001 and 2*h-q <= -.21 and 10*s <= 27*h and s/4 <= h
            and 7/64+f+h/2-s <= -.001)

def c326(left, parts, q, variant):
    # left short column U1 = 1, 2 or 3 left primes; l = a subset of the right parts; f = log U1 - l
    for k in (1, 2, 3):
        for U in combinations(range(len(left)), k):
            nu = sum(left[i] for i in U)
            for lab in product(range(2), repeat=len(parts)):
                l = sum(v for v, t in zip(parts, lab) if t == 0)
                f = nu-l
                if not .00015 <= f <= .056:
                    continue
                marks = [i for i in U if variant == 'any' or left[i] == max(left[j] for j in U)]
                for i in marks:
                    if all(left[j] >= f+.001 for j in U if j != i) and ok_strict(left[i], f, q):
                        return tuple(round(left[j], 4) for j in U), round(left[i], 4), round(l, 4), round(f, 4)
    return None

def direct(pt, variant, step=.0025):
    x, y, z, w, p, e = pt; left = (x, y, z, w); q = p+e
    r = c326(left, (p, e), q, variant)
    if r:
        return 'direct', r
    k = 1
    while k*step < e-1e-12:
        r = c326(left, (p, k*step, e-k*step), q, variant)
        if r:
            return 'e-split', r+(round(k*step, 4),)
        k += 1
    return None, None

def patch(variant):
    orig = B.covered
    def cov(left, parts, q):
        return orig(left, parts, q) or (c326(left, parts, q, variant) is not None)
    B.covered = cov; S.covered = cov
    return orig

def run_typeb(variant):
    for pt in TYPEB+EXTRA:
        tag, r = direct(pt, variant)
        print('  ', [round(v, 4) for v in pt], tag, r)

def run_direct(variant, n, seed):
    pts = S.residual(random.Random(seed), n)
    c = collections.Counter(direct(pt, variant)[0] for pt in pts)
    print('variant', variant, 'seed', seed, 'n', n, dict(c))

def run_route(variant, n, seed):
    orig = patch(variant)
    pts = S.residual(random.Random(seed), n)
    c = collections.Counter(); open_pts = []
    for pt in pts:
        tag = direct(pt, variant)[0]
        if tag == 'direct':
            c['direct'] += 1
        elif D.route(pt, True, False) == 'ok':
            c['route, no e-split'] += 1
        elif tag == 'e-split':
            c['direct with e-split'] += 1
        elif D.route(pt, True, True) == 'ok':
            c['route with e-split'] += 1
        else:
            c['open'] += 1; open_pts.append(pt)
    B.covered = orig; S.covered = orig
    print('variant', variant, 'seed', seed, 'n', n, dict(c))
    for pt in open_pts[:10]:
        print('   open', [round(v, 4) for v in pt])

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    variant = sys.argv[2] if len(sys.argv) > 2 else 'any'
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 23
    if mode in ('typeb', 'all'):
        run_typeb(variant)
    if mode in ('direct', 'all'):
        run_direct(variant, max(n, 5000), seed)
    if mode in ('route', 'all'):
        run_route(variant, n, seed)
