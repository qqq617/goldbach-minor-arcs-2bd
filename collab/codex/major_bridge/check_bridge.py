"""Independent finite tests of the identities in 01 through 06. Standard library only."""
from cmath import exp, pi
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, gcd, lcm, log
from math import exp as real_exp
from random import Random

@cache
def mu(n):
    k = 2
    s = 1
    while k*k <= n:
        if n % k == 0:
            n //= k
            if n % k == 0:
                return 0
            s = -s
        k += 1
    return s if n == 1 else -s

def ds(n, u):
    return [j for j in range(1, u+1) if n % j == 0]

@cache
def pref(n, u):
    return sum(mu(j) for j in ds(n, u))

def period_density(n, a, b, u):
    # Directly count successful residues in a full lcm. No CRT reduction.
    s = Q(0)
    for e, f in product(range(1,u+1), repeat=2):
        p = lcm(e,f)
        hit = sum((n-a*v)%e == 0 and (n-b*v)%f == 0 for v in range(p))
        s += Q(mu(e)*mu(f)*hit,p)
    return s

def folded_density(n, a, b, u):
    # Formula (9), including d | 0, g_i > 1 and non-unit target N/g_i.
    s = Q(0)
    for g, h in product(ds(gcd(a,n),u), ds(gcd(b,n),u)):
        delta = (n//g)*(b//h) - (n//h)*(a//g)
        assert delta*g*h == n*(b-a)
        for d in ds(delta, u//max(g,h)):
            if gcd(d,a*b) != 1:
                continue
            for t in range(1, u//(h*d)+1):
                if gcd(t,b*d) != 1:
                    continue
                inner = sum((Q(mu(j),j) for j in range(1,u//(g*d)+1)
                            if gcd(j,a*d*t)==1),Q(0))
                s += Q(mu(g)*mu(h)*mu(d)**2*mu(t),d*t) * inner
    return s

def check_gram(rng):
    rows = list(product([35,60,72,210,231,1024],range(1,13),range(1,13),[1,3,6,8]))
    rows += [(rng.randrange(100,100000),rng.randrange(1,60),rng.randrange(1,60),
              rng.randrange(2,25)) for _ in range(500)]
    for n,a,b,u in rows:
        r = period_density(n,a,b,u)
        assert folded_density(n,a,b,u) == r, (n,a,b,u)
        upper = (n-1)//max(a,b)
        low = rng.randint(1,upper+1)
        high = min(upper, low+rng.randint(-1,100))
        total = sum(pref(n-a*v,u)*pref(n-b*v,u) for v in range(low,high+1))
        assert abs(total-max(0,high-low+1)*r) <= u*u
    return len(rows)

def check_phase(rng):
    seen, near, off = 0,0,0
    for q in range(1,14):
        for a in range(q+1):
            if gcd(a,q)>1:
                continue
            for b in (17,19,23):
                for d in range(1,10):
                    r = b*d
                    assert (r%q==0)==(d%q==0)
                    n = rng.randint(200,2000)
                    lo = rng.randint(0,n//2)
                    hi = n-lo-1
                    for z in (-1,0,1):
                        x = Q(a,q)+Q(z,2*q*r)
                        if not (0 <= x <= 1):
                            continue
                        def wave(u):
                            return sum(exp(2j*pi*float((m*x)%1))
                                       for m in range((lo//u+1)*u,hi+1,u))
                        if r%q == 0:
                            near += 1
                            assert abs(wave(r)-wave(d)/b) <= 4+8*pi+1e-7
                        else:
                            off += 1
                            for u in (d,r):
                                i = int(u*x+Q(1,2))
                                det = abs(u*a-i*q)
                                assert 1 <= det <= q and det <= 2*q*abs(u*x-i)
                                assert abs(wave(u)) <= 4*q/det+1e-7
                        seen += 1
    return seen,near,off

def check_whole(rng):
    # Scaled windows. Use integer labels, including both signs, in place of logarithms.
    # Compare complementary divisor ordering, the convolution and the direct av+bc count.
    rows = 0
    for n in range(70,161):
        u = rng.randrange(1,5)
        bs = [b for b in [5,7,11,13] if n%b != 0]
        edge = rng.randint(14, n//2)
        A = rng.randrange(u+1,18)
        left = lambda v: v%7-3
        right = lambda b: b-6
        def long(m):
            return sum(mu(r) for r in ds(m,m) if r>u)
        T = S = C = Z = 0
        for m in range(edge+1,n-edge):
            f = sum(long(a)*left(m//a) for a in ds(m,A) if a>u and m//a>u)
            w = n-m
            h = sum(long(c)*right(w//c) for c in ds(w,w) if w//c in bs)
            T += f*h
            Z -= f*pref(w,u)
        for a in range(u+1,A+1):
            for v in range(u+1,(n-edge-1)//a+1):
                w = n-a*v
                if a*v<=edge:
                    continue
                f = pref(a,u)*left(v)
                C += f*pref(w,u)
                S += sum(f*right(b)*pref(w//b,u) for b in bs if w%b==0)
        assert (T,Z)==(S,C)
        rows += 1
    return rows

def check_projection(rng):
    # Integer windows are deliberately rescaled so that every gcd regime appears.
    pair_count = shifted = bad_count = diagonal = exceptional = 0
    for case in range(155):
        n = rng.randrange(48,801)
        u = rng.randrange(1,10)
        z = rng.randrange(1,u+1)
        edge = rng.randrange(0,n//2+1)
        rows = range(u+1,u+rng.randint(1,8)+1)
        vv = {a:range(max(u,edge//a)+1,(n-edge-1)//a+1) for a in rows}
        harmonic = {(a,e,g):sum((Q(mu(h),h) for h in range(1,u//g+1)
                                  if gcd(h,a*e)==1),Q(0))
                    for a in rows for e in range(1,u+1) for g in ds(a*e,u)}
        totals = {}
        sq = 0
        for a,b in product(rows, repeat=2):
            pair_count += 1
            both = sorted(set(vv[a]).intersection(vv[b]))
            diagonal += int(a==b and bool(both))
            err = Q(0)
            raw = 0
            for v in both:
                x,y = n-a*v,n-b*v
                model = Q(0)
                diff = Q(0)
                for e in ds(y,u):
                    # μ(d) with squarefree d is recovered exactly from g and h.
                    expansion = 0
                    for g in ds(gcd(x,a*e),u):
                        if g>z:
                            assert gcd(n*y,x)%g == 0
                            bad_count += 1
                        av = harmonic[a,e,g]
                        model += mu(e)*mu(g)*av
                        residue = sum(mu(j) for j in ds(x,u//g) if gcd(j,a*e)==1)
                        expansion += mu(g)*residue
                        diff += mu(e)*mu(g)*(residue-av)
                    assert expansion == pref(x,u)
                value = pref(x,u)*pref(y,u)
                assert value-model == diff
                raw += v*value
                err += v*diff
                shifted += 1
            sq += pref(a,u)*pref(b,u)*raw
            assert abs(err) <= n*u**5
            for v in vv[a]:
                totals[v] = totals.get(v,0)
        for v in totals:
            active = [a for a in rows if v in vv[a]]
            totals[v] = sum(pref(a,u)*pref(n-a*v,u) for a in active)
            for g in range(z+1,2*u+16):
                count = sum((n-a*v)%g==0 for a in active)
                if count:
                    exceptional += int(gcd(g,v)>1)
                    assert n%gcd(g,v)==0
                    assert count <= (n//v)//(g//gcd(g,v))+1
                    assert v*count*z <= n*(gcd(n,v)+1)
        assert sq == sum(v*w*w for v,w in totals.items())
    assert min(bad_count,exceptional,diagonal)>0
    return pair_count,shifted,bad_count,diagonal,exceptional

def check_mertens():
    # Exact rational arithmetic, including the coprime cut and the sharp hyperbola.
    m = [0]
    b = [Q(0)]
    for j in range(1,161**2+1):
        m.append(m[-1]+mu(j))
        b.append(b[-1]+Q(mu(j),j))
    count = 0
    for x in range(1,162):
        f = sum(mu(j)*(x*x//j) for j in range(1,x+1))
        assert f + sum(m[x*x//k] for k in range(1,x+1)) == 1+x*m[x]
        assert abs(x*x*b[x]-f)<=x
        for D in (1,2,3,4,6,17,30,42,63,110,210,x):
            n = max(x,D)
            F = D**n.bit_length()
            value = sum((Q(mu(j),j) for j in range(1,x+1) if gcd(D,j)==1),Q(0))
            assert value == sum(b[x//h]/h for h in ds(F,x))
            count += 1
    return count

def check_recovery(rng):
    # Ignore asymptotic sizes. These finite identities apply at arbitrary scales.
    def kernel(m,z):
        return abs(sum(exp(2j*pi*j*z) for j in range(m))/m)**2
    points = 0
    for m in (1,2,3,4,7,13,23,46,61):
        for y in (0,0.25,0.5,1,-0.1,-1/3,1/m,rng.random()):
            assert abs(sum(kernel(m,y-a/m) for a in range(m))-1)<1e-11
            points += 1
    tests = 0
    for x in (4,9,31,64,127,196,441):
        T = log(x)
        p = T*T
        t = 5*rng.random()-2
        k = rng.randrange(1,7)
        m = rng.randrange(3,9)
        end = 2*x
        def ds_value(i):
            return sum(mu(n)*exp(-(1+(i+1)/T+1j*t)*log(n)) for n in range(1,end+1))
        def weight(n):
            return mu(n)*n**(-1-1/T)*(1-n**(-1/T))**k
        def twist(t):
            return sum(weight(n)*exp(-1j*t*log(n)) for n in range(1,end+1))
        diff = sum((-1)**i*comb(k,i)*ds_value(i) for i in range(k+1))
        assert abs(diff-twist(t)) < 5e-12
        raw = sum(mu(n) for n in range(1,x+1) if n*n>=x)
        undo = sum(weight(n)*real_exp((1+1/T)*(log(n)-T))/(1-n**(-1/T))**k
                   for n in range(1,end+1) if n*n>=x and n<=x)
        assert abs(real_exp(T+1)*undo-raw) < 5e-10
        frequencies = {d:twist(2*pi*d/p) for d in range(1-m,m)}
        for a in range(m):
            direct = sum(weight(n)*kernel(m,log(n)/p+1/4-a/m) for n in range(1,end+1))
            spectral = sum(exp(2j*pi*(j-l)*(1/4-a/m))*frequencies[l-j]
                           for j,l in product(range(m),repeat=2))/m**2
            assert abs(direct-spectral) < 5e-12
            tests += 1
    return points,tests

def check_abs_rows(rng):
    # Integrate the finite polynomials term by term on unions of closed arcs.
    # Tiny windows are rescaled. Overlaps and endpoints at 0, 1 are retained.
    cases = checked = pairs = 0
    for n in range(32,95):
        edge = rng.randint(1,n//2)
        u, top = rng.randint(1,5), rng.randint(6,13)
        primes = [b for b in (5,7,11,13,17) if n % b]
        qmax, w = rng.randint(2,6), rng.randint(1,5)
        intervals = []
        for l,h in sorted((max(Q(0),Q(a,q)-Q(w,q*n)),min(Q(1),Q(a,q)+Q(w,q*n)))
                           for q in range(1,qmax+1) for a in range(q+1) if gcd(a,q)==1):
            if intervals and intervals[-1][1] >= l:
                intervals[-1] = (intervals[-1][0], max(intervals[-1][1], h))
            else:
                intervals.append((l,h))
        @cache
        def arc(k):
            if k==0:
                return float(sum(h-l for l,h in intervals))
            return sum((exp(2j*pi*float(h*k%1))-exp(2j*pi*float(l*k%1)))/(2j*pi*k)
                       for l,h in intervals)
        I = list(range(edge+1,n-edge))
        # Complex labels stress the use of the norm and the absence of conjugation.
        f = {m:-sum(pref(a,u)*complex((m//a)%5-2,(m//a)%7-3)
                    for a in ds(m,top) if u<a and u<m//a) for m in I}
        centre = -sum(f[m]*pref(n-m,u) for m in I)
        @cache
        def pair(step):
            return sum(f[m]*arc(m+t-n) for m in I for t in I if t%step==0)
        def diff(step):
            return sum(f[m] for m in I if (n-m)%step==0)
        total_loss = abs_defect = 0
        signed = 0j
        for b in primes:
            J = -log(b)*sum(f[m]*pref(k//b,u)*((m+k==n)-arc(m+k-n))
                             for m in I for k in I if k%b==0)
            T = -log(b)*sum(f[m]*pref((n-m)//b,u) for m in I if (n-m)%b==0)
            term = -log(b)*sum(mu(d)*(pair(b*d)-diff(d)/b) for d in range(1,u+1))
            assert abs(T-J-log(b)*centre/b-term) < 1e-8
            total_loss += abs(T-J)
            abs_defect += (1+log(n+2))*sum(abs(pair(b*d)-diff(d)/b) for d in range(1,u+1))
            signed += exp(2j*pi*rng.random())*(T-J)
            checked += 1
            pairs += u
        assert abs(signed) <= total_loss+1e-8
        assert total_loss <= abs_defect + sum(log(b)/b for b in primes)*abs(centre)+1e-8
        cases += 1
    return cases,checked,pairs

def run():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    rng = Random(20261212)
    assert Q(9,16)-Q(1,6)==Q(1,16)+Q(1,3)==Q(19,48)
    assert Q(19,48)+Q(1,2)==Q(43,48)<Q(9,10)
    assert Q(1,16)-2*Q(1,64)>Q(1,40)
    print("Gram / CRT:",check_gram(rng))
    print("Rational phases (total, resonant, other):",check_phase(rng))
    print("Scaled full-period and centre sums:",check_whole(rng))
    print("Projection (pairs, triples, large g, diagonal, non-coprime):",check_projection(rng))
    print("Mertens convolution and hyperbola instances:",check_mertens())
    print("Fejer partitions and spectral recovery:",check_recovery(rng))
    print("Absolute comparison (windows, primes, pairs):",check_abs_rows(rng))
    print("All finite tests passed.")

if __name__=='__main__':
    run()
