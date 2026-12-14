# Independent scan of the 470 criterion (3) at the box centers, for Claude 092.
# Sign test only: const is the alpha-free cost, gap is lower minus upper alpha bound (m0 = 0).
from fractions import Fraction as Fr
from itertools import combinations
lam = Fr(1336, 10000)
def run(name, slots, pi, eta):
    q = pi + eta
    best = []
    idx = range(len(slots))
    for r in (2, 3):
        for U in combinations(idx, r):
            nu = sum(slots[i] for i in U)
            for m in U:
                sg = slots[m]
                if sg > Fr(43, 100):
                    continue
                for lname, rho in (('b', eta), ('be', Fr(0))):
                    f = nu + rho - q
                    if f <= 0:
                        continue
                    h = 2 * q + f - 1
                    const = max(f - lam, rho - lam, q + f + Fr(3, 2) * sg - 1)
                    lo = max(Fr(0), 2 * f + h - sg, (5 * f + 8 * h - 4 * q + 1 - 2 * sg) / 4,
                             4 * q + 5 * f + 2 * sg - 3)
                    hi = min(f / 2, lam / 3, Fr(2, 3) - q - f, q - 2 * h, sg / 8, h / 4,
                             h - Fr(7, 25) * sg, 9 * (sg - h) / 23, Fr(2, 3) * (2 * q - 1 - sg / 4))
                    best.append((const, lo - hi, ''.join('xyzw'[i] for i in U), 'xyzw'[m], lname, float(f), float(h)))
    best.sort(key=lambda t: (max(t[0], 0), t[1]))
    print(name)
    for t in best[:5]:
        print('  const', float(t[0]), ' gap lo-hi', float(t[1]), ' U', t[2], 'mark', t[3], 'l', t[4], 'f', round(t[5], 5), 'h', round(t[6], 5))
    ok = [t for t in best if t[0] < 0 and t[1] <= 0]
    print('  passing choices:', len(ok))
F = lambda s: Fr(s)
run('box I center', [F('.15'), F('.26'), F('.29'), F('.30')], F('.5'), F('.0625'))
run('box II center', [F('.156'), F('.267'), F('.287'), F('.290')], F('.5'), F('.0625'))
run('long slot', [F('.15'), F('.15'), F('.29'), F('.41')], F('.5'), F('.0625'))
run('balanced', [F('.23'), F('.23'), F('.23'), F('.31')], F('.5'), F('.0625'))
