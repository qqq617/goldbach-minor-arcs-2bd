"""Local checks for 414.  The spectral estimates are not tested here."""
from fractions import Fraction as Ft
from itertools import product, combinations_with_replacement
def exps():
    for xyz in combinations_with_replacement([22999,23001],3):
        for peg in product((49999,50000),(6249,6250),(0,600)):
            x,y,z,p,e,g=[Ft(n,100000) for n in xyz+peg]
            w=1-x-y-z
            f=1-y-z-p-g
            h=2*(p+e)+f-1
            t=x-f
            d=w+e-g
            v=x-h
            a=Ft(7,64)
            loc=x + t/2 + (Ft(1,4)-x) + a*f-d
            same=h-d+Ft(1,4)-x/2+a*f
            ram=t+h-d-x
            loss=f+h-t
            yield (x/4-v,v-x*Ft(3,5),2*a*(x+h)-h,x/4-(1-2*a)*h,ram,same,loc,h-t,loss,loc+loss, v+d+x-3*x)


def finite():
    from math import gcd
    from cmath import exp,pi
    from random import Random
    from collections import Counter

    rng = Random(414)
    tot = Counter()
    roots = {n:[exp(2j*pi*i/n) for i in range(n)] for n in range(8,46)}
    primes = [11,13,17,19,23,29,31,37,41,43]
    for _ in range(1600):
        s, t = rng.sample(primes, 2)
        if rng.randrange(3) == 0:
            t = s
        c = rng.randrange(8,46)
        if gcd(c,s*t) != 1:
            continue
        a = rng.randrange(2,130)*rng.randrange(1,10)
        u,v = [rng.choice([-4,-3,-2,-1,1,2,3,4]) for _ in range(2)]
        q,k = (s*t, u*t-v*s) if s != t else (s, u-v)
        assert (k == 0) == (s == t and u == v)
        tot['zero' if k == 0 else 'nz'] += 1
        j = rng.randint(-9,9)
        lhs = rhs = 0j
        yy = roots[c]
        for d in range(1,c):
            if gcd(c,d) > 1:
                continue
            b1 = -a*u*pow(d*s,-1,c)+a*v*pow(d*t,-1,c)
            b2 = -a*k*pow(q,-1,c)*pow(d,-1,c)
            assert (b1-b2)%c == 0
            lhs += yy[(b1+j*d)%c]
            rhs += yy[(b2+j*d)%c]
            tot['phases'] += 1
            tot['nonunit'] += gcd(a,c) != 1
        assert abs(lhs-rhs) < 1e-9
        if not j:
            assert abs(rhs) <= gcd(a*k,c)+1e-9
            tot['ram'] += 1

    for n in range(1,28):
        vals = [rng.randint(-15,19) for _ in range(n)]
        l = 1 << (n-1).bit_length()
        vals.extend([0]*(l-n))
        for x in range(n):
            for y in range(x+1,n+1):
                nodes = []
                a,b = l+x,l+y
                level = 0
                while a < b:
                    if a%2:
                        nodes.append((level,a))
                        a += 1
                    if b%2:
                        b -= 1
                        nodes.append((level,b))
                    a //= 2
                    b //= 2
                    level += 1
                assert max(Counter(h for h,_ in nodes).values()) <= 2
                blocks = [(a*2**h-l,(a+1)*2**h-l) for h,a in nodes]
                assert sorted(i for a,b in blocks for i in range(a,b)) == list(range(x,y))
                assert sum(vals[x:y])**2 <= len(nodes)*sum(sum(vals[a:b])**2 for a,b in blocks)
                tot['tree'] += 1
    mx = [max(v) for v in zip(*exps())]
    caps = [0,0,-7300,-6600,-24000,-6800,-1470,-2495,1508,-800,-2200]
    assert all(x <= Ft(y,100000) for x,y in zip(mx,caps))
    assert mx[9] == Ft(-809171875,10**11)
    print(tot)
    print(len(list(exps())), 'vertices. Maxima:', [float(v) for v in mx])


if __name__ == '__main__':
    from check_296 import run_lean
    finite()
    run_lean(414,'ShortPrimeTable')
