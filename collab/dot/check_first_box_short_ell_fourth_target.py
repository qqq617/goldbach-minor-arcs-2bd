"""Finite audit for the CRT fourth-moment reduction, not an analytic bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,prod


def crt_phase_and_fourth():
    count=0
    for u,r,A in ((7,11,26),(11,13,30),(13,17,38),(17,19,42)):
        assert gcd(A,u*r)==1
        ss=[s for s in (23,29,31,37) if gcd(s,u*r)==1]
        records=list(product(ss,(-2,-1,1,2)))
        for ell in range(1,4):
            iu,ir=pow(ell,-1,u),pow(ell,-1,r)
            for (s,b),a in product(records,range(r)):
                xu=-A*iu%u
                xr=A*(u*a-1)*ir%r
                x=(r*pow(r,-1,u)*xu+u*pow(u,-1,r)*xr)%(u*r)
                lhs=F((b*x*pow(s,-1,u*r))%(u*r),u*r)
                rhs=F((-A*b*pow(ell*r*s,-1,u))%u,u)
                rhs+=F((A*b*pow(ell*s,-1,r)*(a-pow(u,-1,r)))%r,r)
                assert (lhs-rhs).denominator==1
            for quad in product(records,repeat=4):
                D=prod(s for s,b in quad)
                n=sum((1 if i<2 else -1)*b*(D//s) for i,(s,b) in enumerate(quad))
                coef=A*n*pow(ell*D,-1,r)%r
                counts=Counter(coef*(a-pow(u,-1,r))%r for a in range(r))
                if n%r:
                    assert set(counts.values())=={1} and len(counts)==r
                else:
                    assert counts=={0:r}
                # Keep exactly x_r != 0 in the signed u-principal projection.
                counts[0]-=1
                counts[0]-=r*int(n%r==0)-1
                assert len({counts[a] for a in range(r)})==1
                expected=-A*n*pow(ell*r*D,-1,u)%u
                assert expected==sum(-(1 if i<2 else -1)*A*b*pow(ell*r*s,-1,u)
                                     for i,(s,b) in enumerate(quad))%u
                unit_left={x*n*pow(r*D,-1,u)%u for x in range(u)}
                assert len(unit_left)==(1 if n%u==0 else u)
                if n==0:
                    assert all(len([t for t,b in quad if t==s])>=2 for s,b in quad)
                count+=1
    return count


def affine_fourier():
    count=0
    for m,u,A in ((5*7,11,13),(3*5,7,11),(7*11,13,5)):
        for ell in (1,2,3):
            x0=-A*pow(ell,-1,u)%u
            N=m*u
            coords=[i for i in range(N) if i%u==0]
            xs=[i for i in range(N) if i%u==x0]
            for j,k in product(range(6),repeat=2):
                rhs_phase=(m*(k*pow(m,-1,u)*x0%u))%N
                for c,x in product(coords,xs):
                    lhs=(j*c+k*x)%N
                    inner=u*(pow(u,-1,m)*(j*(c%m)+k*(x%m))%m)
                    assert lhs==(inner+rhs_phase)%N
                    count+=1
    return count


def margins():
    corners=[]
    for z,s,v in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+v-1
        f=z+s-v
        P=z-f
        J=s-f
        assert J<s and P<z and 2*P>z and h<s
        # (F/S) * sqrt(N P S² J) * sqrt(N² S⁴ H²) / (N² S³).
        lhs=f-s+(z+P+2*s+J)/2+(2*z+4*s+2*h)/2-(2*z+3*s)
        assert lhs==h-s/2
        nonunit=P-z+s-2*h
        complete_u_axis=P+2*s-2*z-2*h
        assert complete_u_axis == 2-4*z-s-v
        naive_locked=P+s+4*(s+h)-(2*z+4*s+2*h)
        assert naive_locked == 2*s+3*v-2
        corners.append((2*h-s,lhs,lhs-F(".006")/2,nonunit,-f,complete_u_axis,naive_locked))
    result=tuple(map(max,zip(*corners)))
    assert result==tuple(map(F,(".005285",".0026425","-.0003575","-.03203",
                               "-.02734","-.02209",".28787")))
    return tuple(map(float,result))


if __name__=="__main__":
    print(crt_phase_and_fourth(),"exact completed fourth-moment tuples;",
          affine_fourier(),"affine mask Fourier phases;",margins(),
          "required saving, baseline, .006 result, extra physical r-axis, "
          "u-principal unit, u-principal u-axis, naive double lock")
