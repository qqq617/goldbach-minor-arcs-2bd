# c079: barrier diagnosis of the H_4 core (Claude note 079), draft arithmetic only.
# Usage: python3 c079_barrier.py [lit|whole|reach|split|all] [seed]
# All exponents are log_A; epsilon margins are dropped unless written.
import sys, random
from itertools import product, combinations

def pos(t):
    return max(t, 0.0)

# ---------- published fixed-residue theorems (a fixed!) ----------
def bfi3(k, l, m, q):      # BFI Thm 3 = Maynard I Lemma 8.4
    return q < 2/3 and q < k+l and 3*k+2*l < 1.5 and 3*k+4*l < 2 and 2*k+5*l < 2 and min(k, l, m) > 0

def may83(k, l, m, q):     # Maynard I Prop 8.3
    return q < .7 and q < k+l and q+k < 1 and k+l < 153/224-q/7 and k+4*l < 57/32-q and min(k, l, m) > 0

def groupings(v):
    n = len(v)
    for lab in product(range(3), repeat=n):
        if set(lab) != {0, 1, 2}:
            continue
        k = sum(v[i] for i in range(n) if lab[i] == 0)
        l = sum(v[i] for i in range(n) if lab[i] == 1)
        m = sum(v[i] for i in range(n) if lab[i] == 2)
        yield k, l, m

def cover(v, q):
    for k, l, m in groupings(v):
        if bfi3(k, l, m, q):
            return 'BFI3', round(k, 3), round(l, 3), round(m, 3)
        if may83(k, l, m, q):
            return 'M8.3', round(k, 3), round(l, 3), round(m, 3)
    return None

def miss(v, q):
    out = {}
    for name in ('BFI3', 'M8.3'):
        best = 9
        for k, l, m in groupings(v):
            if name == 'BFI3':
                c = [q-(k+l), 3*k+2*l-1.5, 3*k+4*l-2, 2*k+5*l-2]
            else:
                c = [q-(k+l), q+k-1, k+l-(153/224-q/7), k+4*l-(57/32-q)]
            best = min(best, sum(pos(t) for t in c))
        out[name] = round(best, 4)
    return out

def superset(rng, n):
    # outer set of H_4 used only for proportions (draft)
    for _ in range(n):
        q = rng.uniform(.529, .5625)
        w = rng.uniform(.25, .418); z = rng.uniform(.13938, w); x = rng.uniform(.13938, z)
        y = 1-x-z-w
        if not (x <= y <= z <= w):
            continue
        mx = max(x+w, y+z)
        if mx < .512 or mx > q+.00021:
            continue
        yield (x, y, z, w), q

def run_lit(seed):
    best = (0, 0)
    for i in range(0, 6251):
        d1 = i/100000
        d2 = min((1-d1)/2, (4-12*d1)/7, (10-20*d1)/19)
        if d1+d2 > best[0]:
            best = (d1+d2, d1)
    d1 = 1/16
    at16 = d1+min((1-d1)/2, (4-12*d1)/7, (10-20*d1)/19)
    print('Maynard I Thm 1.1 (fixed a), q1<=A^(1/16): max level', round(best[0], 4), 'at q1 exponent', round(best[1], 4),
          '; at q1=A^(1/16):', round(at16, 4))
    pts = [(.23, .23, .23, .31), (.15, .15, .29, .41), (.15, .16, .29, .40), (.18, .26, .28, .28),
           (.185, .205, .265, .345), (.168, .192, .295, .345), (.164, .212, .268, .356)]
    for q in (.5625, .55, .53):
        print('q', q)
        for v in pts:
            print('   ', v, cover(v, q), miss(v, q))
    rng = random.Random(seed)
    S = {}
    for v, q in superset(rng, 400000):
        key = 'short' if v[0] <= .1884 else 'noshort'
        c = 1 if cover(v, q) else 0
        S.setdefault(key, [0, 0]); S[key][0] += 1; S[key][1] += c
    tot = sum(a[0] for a in S.values())
    for key, a in S.items():
        print('outer set,', key, 'share', round(a[0]/tot, 3), 'fixed-a coverage', round(a[1]/a[0], 3))

# ---------- astra criteria (as I read them) ----------
def c389(beta, sig, q, logN):
    f = beta+sig-q; h = beta+sig+q-1
    return (f > 0 and logN+q < 1 and 2*beta+sig < 1 and 2*beta+q+2*sig < 2 and 3*f <= sig and 2*h >= sig
            and beta+q+4*sig+2*pos(.25-sig)+pos(11*sig/17-h) < 2)

def c398_3(beta, sig, q, logN):
    return 0 <= sig <= .25 and beta+sig >= q+.00015 and 2*beta+sig <= .9998 and beta+q <= .995

def c307(beta, sig, q, logN):
    f = beta+sig-q
    D = min(7/64+pos(.25-sig), 7/96+4*pos(.25-sig)/3)
    return f > 0 and logN+q < 1 and 2*beta+sig < 1 and 2*beta+q+2*sig < 2 and beta+q+4*sig+D < 2

def c398_4(s, f, q):
    return .1873 <= s <= .279 and f >= .00015 and 3*f+2*q-s <= .9998 and q+f+1.5*s <= .9998 and q+1.25*f+s/2 <= .7498

