"""Rational checks for the exact middle reduced-beta frequency gap."""
from fractions import Fraction as F
from itertools import product


def supports():
    # Norm d_phys/X in [1/2,2], N/u in [1/2,2], S^4/D in [1/2,2].
    lo,hi=F(1,8),F(8)
    core=0
    for dr,ur,qr in product((F(1,2),F(2,3),F(1),F(3,2),F(2)),repeat=3):
        assert lo<=dr*ur*qr<=hi
        core+=1
    return lo,hi,core


def scale_cells():
    count=0
    for N,S,G,m,b,u,d,e in product((9,17),(7,11),(3,8),(1,4),(1,3),
                                    (11,19),(1,6,10),(1,2,7)):
        Xi=S*G*m
        X=F(S**3,G)
        K=N*Xi
        D=S**4
        assert F(K,u*D)*X/m==F(N,u)
        beta=d*e
        L=F(N*Xi,b*e)
        assert L/(u*d)==F(N,u)*F(Xi,b*beta)==(L/u)/d
        count+=1
    return count


def gap_cells(lo,hi):
    # 1/2 ≤ N/u ≤ 2, |n/D|≤epsilon. Bands have real slack.
    checked=nonzero=top=bottom=0
    for eps,theta0,ur,ratio,nu in product((F(1,10**4),F(1,10**5),F(1,10**6)),
                                        range(-2,3),(F(1,2),F(1),F(2)),
                                        tuple(range(1,350))+(625,1250,2500,5000,10000,20000,80000),range(-5,6)):
        theta=theta0*eps/2
        # ratio stands for b|beta|/Xi.
        r=F(ratio,10000)
        z=ur*abs(nu+theta)/r
        checked+=1
        if 16*eps<r<F(1,32):
            assert not (lo<=z<=hi)
        if lo<=z<=hi:
            nonzero+=1
            if nu==0:
                assert r<=16*eps
                bottom+=1
            else:
                assert r>=F(1,32)
                top+=1
    assert nonzero and bottom and top
    # Explicit top cell is legal when coefficients match.
    assert lo<=F(1)*abs(1+F(1,10000))/1<=hi
    return checked,nonzero,bottom,top


if __name__=="__main__":
    lo,hi,n=supports()
    print("compact common support cells",n)
    print("full and u-multiple frequency scales",scale_cells())
    print("frequency gap cells / nonzero / bottom / top",*gap_cells(lo,hi))
