# c080: checks for Claude note 080 (review of 371, 372, 374-378 log-power accounting).
# Usage: python3 c080_review.py [372|374|375|376|378|all] [seed]
import sys, math, cmath, random

def md(a, b):
    return a-(a//b)*b

def run_372(seed):
    # Toeplitz symbol identity of 372 sec 2 and its positive lower bound
    def r_seq(a, b, n):
        r = [1.0, a/(1+b)]
        for _ in range(n):
            r.append(a*r[-1]-b*r[-2])
        return r
    def lhs(a, b, z, n=4000):
        r = r_seq(a, b, n); s = r[0]
        for m in range(1, n):
            s += r[m]*(z**m+z**(-m))
        return s
    def rhs(a, b, z):
        return (1-b)*((1+b)**2-a*a)/((1+b)*abs(1-a*z+b*z*z)**2)
    rng = random.Random(seed); worst = 0
    for _ in range(400):
        p = rng.choice([2, 3, 5, 7, 11, 13, 101, 1009])
        if rng.random() < .3:
            b = 0.0; a = rng.choice([1, -1])/p
        else:
            b = 1/p; x = rng.uniform(0, 7/64); th = rng.uniform(0, math.pi)
            lam = (p**x+p**(-x))*rng.uniform(-1, 1) if rng.random() < .5 else 2*math.cos(th)
            a = lam/math.sqrt(p)
        z = cmath.exp(1j*rng.uniform(0, 2*math.pi))
        worst = max(worst, abs(lhs(a, b, z)-rhs(a, b, z)))
    print('372: max |Fourier sum - closed form| =', worst)
    for p in (2, 3, 5, 7):
        a = (p**(7/64)+p**(-7/64))/math.sqrt(p); b = 1/p
        mn = min(rhs(a, b, cmath.exp(1j*t/200)) for t in range(1257))
        print('   p', p, ': |a|/(1+b) at worst', round(a/(1+b), 4), ', symbol minimum', round(mn, 4))

def run_374(seed):
    # arc lemma of 374 sec 2: points D m / (v r) mod s in an arc of length c/(v R^2)
    def tau(n):
        c = 0; i = 1
        while i*i <= n:
            if md(n, i) == 0:
                c += 1 if i*i == n else 2
            i += 1
        return c
    def primes_upto(n):
        s = [1]*(n+1); s[0] = s[1] = 0
        for i in range(2, int(n**.5)+1):
            if s[i]:
                s[i*i::i] = [0]*len(s[i*i::i])
        return [i for i in range(n+1) if s[i]]
    P = primes_upto(5000)
    rng = random.Random(seed); worst = 0; done = 0
    while done < 300:
        s = 1
        while s < 10**8:
            s *= rng.choice(P[100:])
        R = rng.randint(10, 40); v = rng.choice([1, 2, 3, 5, 6, 7, 10, 11]); Dm = rng.randint(1, 2000)
        if math.gcd(v, s) != 1:
            continue
        done += 1
        pts = sorted(md(Dm*pow(v*r, -1, s), s)/s for r in range(-R, R+1) if r != 0 and math.gcd(r, s) == 1)
        w = .05/(v*R*R); ext = pts+[t+1 for t in pts]; j = 0; mx = 0
        for i in range(len(pts)):
            while ext[j] < ext[i]+w:
                j += 1
            mx = max(mx, j-i)
        worst = max(worst, mx/(2*tau(Dm)))
    print('374: max over 300 cases of (labels in one arc)/(2 tau(Dm)) =', worst)
    print('    short-sum condition .73-.01 > .0001+2(.3522):', .73-.01 > .0001+2*.3522)

def run_375(seed):
    # scale factors of 375 sec 4: min(1,Z^3) Y/g^2 <= B^2 and min(1,Z^3) Y/X <= B g/sqrt(Q), Z=X^2/(Q Y)
    rng = random.Random(seed); bad = 0
    for _ in range(200000):
        Q = 10**rng.uniform(3, 12); g = 10**rng.uniform(0, 2); B = 10**rng.uniform(.3, 2)
        X = 10**rng.uniform(-.3, math.log10(B*g*math.sqrt(Q))); Y = 10**rng.uniform(0, 14)
        Z = X*X/(Q*Y); m = min(1, Z**3)
        if m*Y/g**2 > B*B*(1+1e-9) or m*Y/X > B*g/math.sqrt(Q)*(1+1e-9):
            bad += 1
    print('375: violations of the two scale-factor bounds in 200000 samples:', bad)
    print('    generic margin in V_6 range, 3(.06272)-(25/64)(2)(.2707) =', round(3*.06272-25/64*2*.2707, 4))

def run_376(seed):
    # worst case A = product of the first k primes (L = log 2A)
    P = []; n = 2
    while len(P) < 3000:
        if all(md(n, p) for p in P if p*p <= n):
            P.append(n)
        n += 1
    for k in (50, 300, 3000):
        ps = P[:k]; L = math.log(2)+sum(math.log(p) for p in ps)
        al = 1/math.log(L)
        logtrunc = -al*math.log(L)**3+sum(math.log1p(p**(-1+al)) for p in ps)
        log4 = sum(math.log1p(2**3/math.sqrt(p)) for p in ps)
        print('376: k', k, 'L', round(L, 1), ': log tail bound', round(logtrunc, 2),
              ', -(log L)^2+log L =', round(-math.log(L)**2+math.log(L), 2),
              '; log of (4) with C=3 over sqrt(L):', round(log4/math.sqrt(L), 2))

def run_378(seed):
    # final exponent: -L^(11/20)/2 + c1 sqrt(L) + (log L)^3 <= -L^(11/20)/3 for large L
    for c1 in (10, 100):
        Lmin = None
        for e in range(1, 400):
            L = 10**(e/10)
            if -L**.55/2+c1*math.sqrt(L)+math.log(L)**3 <= -L**.55/3:
                Lmin = L; break
        print('378: with exp(c1 sqrt L) loss, c1 =', c1, ': (8) holds from L about', '{:.3g}'.format(Lmin) if Lmin else 'never in range')

if __name__ == '__main__':
    name = sys.argv[1] if len(sys.argv) > 1 else 'all'
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    runs = {'372': run_372, '374': run_374, '375': run_375, '376': run_376, '378': run_378}
    for k in (runs if name == 'all' else [name]):
        runs[k](seed)