def Nset(left):
    out = set()
    for k in (1, 2):
        for c in combinations(range(len(left)), k):
            out.add(round(sum(left[i] for i in c), 6))
    return out

def covered(left, parts, q):
    # parts: right factors (exponents) distributed over columns l, r0, s0 (three-column criteria)
    # or over l, r (two-column criterion 398 (4))
    for lab in product(range(3), repeat=len(parts)):
        R = sum(v for v, t in zip(parts, lab) if t == 1)
        S = sum(v for v, t in zip(parts, lab) if t == 2)
        for N in Nset(left):
            for name, fn in (('398(3)', c398_3), ('389(1)', c389), ('307(3)', c307)):
                if fn(N+R, S, q, N):
                    return name
    for lab in product(range(2), repeat=len(parts)):
        l = sum(v for v, t in zip(parts, lab) if t == 0)
        for s in set(left):
            if c398_4(s, s-l, q):
                return '398(4)'
    return None

def run_whole(seed):
    rng = random.Random(seed)
    tot = hit = bad = 0
    for v, q0 in superset(rng, 200000):
        pi = rng.uniform(.4665, .5); eta = rng.uniform(0, .0625); q = pi+eta
        if q < .529:
            continue
        tot += 1
        c = covered(v, (pi, eta), q)
        if c:
            hit += 1
            if q >= .5+eta/2:
                bad += 1
    print('b kept whole: samples', tot, 'covered', hit, 'covered with q>=1/2+eta/2 (should be 0):', bad)
    for left in ((.23, .23, .23, .31), (.15, .15, .29, .41)):
        for pi, eta in ((.5, .0625), (.47, .0625), (.5, .029)):
            print('   ', left, pi, eta, covered(left, (pi, eta), pi+eta))

# ---------- full-weight step of 390 sec 2 / 398 sec 2 ----------
def E_exact(a, t, eta, pi, r):
    T0 = a+r
    return -1+3*T0+eta+t+pos(.5-2*T0)+pos(T0+2*pi-2*t-1)

def ok_exact(a, t, eta, pi):
    if t+eta+.0002 <= a and E_exact(a, t, eta, pi, 0) < 0:
        return 'r=0'
    if t+.0002 <= a < t+eta+.0002 and E_exact(a, t, eta, pi, eta) < 0:
        return 'r=eta'
    return None

def ok_simpl(a, t, eta):
    r1 = t+eta+.0002 <= a and max(a+t+eta-.5, 2*a+eta-.5) < 0
    r2 = (t+.0002 <= a < t+eta+.0002 and
          max(3*a+4*eta+t, .5+a+2*eta+t, 4*a+5*eta-t, .5+2*a+3*eta-t) < 1)
    return r1 or r2

def run_reach(seed):
    for eta in (.0625, .05, .04, .029):
        best = 0
        for i in range(1, 3000):
            a = i/10000
            if any(ok_simpl(a, j/10000, eta) for j in range(0, i+1)):
                best = a
        print('simplified bounds: eta', eta, 'largest single prime a with some cut t:', best)
    for eta in (.0625, .04):
        a = .23; pi = .5
        good = [j/10000 for j in range(0, 2301) if ok_exact(a, j/10000, eta, pi)]
        print('exact E, a=.23, pi=.5, eta', eta, ': t with E<0 from', min(good), 'to', max(good),
              '; E at t=0:', round(E_exact(a, 0, eta, pi, 0), 4))

def scan(left, pi, eta, lo=.05):
    q = pi+eta; out = []; cur = None; start = prev = None
    n = int((pi/2-lo)/.0005)+1
    for i in range(n):
        d = round(lo+i*.0005, 4)
        c = covered(left, (d, pi-d, eta), q) or '-'
        if c != cur:
            if cur is not None:
                out.append((start, prev, cur))
            cur = c; start = d
        prev = d
    out.append((start, prev, cur))
    return out

def run_split(seed):
    for left in ((.23, .23, .23, .31), (.15, .15, .29, .41)):
        for pi, eta in ((.5, .0625), (.5, .04)):
            print(left, 'pi', pi, 'eta', eta)
            for s in scan(left, pi, eta):
                print('    d in [{:.4f}, {:.4f}]: {}'.format(*s))

def run_balance(seed):
    # balanced point, pi=.5: largest cut f0 with E<0 for every t in [0,f0] (exact E),
    # then is every split size d in [f0-.0005, pi/2] covered?
    left = (.23, .23, .23, .31); pi = .5
    for k in range(0, 14):
        eta = round(.03+.0025*k, 4)
        f0 = None
        for j in range(0, 2301):
            t = j/10000
            if ok_exact(.23, t, eta, pi):
                f0 = t
            else:
                break
        if f0 is None:
            print('eta', eta, ': full-weight step fails already at t=0, E(0)=', round(E_exact(.23, 0, eta, pi, 0), 4))
            continue
        gaps = [s for s in scan(left, pi, eta, lo=max(f0-.0005, .05)) if s[2] == '-']
        print('eta', eta, ': f0 up to', f0, '; uncovered d after split:', gaps if gaps else 'none')

if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'all'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    runs = {'lit': run_lit, 'whole': run_whole, 'reach': run_reach, 'split': run_split,
            'balance': run_balance}
    for k in (runs if name == 'all' else [name]):
        print('=====', k)
        runs[k](seed)
