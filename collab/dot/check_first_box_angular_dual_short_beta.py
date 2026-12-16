"""Finite arithmetic and rational corners for the angular reduced-beta cut."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def cp(p, t):
    return p - 1 if t % p == 0 else -1


def eval_prime(poly, p):
    """Use 1+z+...+z^(p-1)=0; return the exact coefficient-basis vector."""
    return tuple(poly[i] - poly[-1] for i in range(p - 1))


def left_checks():
    count = 0
    for u in (3, 5, 7, 11, 13):
        for dprod, am, ell in product(range(1, u), repeat=3):
            invd = pow(dprod, -1, u)
            slope = am * pow(ell * dprod, -1, u) % u
            for k, j in product(range(u), repeat=2):
                poly = [0] * u
                for d in range(1, u):
                    for h in range(1, u):
                        degree = (-k * invd * d - j * h) % u
                        poly[degree] += (u-1) * int(h == slope*d % u) - 1
                r = (u-1)*cp(u, k*invd+slope*j) - cp(u,k*invd)*cp(u,j)
                oracle = 0 if k*j % u == 0 else u*((u-1)*int((ell*k+am*j)%u == 0)-1)
                assert eval_prime(poly,u) == (r,) + (0,)*(u-2)
                assert r == oracle
                count += 1
    return count


def right_checks():
    count = 0
    for p in (3, 5, 7, 11, 13, 17):
        B = [t*t - (t==0) for t in range(p)]
        B[-1] -= sum(B)
        for m, xi, k in product(range(1,p),range(p),range(p)):
            poly = [0]*p
            for d in range(1,p):
                for a in range(p):
                    t=(m*a)*pow(m*d,-1,p)%p
                    poly[(-xi*a-k*d)%p] += B[t]
            rhs=0 if xi==0 else p*B[-k*pow(xi,-1,p)%p]
            assert eval_prime(poly,p)==(rhs,)+(0,)*(p-2)
            count += 1
    return count


def crt_checks():
    count=0
    for u,p,q in ((3,5,7),(5,3,7),(7,5,3),(11,3,5),(13,5,7)):
        D = p*q
        for d in range(u*D):
            for k in range(u*D):
                du, dD=d%u,d%D
                n=(k*pow(D,-1,u)*du*D+k*pow(u,-1,D)*dD*u)%(u*D)
                assert n==k*d%(u*D)
                count+=1
    return count


def gcd_checks():
    count=0
    for u,D,m,k,xi in ((u,D,m,k,xi)
        for u,D in ((3,35),(5,21),(7,15),(11,35))
        for m in (1,2,6,10)
        for k in range(-25,26) if k%u
        for xi in range(-19,20) if gcd(xi,D)==1):
        b=gcd(k,xi)
        k0,beta=k//b,xi//b
        assert gcd(b,u*D)==1 and gcd(k0,u*abs(beta))==1
        assert (-k*pow(u*xi,-1,D))%D==(-k0*pow(u*beta,-1,D))%D
        if gcd(m,u)==1:
            P,G=max(1,u//3),max(1,u//2)
            pairs=[(ell,j) for ell in range(1,P+1) for j in range(1,G+1)
                   if (ell*b*k0+m*j)%u==0]
            assert len(pairs)==len({ell for ell,j in pairs})==len({j for ell,j in pairs})
            assert len(pairs)<=min(P,G)
        count+=1
    return count


def corner_checks():
    pars = [(Q("0.28995"),Q("0.29005")),
            (Q("0.29989"),Q("0.300185")),
            (Q("0.5624"),Q("0.5625"))]
    g=Q(".2789")
    delta=Q(".0062")
    mins,maxs=[],[]
    for z,s,q in product(*pars):
        p=q-s
        h=z+s+q-1
        v=s-h
        x=3*s-g
        pref=2*x-4*s
        lift=s+g
        norm=2*z+4*s+2*v
        # Four terms after right moments, at any B-exponent.
        for beta in (Q(0),Q(".1"),s+g-p-delta):
            t=p-g
            expect=(t+beta-s,t+2*s+h-2*z-beta,t+beta-h,t+s-2*z-beta)
            offset=pref+p+lift-beta-norm
            raw=(offset+2*(z+beta)+2*v,
                 offset+3*s+h+2*v,
                 offset+2*(z+beta)+3*v,
                 offset+s+h+3*v)
            assert raw==expect
        assert g>p
        upper=s+g-p-delta
        low=p+2*s+h+delta-2*z-g
        assert 2*(q-z-g)+delta<=-delta
        assert low<=upper+h-s  # overlap after substituting the small-B linear term
        assert s-2*z<-delta
        mins.append(z+g-q)
        maxs.append(s-2*z)
    assert min(mins)==Q(".00635") and max(maxs)==Q("-.279715")
    print("closed-frame N G/(P S) min exponent ", float(min(mins)))
    print("small-B off-diagonal worst exponent ", float(max(maxs)))


if __name__ == "__main__":
    print("left centered cells", left_checks())
    print("right projective cells", right_checks())
    print("CRT d-axis cells", crt_checks())
    print("primitive reduced-beta cells", gcd_checks())
    corner_checks()
