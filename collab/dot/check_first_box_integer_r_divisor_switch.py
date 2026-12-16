"""Independent audit of the composite-r sign reduction and all error levels."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,pi
from cmath import exp


def e(q,n):
    return exp(2j*pi*(n%q)/q)


def character_counters():
    counts=0
    for u,A in ((7,15),(11,18),(13,20)):
        for ell in range(1,4):
            for gamma in range(1,u):
                for start in (1,u-3,2*u+1):
                    rs=[r for r in range(start,start+5*u) if r%u]
                    x=sum(e(u,gamma*pow(r,-1,u)) for r in rs)
                    assert abs(x+5)<1e-9
                    counts+=1
    return counts


def quartic_fourier(q,table):
    pair=defaultdict(int)
    for (a,x),(b,y) in product(table,repeat=2):
        pair[(x+y)%q]+=a*b
    fourth=defaultdict(int)
    for (x,a),(y,b) in product(pair.items(),repeat=2):
        fourth[(x-y)%q]+=a*b
    return fourth


def finite_switch():
    cases=0
    for u,A in ((5,17),(7,16),(11,23)):
        # r domain is complete residue periods; the exact Ramanujan sign
        # replaces the asymptotic smooth Poisson increment.
        rs=[r for r in range(13,13+2*u) if gcd(r,u)==1]
        ss=(13,17,19,23)
        eps=(1,-1,1,1)
        for ell in range(1,4):
            xu=-A*pow(ell,-1,u)%u
            ur_part=divisor=negative=mask=orig=0j
            tableu=[((j+1)*((-1)**int(b==-2)) ,b*pow(s,-1,u)%u)
                    for j,s in enumerate(ss) for b in (-2,-1,1,2)]
            fullu=quartic_fourier(u,tableu)
            nonprinc_all=sum(n for k,n in fullu.items() if k)
            assert nonprinc_all==sum(a for a,b in tableu)**4-fullu[0]
            for r in rs:
                q=u*r
                tab=[((j+1)*((-1)**int(b==-2)),b*pow(s,-1,q)%q)
                     for j,s in enumerate(ss) if r%s
                     for b in (-2,-1,1,2)]
                ft=quartic_fourier(q,tab)
                x0=r*pow(r,-1,u)*xu
                t_r=[(a,b%u) for a,b in tab]
                cru=quartic_fourier(u,t_r)
                full_sample=sum(v*e(u,k*xu*pow(r,-1,u)) for k,v in fullu.items() if k)
                cut_sample=sum(v*e(u,k*xu*pow(r,-1,u)) for k,v in cru.items() if k)
                mask+=full_sample-cut_sample
                for z,v in ft.items():
                    additive=e(q,z*x0)
                    R=r*int(z%r==0)-1
                    orig+=v*R*additive
                    if z%u==0:
                        ur_part+=v*R
                    else:
                        divisor+=v*(R+1)*additive
                        negative-=v*additive
                explicit=sum(abs(sum(c*e(q,y*x) for c,y in tab))**4
                             for x_r in range(1,r)
                             for x in [(x0+u*pow(u,-1,r)*x_r)%q])
                diag=sum(abs(sum(c*e(q,y*x) for c,y in tab))**4/u
                         for x_r in range(1,r)
                         for x_u in range(u)
                         for x in [(r*pow(r,-1,u)*x_u+u*pow(u,-1,r)*x_r)%q])
                assert abs(sum(v*(r*int(z%r==0)-1)*e(q,z*x0) for z,v in ft.items())-explicit)<1e-6
                assert abs(sum(v*(r*int(z%r==0)-1) for z,v in ft.items() if z%u==0)-diag)<1e-6
                cases+=1
            assert abs(negative-mask-2*nonprinc_all)<1e-6
            assert abs(orig-(ur_part+divisor+2*nonprinc_all+mask))<1e-6
    return cases


def unit_mean_origin():
    checked=0
    for u,A in ((5,7),(7,9),(11,13),(13,16)):
        ells=[(1,2),(2,3),(3,5),(4,7)]
        L=sum(w for ell,w in ells)
        n=3*u
        rs=[r for r in range(2,2+n) if r%u]
        assert F(len(rs),n)==1-F(1,u)
        mag=F(17,3)**4
        negative=-F(L,u-1)*(1-F(1,u))*len(rs)*mag
        positive=F(n*L,u)*(1-F(1,u))*mag
        assert negative+positive==0
        for gamma in range(u):
            value=sum(w*e(u,gamma*pow(ell,-1,u)) for ell,w in ells)
            center_value=sum((sum(w for ell,w in ells if pow(ell,-1,u)==z)
                              -F(L,u-1))*e(u,gamma*z) for z in range(1,u))
            expected=0 if not gamma else value+F(L,u-1)
            assert abs(center_value-expected)<1e-11
            checked+=1
    return checked


def corners():
    out=[]
    for z,s,v in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        f=z+s-v
        h=z+s+v-1
        rep_both=2*h-f-s
        rep_same=h-f-s
        mask=-f-h
        mask_axis=2*h-z-f
        small_axis=-f+s-2*h
        with_prime_p=v-2*z
        origin_correction=2*s+3*v-2-z
        out.append((rep_both,rep_same,mask,mask_axis,small_axis,
                    with_prime_p,origin_correction))
    return tuple(map(float,map(max,zip(*out))))


if __name__=="__main__":
    print(character_counters(),"exact complete-r Ramanujan signs;",
          finite_switch(),"full affine CRT compositions and signed mask checks;",
          unit_mean_origin(),"exact complete-unit means and principal-origin cancellation")
    print(corners(),"distinct errors (repeat pair, same s, physical mask, mask axis,"
          " mean tail, u-principal projection, can't drop 1−1/u)")
