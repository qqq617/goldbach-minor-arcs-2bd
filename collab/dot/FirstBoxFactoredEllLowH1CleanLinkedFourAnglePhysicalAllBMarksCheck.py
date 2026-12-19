from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

same = ctr = trans = nu_test = aper = 0
for d,m,p,pp in product((8,9,10,12,14,15),(17,19),(23,29),(23,29)):
    Z,A=5,7
    if gcd(d,Z*A*m*p*pp)>1: continue
    for eta in range(1,d+1):
        if d%eta:continue
        for nu in range(-d+1,d):
            if not nu:continue
            w0=(A*nu*pow(Z,-1,d))%d
            x0=(-w0*pow(d,-1,m))%m
            omega=(w0+d*x0)//m
            assert 0<omega<d and (omega*Z*m-A*nu)%d==0
            for bm,j,Delta in product((-2*eta,-eta,eta,2*eta),(-5,0,4),(-3,-1,1,3)):
                w=w0+d*(x0+m*j)
                assert w==m*(omega+d*j) and w and w%d==w0
                assert (m*bm)%eta==0
                if bm%p: assert (w-d*m*bm*Delta)%p==0 if (omega+d*j-d*bm*Delta)%p==0 else (w-d*m*bm*Delta)%p!=0
                assert (w-d*m*bm*Delta)%m==0
                trans+=1
            for a,aa in product((1,3,p-1),(1,3,pp-1)):
                f,ff=F(a,p),F(aa,pp)
                assert (F(a*omega*pow(d,-1,p),p)-f*F(omega,d)+F(A*nu*a*pow(Z*m*p,-1,d),d)).denominator==1
                ctr+=1
                if f==ff: same+=1;continue
                Q=lcm(p,pp); D=int(Q*(f-ff))
                assert D%Q and (F(-A*nu*(a*pow(Z*m*p,-1,d)-aa*pow(Z*m*pp,-1,d)),d)-F(-A*nu*D*pow(Z*m*Q,-1,d),d)).denominator==1
                y0=(A*D*pow(Z*m*Q,-1,eta))%eta
                for y in (-2*d+y0,y0,2*d+y0):
                    C=Z*m*Q*y-A*D
                    assert C!=0 and C%eta==0
                    nu_test+=1
for p in (23,29,31):
    for B in (-5,-2,1,3):
        points={(B*a)%p: F((a*a+3)%7,5) for a in (-5,-3,-1,1,3,5)}
        assert len(points)==6
        values=[points.get(j,0)-sum(points.values())/p for j in range(p)]
        assert not sum(values)
        assert sum(x*x for x in values)/p==sum(x*x for x in points.values())/p-(sum(points.values())/p)**2
        aper+=1
assert F('.0085')/2-F('.29989')/4==F('-.0707225')
assert (F('.300185')-F('.2899')-F('.027340'))/2==F('-.0085275')
assert F('.259465')-F('.1700')>0
print(trans,ctr,same,nu_test,aper,'exact checks')