"""Exact rational gates for the true #478 sparse tilted original Maaß norm."""
from itertools import product

D = 10**6
BOX = (146161, 147033, 147325, 499179, 60769, 147650)
SHELVES = [
    (0,84000,-54720,-54720,-63153,-183049),
    (10000,104000,-54720,-54720,-53153,-163049),
    (20000,124000,-54720,-54720,-43153,-143049),
    (30000,140250,-70688,-294720,-36903,-126799),
    (40000,150250,-70688,-934720,-36903,-116799),
    (50000,160250,-70688,-1574720,-36903,-106799),
    (60000,170250,-70688,-2214720,-36903,-96799),
    (75000,185250,-70688,-3174720,-36903,-81799),
    (90000,200250,-70688,-3237632,-36903,-66799),
    (100000,210250,-70688,-2597632,-36903,-56799),
    (106000,216250,-70688,-2213632,-36903,-50799),
]
def corners():
    for signs in product((-5,5), repeat=6):
        a,b,c,pi,eta,s = [x+t for x,t in zip(BOX,signs)]
        nu,q = a+b+c,pi+eta
        f,h = nu-q+s,nu+q+s-D
        yield nu,s,f,h,2*s-h

def audit(z,y):
    values = [[],[],[],[],[],[],[]]
    for nu,s,f,h,r0 in corners():
        assert f>28000 and 4*f<s  # 2f < sigma/2 in dual regular route.
        for g in (28000,f):
            for d in (0,g):
                e = 96000+3*d
                B0 = 128*(h+2*s-nu)-64*g+192*d-64*z+64*(y-r0-z)
                B = B0 + 14*max(0,f-g+r0+2*z-y-e)
                values[0].append(B+max(0,128*d+64*(g+y)-96*s))
                values[1].append(B+max(0,128*d+128*y-192*s))
                values[2].append(y-r0-z)
                values[3].append(g+y-2*s)
                values[4].append(D+e+3*(g-d)-8*s)
                # Already-paid full-band companion terms use old, un-tilted theta.
                for zz in (0,110000):
                    old = 128*(h+2*s-nu)-64*g+14*(f-g)+192*d-50*zz
                    values[5].append(old-32*(d+r0))
                    values[6].append(old-64*s+64*max(0,g+r0-s+zz))
    return tuple(max(v) for v in values)

for z,y,*expected in SHELVES:
    observed = audit(z,y)
    assert observed[:4] == tuple(expected)
    assert observed[4] == -437 and observed[5] == -1624896
    assert max(observed)<0, (z,y,observed)
    print(z,y,*observed)

# Offdiagonal is reported in 2e6 units; rules and paid companions in 128e6.
# Monotonicity: dimless K power min = 1/2-theta > 0, y >= same,
# and zeta power max = -1+2theta < 0.
assert 64-14>0 and -128+28<0
