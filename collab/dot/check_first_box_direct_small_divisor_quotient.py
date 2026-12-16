from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, tau
from cmath import exp

S, H, Y = 19, 3, 95
Ps = (19, 23, 29, 31, 37)
Us = (7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)
AA = 101
As = [a for a in range(-H,H+1) if a]
packets = []
farey, d_farey = 0, 0
for pp in permutations(Ps, 3):
    m3 = pp[0]*pp[1]*pp[2]
    for aa in product(As, repeat=3):
        n3 = sum(a*(m3//p) for a,p in zip(aa,pp))
        viable = defaultdict(set)
        for p4 in Ps:
            if p4 in pp:
                continue
            m = m3*p4
            for a4 in As:
                n = a4*m3+n3*p4
                assert n and gcd(n,m) == 1
                for r in range(S, 2*S+1):
                    if n % r:
                        continue
                    y = n//r
                    assert gcd(y,m) == 1
                    frac = F(a4,p4)
                    assert abs(frac+F(n3,m3)) == abs(F(n,m))
                    if 0 < abs(y) <= Y:
                        packets.append((F(y,m),r,(*pp,p4),(*aa,a4)))
                    for d in (1,2,3,5):
                        if y % d or abs(y)>d*Y:
                            continue
                        assert abs(frac+F(n3,m3)) <= F(2*S*d*Y,m)
                        assert gcd(d,m3)==1 and ((a4*m3+n3*p4)%d==0)
                        viable[d].add((a4,p4))
        for d,vals in viable.items():
            for (a,p),(b,q) in combinations(sorted(vals),2):
                det = a*q-b*p
                assert det and det % d == 0
                assert abs(F(a,p)-F(b,q)) >= F(d,4*S*S)
                if d==1:
                    farey += 1
                else:
                    d_farey += 1

spectra = defaultdict(set)
for xi,r,pp,aa in packets:
    m, y = xi.denominator, xi.numerator
    assert sorted(pp) == [p for p in Ps if m%p==0]
    aa2=[]
    for p in pp:
        a0=(r*y*pow(m//p,-1,p))%p
        aa2.append(a0 if 2*a0<p else a0-p)
    assert tuple(aa2)==aa
    spectra[xi].add((r,pp,aa))
assert all(len(v)<=24*(S+1) for v in spectra.values())
keys = sorted(spectra)
# Reproducible representative set of rational pairs; every u checked on each.
incidences = 0
for x,x1 in combinations(keys[::max(1,len(keys)//350)],2):
    d = x.numerator*x1.denominator-x1.numerator*x.denominator
    assert d != 0
    for u in Us:
        z = (x.numerator*pow(x.denominator,-1,u))%u
        z1 = (x1.numerator*pow(x1.denominator,-1,u))%u
        assert (z==z1)==(d%u==0)
        incidences += 1
for u in Us:
    us = [x for x in range(u) if gcd(x,u)==1]
    f = [0j]*u
    for ell,w in [(2,1+.5j),(3,-2j),(4,2),(5,-1),(6,1-2j)]:
        if gcd(u,ell)==1:
            f[pow(ell,-1,u)] += w
    fc=f.copy()
    bar=sum(f[x] for x in us)/len(us)
    for x in us:
        fc[x]-=bar
    for g in (f,fc):
        transform=[sum(g[x]*exp(-tau*1j*AA*k*x/u) for x in us) for k in range(u)]
        assert abs(sum(abs(v)**2 for v in transform)-u*sum(abs(v)**2 for v in g))<1e-9
    assert sum(abs(x)**2 for x in fc) <= sum(abs(x)**2 for x in f)+1e-10
print(f"{farey} ordinary Farey pairs, {d_farey} in divisor-selected windows; "
      f"{len(packets)} packets, {len(spectra)} rational labels, "
      f"{incidences} prime/composite incidence checks, {2*len(Us)} Parseval identities")
assert farey>0 and d_farey>0 and incidences>0
assert 0 < sum(abs(x.numerator)<=S for x,*_ in packets) < len(packets)
e = max(s/2+3*q/2-1 for s,q in product((F(".29989"),F(".300185")),(F(".5624"),F(".5625"))))
assert e == F("-.0061575")
assert e+F(".0001") == F("-.0060575")
print("exact exponent:", str(e), "; with buffer:", str(e+F(".0001")))
