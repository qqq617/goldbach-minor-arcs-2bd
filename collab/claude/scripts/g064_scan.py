# Note 064: coverage scan for lemma G on the hard triangle t+eta>1/2, t in [111/256,1/2], eta in [0,1/16].
# Components are assumed to carry a short Siegel-Walfisz factor of length X^nu.
# Usage: python3 -I g064_scan.py NU KAPPA bc|nobc STEP   (KAPPA = 0.5 Weil, 0.75 elementary Kloosterman)
# Tools (exponents in units of log X, omega = t + eta, h = 2 omega - 1 + nu):
#   BC  : Wright I, nu <= (17 - 33 omega)/28
#   G_r : lemma G with inner factor c1 = r, window lo < eta < hi
#   G_hb: every Heath-Brown piece of p (smooth parts only, worst case) has a smooth part >= BI (Type I)
#         or a subproduct of {eta} U parts in [lo, hi] or in [omega - hi, omega - lo]
import sys

nu = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
kappa = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
use_bc = (sys.argv[3] == 'bc') if len(sys.argv) > 3 else True
STEP = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0025
form = sys.argv[5] if len(sys.argv) > 5 else 'fr'   # fr: n1, n2 fixed (note 064 lemma G); maynard: Prop 12.2 of Maynard I
KMAX = 4               # number of smooth parts in a Heath-Brown piece

def window(om):
    Hx = 2*om - 1 + nu
    if form == 'maynard':
        return 2*om - 1 - nu, 4 - 7*om - 6*nu
    lo, hi = Hx, (1/kappa - 1)*om - (2/kappa)*Hx - nu
    return lo, hi

def subsums(vals):
    s = {0.0}
    for v in vals:
        s |= {x + v for x in s}
    return s

def piece_ok(parts, eta, om):
    BI = (2*om - 1 + nu) + kappa*(om + nu)
    if max(parts) >= BI - 1e-12:
        return True
    lo, hi = window(om)
    if lo > hi:
        return False
    for s in subsums(list(parts) + [eta]):
        if lo - 1e-12 <= s <= hi + 1e-12 or lo - 1e-12 <= om - s <= hi + 1e-12:
            return True
    return False

def compositions(t, k):
    # multisets of k parts on the grid, summing to t (last part absorbs rounding), parts >= STEP
    n = int(round(t / STEP))
    def rec(k, n, maxp):
        if k == 1:
            if 1 <= n <= maxp:
                yield (n,)
            return
        for a in range(min(maxp, n - (k - 1)), 0, -1):
            if a * k < n:
                break
            for rest in rec(k - 1, n - a, a):
                yield (a,) + rest
    for c in rec(k, n, n):
        yield [x * STEP for x in c]

def hb_ok(t, eta):
    om = t + eta
    for k in range(1, KMAX + 1):
        for parts in compositions(t, k):
            if not piece_ok(parts, eta, om):
                return False, parts
    return True, None

T0, T1, E1 = 111/256, 0.5, 1/16
G = 64
cells = {'hard': 0, 'BC': 0, 'Gr': 0, 'Ghb': 0, 'any': 0, 'none': 0}
regions = {}
bad_examples = []
for i in range(G):
    for j in range(G):
        t = T0 + (T1 - T0) * (i + 0.5) / G
        eta = E1 * (j + 0.5) / G
        if t + eta <= 0.5:
            continue
        om = t + eta
        cells['hard'] += 1
        bc = use_bc and nu <= (17 - 33*om)/28   # Wright I, Cor 2.2 (i)
        lo, hi = window(om)
        gr = lo < eta < hi
        ghb, ex = hb_ok(t, eta) if not (bc or gr) else (True, None)
        reg = 'A' if om <= 17/33 else ('B' if 2*t + eta < 1 else 'C')
        regions.setdefault(reg, [0, 0])
        regions[reg][0] += 1
        cov = bc or gr or ghb
        if cov:
            regions[reg][1] += 1
        cells['BC'] += bc
        cells['Gr'] += gr
        cells['any'] += cov
        cells['none'] += (not cov)
        if not cov and len(bad_examples) < 6 and j % 8 == 0:
            bad_examples.append((round(t, 4), round(eta, 4), round(om, 4), [round(x, 4) for x in ex]))
h = cells['hard']
print('form', form, 'nu =', nu, 'kappa =', kappa, 'BC used:', use_bc, 'step', STEP, ' hard cells', h)
print('BC (Wright I: nu <= (17-33 omega)/28): %.1f%%' % (100 * cells['BC'] / h))
print('G with c1=r     : %.1f%%' % (100 * cells['Gr'] / h))
print('covered by BC or G_r or G_hb: %.1f%%' % (100 * cells['any'] / h))
for r in sorted(regions):
    a, b = regions[r]
    print(' region %s: %.1f%% of hard triangle, covered %.1f%% of it' % (r, 100 * a / h, 100 * b / a))
print('sample bad (t, eta, omega, smooth parts of p):')
for e in bad_examples:
    print('  ', e)
