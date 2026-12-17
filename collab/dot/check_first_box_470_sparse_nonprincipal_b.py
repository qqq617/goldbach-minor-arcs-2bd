from itertools import product
from fractions import Fraction as F
from cmath import exp
from math import tau
from random import Random

P, ez, kz, theta=map(F,('.018','.0006','.0056','7/64'))
d0=1-2*theta
omega=1-4*theta
cs=list(product((F('.14995'),F('.15005')),(F('.25995'),F('.26005')),
    (F('.49995'),F('.5')),(F('.06245'),F('.0625')),
    (F('.199815'),F('.20006')),(F(0),F('.01801'))))
o={}
for x,y,pi,eta,d,xi in cs:
    q=pi+eta
    f=x+y+d-q
    hp=2*q+f-1-xi
    rr=P+y-hp
    b=x+F(5,2)*y+d-1-xi
    spectral_bump=max(0,2*ez+y-2*(2*q-1))
    vals={
       'length bump': spectral_bump,
       'packet short interpolation': (3-d0)*P-omega*rr,
       'a mark short interpolation': (2+d0)*P-omega*rr,
       'packet square':kz-P+spectral_bump,
       'a mark square': kz-2*P+spectral_bump,
       'wave packet W':b+(kz-P+spectral_bump)/2,
       'a mark W':b+(kz-2*P+spectral_bump)/2,
       'high eA W':b+max(-ez,F(3,2)*P+y/4-(2*q-1))/2,
    }
    for n,v in vals.items(): o[n]=max(o.get(n,v),v)
expected={'length bump':F('.01165'),'packet square':F('-.00075'),
          'a mark square':F('-.01875'),'wave packet W':F('-.00014'),
          'high eA W':F('-.000065')}
assert len(cs)==64
for n,v in expected.items(): assert o[n]==v,(n,o[n],v)
assert all(v<0 for n,v in o.items() if n!='length bump')

rng=Random(470)
records=0
instances=0
max_err=0.0
for b in (3,5,7,11,13,17,19,23):
    g=next(g for g in range(2,b) if len({pow(g,j,b) for j in range(b-1)})==b-1)
    log={pow(g,j,b):j for j in range(b-1)}
    def chi(k,m):
        return exp(1j*tau*((k*log[m%b])%(b-1))/(b-1)) if m%b else 0
    eb=[exp(1j*tau*i/b) for i in range(b)]
    for c in range(1,b):
        for _ in range(11):
            ks=tuple(k for k in range(1,b-1) if rng.randrange(4)==0)
            gauss={k:sum(chi(k,v).conjugate()*eb[v] for v in range(1,b)) for k in ks}
            G={v:sum(chi(k,c)*chi(k,v).conjugate() for k in ks)/(b-1)
                  for v in range(b)}
            assert G[0]==0
            assert abs(sum(G.values()))<1e-12 # exact unit projector vanishes on b|m
            assert abs(sum(abs(u)**2 for u in G.values())-len(ks)/(b-1))<1e-12
            assert sum(map(abs,G.values()))<=len(ks)**.5+1e-12
            for m in range(-b-1,b+2):
                via_unit=sum(gauss[k]*chi(k,c*m)/(b-1) for k in ks)
                via_add=sum(val*eb[(v*m)%b] for v,val in G.items())
                assert abs(via_unit-via_add)<1e-11
                max_err=max(max_err,abs(via_unit-via_add))
                records+=1
            instances+=1
print(f'{len(cs)} exact corners; {instances} sparse packets; {records} numerical Gauss reconstructions; max error {max_err:.3e}')
for n,v in o.items(): print(f'{n:28s} {float(v):+.10f}')
