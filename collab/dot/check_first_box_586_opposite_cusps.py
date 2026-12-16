"""Exact opposite-cusp chart and 586 direct spectral scale check."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def cosets():
    count = 0
    for Q,u in product((35, 210, 30030, 392863), range(2,77)):
        if gcd(Q,u)!=1: continue
        for b in range(1,u):
            if gcd(b,u)!=1: continue
            c = -pow(Q*b,-1,u)%u
            a = (1+Q*b*c)//u
            assert a*u-Q*b*c==1
            for j,k in product((-2,-1,0,1,2),repeat=2):
                # T^j gamma, followed by sigma_0 T^k sigma_0^{-1}.
                ap,bp,cp,up = a+j*Q*c,b+j*u,c,u
                aq,bq,cq,uq = ap-Q*k*bp,bp,cp-k*up,up
                assert aq*uq-Q*bq*cq==1
                assert (bq%u,cq%u,uq)==(b,c,u)
            x=pow(b,-1,u)
            for m,y in ((2,-7),(1,3),(1500,-1),(0,4)):
                assert (m*b-y*c-m*pow(x,-1,u)-y*pow(Q,-1,u)*x)%u==0
            count+=1
    return count


def corners():
    out=[]
    for z,s,q in product(map(F,(".28995",".29005")),
                           map(F,(".29989",".300185")),
                           map(F,(".5624",".5625"))):
        f=z+s-q
        h=z+s+q-1
        assert z - 2*s < 0       # C_g / Q
        assert 1+f-4*s < 0       # M / Q
        assert h-2*s < 0         # Y / Q
        assert F(1,2)*(1+f+2*s+h)==z+2*s  # maximum sqrt(MY)/C_g
        out.append((F(7,2)*s-z-f/2,3*s-z-f/2,s+2*h-z/2))
    m=tuple(max(v) for v in zip(*out))
    assert m==tuple(map(F,(".74688",".5967875",".46063")))
    return tuple(map(float,m))


if __name__=="__main__": print(cosets(),"cusp classes;",corners(),"worst exponents")
